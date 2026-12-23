import {notebooks} from './notebooks.js';
import * as THREE from 'three';

// Read our packed, ordinary glTF 2.0 meshes. Material batches become texture-array
// layers, and linked architectural elements share one InstancedMesh at runtime.
export async function binary(key) {
 const embedded=window.CAMPUS_DATA?.[key];
 if(embedded){
  const code=atob(embedded), bytes=new Uint8Array(code.length);
  for(let j=0;j<bytes.length;j++)bytes[j]=code.charCodeAt(j);
  if(key.endsWith('.glb'))delete window.CAMPUS_DATA[key];
  if(key.endsWith('.glb'))return new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
  return bytes.buffer;
 }
 const r=await fetch(key.endsWith('.glb')?'build/'+key:'assets/'+key);
 if(!r.ok)throw new Error(key+' 加载失败');
 return r.arrayBuffer()
}
async function raster(source){
 const url=URL.createObjectURL(new Blob([source]));
 try{const im=new Image();im.src=url;await im.decode();return im}
 finally{URL.revokeObjectURL(url)}
}
export async function sky(key){
 const im=await raster(await binary(key));
 const t=new THREE.Texture(im);t.wrapS=THREE.RepeatWrapping;t.flipY=false;t.needsUpdate=true;return t;
}
export async function loadSite(scene,material,onProgress,glassMat){
 const data=await binary('xinhai.glb');
 const v=new DataView(data);
 if(v.getUint32(0,true)!==0x46546c67)throw Error('无效的 glTF 文件');
 const len=v.getUint32(12,true),head=JSON.parse(new TextDecoder().decode(new Uint8Array(data,20,len))),base=28+len;
 const bytes=(i)=>{const b=head.bufferViews[i];return new Uint8Array(data,base+b.byteOffset,b.byteLength)};
 function attr(i){
  const a=head.accessors[i],view=head.bufferViews[a.bufferView];
  const ArrayType=({5121:Uint8Array,5123:Uint16Array,5125:Uint32Array,5126:Float32Array})[a.componentType];
  return new ArrayType(data,base+view.byteOffset,view.byteLength/ArrayType.BYTES_PER_ELEMENT);
 }
 onProgress?.(.23);
 const book=notebooks(material,await sky('study-index.jpg'))
 const regular=head.images.map((src,i)=>[src,i]).filter(([src])=>!/^study[0-9]{3}\.jpg$/.test(src.name))
 const layer=new Uint16Array(head.images.length)
 const N=512,W=N*N*4,atlas=new Uint8Array(W*(regular.length+1));atlas.fill(255,0,W)
 const canvas=document.createElement('canvas');canvas.width=canvas.height=N
 const ctx=canvas.getContext('2d',{willReadFrequently:true})
 await Promise.all(regular.map(async ([src,idx],i)=>{
  const im=await raster(bytes(src.bufferView))
  ctx.clearRect(0,0,N,N);ctx.drawImage(im,0,0,N,N)
  layer[idx]=i+1
  atlas.set(ctx.getImageData(0,0,N,N).data,(i+1)*W)
 }))
 const tiles=new THREE.DataArrayTexture(atlas,N,N,regular.length+1)
 tiles.generateMipmaps=true;tiles.minFilter=THREE.LinearMipmapLinearFilter;tiles.magFilter=THREE.LinearFilter;
 tiles.wrapS=tiles.wrapT=THREE.RepeatWrapping;tiles.anisotropy=6;tiles.needsUpdate=true;
 material.uniforms.tiles.value=tiles;
 const groups=new Map, list=new Map;
 for(const idx of head.scenes[0].nodes){
  let group=new THREE.Group();group.name=head.nodes[idx].name;scene.add(group);groups.set(group.name,group);
  for(const n of head.nodes[idx].children){
   const node=head.nodes[n],id=node.mesh;
   if(!list.has(id))list.set(id,[]);
   list.get(id).push([node,group]);
  }
 }
 onProgress?.(.48);
 const B=THREE.BufferAttribute;
 const meshes=[];
 for(const [id,set] of list){
  const obj=head.meshes[id],prims=obj.primitives;
  let n=0,k=0;
  for(const p of prims){n+=head.accessors[p.attributes.POSITION].count;k+=head.accessors[p.indices].count}
  const geo=new THREE.BufferGeometry();
  const pts=new Float32Array(n*3),norms=new Int8Array(n*3),uv=new Float32Array(n*2),colors=new Uint8Array(n*3),params=new Uint8Array(n*4);
  const indices=n<65536?new Uint16Array(k):new Uint32Array(k);
  let start=0,ii=0;
  const names=[];
  for(const p of prims){
   const {attributes:a}=p,mat=head.materials[p.material];
   const {baseColorFactor:c,baseColorTexture:tex,roughnessFactor:rough}=mat.pbrMetallicRoughness;
   names.push(mat.name);
   const pos=attr(a.POSITION),normal=attr(a.NORMAL),cc=a.COLOR_0==null?null:attr(a.COLOR_0),tri=attr(p.indices);
   pts.set(pos,start*3);if(a.TEXCOORD_0!=null)uv.set(attr(a.TEXCOORD_0),start*2);
   for(let j=0;j<pos.length;j++){
    norms[start*3+j]=Math.round(normal[j]*127);
    colors[start*3+j]=Math.round(255*Math.pow(c[j%3]*(cc?cc[j]:1),1/2.2));
   }
   const tx=tex?layer[head.textures[tex.index].source]:0,kind=mat.extras.kind;
   for(let j=0;j<pos.length/3;j++){
    const offset=(start+j)*4;
    params[offset]=tx;params[offset+1]=kind;params[offset+2]=0;params[offset+3]=mat.alphaMode==='MASK'?1:0;
   }
   if(kind===11){
    const alpha=Math.round(c[3]*255);
    for(let j=0;j<pos.length/3;j++)params[(start+j)*4+2]=alpha;
   }
   if(kind===1){
    // Use each window's own centre instead of cutting across individual panes.
    for(let j=0;j+11<pos.length;j+=12){
     const x=.5*(pos[j]+pos[j+6]),y=.5*(pos[j+1]+pos[j+7]),z=.5*(pos[j+2]+pos[j+8]);
     const seed=Math.sin(Math.round(x*.137+z*.123)*7.92+Math.round(y*.243)*.752+Math.floor(z*.025)*.72)*8376.98;
     const light=['车窗','浅玻璃'].includes(mat.name)?0:Math.floor((seed-Math.floor(seed))*255);
     for(let k=0;k<4;k++)params[(start+j/3+k)*4+2]=light;
    }
   }
   for(const [from,to,joint] of p.extras?.joints||[]){
    for(let j=from;j<to;j++)params[(start+j)*4+2]=joint;
   }
   for(let j=0;j<tri.length;j++)indices[ii++]=tri[j]+start;
   start+=pos.length/3;
  }
  geo.setAttribute('position',new B(pts,3));geo.setAttribute('normal',new B(norms,3,true));geo.setAttribute('uv',new B(uv,2));
  geo.setAttribute('pigment',new B(colors,3,true));geo.setAttribute('props',new B(params,4));geo.setIndex(new B(indices,1));geo.computeBoundingSphere();
  // Chunk repeated vegetation and campus furniture for useful frustum culling.
  const chunks=new Map;
  for(const [node,group] of set){
   const [x,y,z]=node.translation, tag=obj.extras?.tag;
   const section=tag==='indoors'||tag==='detail'||tag==='seat';
   const key=group.name+(section?Math.floor(x/17)+'/'+Math.floor(z/16)+'/'+Math.floor(y/8):(set.length>32?Math.floor(x/124)+'/'+Math.floor(z/124):''));
   if(!chunks.has(key))chunks.set(key,{group,entries:[]});chunks.get(key).entries.push(node)
  }
  for(const {group,entries} of chunks.values()){
   const people=obj.extras?.tag==='people'
   const mesh=!people&&entries.length===1&&set.length===1?new THREE.Mesh(geo,material):new THREE.InstancedMesh(geo,material,entries.length);
   if(obj.extras?.tag==='glass' && glassMat){mesh.material=glassMat;mesh.renderOrder=47}
   mesh.name=obj.name;mesh.userData={kind:obj.extras?.tag||'',mats:names};
   if(people){mesh.layers.set(1);mesh.userData.actors=entries}
   entries.forEach((node,i)=>{
    const pos=new THREE.Vector3().fromArray(node.translation),q=new THREE.Quaternion().fromArray(node.rotation),s=new THREE.Vector3().fromArray(node.scale);
    if(mesh.isInstancedMesh){
     mesh.setMatrixAt(i,new THREE.Matrix4().compose(pos,q,s));
     mesh.setColorAt(i,new THREE.Color().fromArray(node.extras.tint))
    }else{
     mesh.position.copy(pos);mesh.quaternion.copy(q);mesh.scale.copy(s)
    }
   });
   if(mesh.userData.kind==='lesson'){
    const texture=head.materials[prims[0].material].pbrMetallicRoughness.baseColorTexture.index
    const src=head.images[head.textures[texture].source]
    const id=Number(src.name.slice(5,8))
    book.add(mesh,id,new Blob([bytes(src.bufferView)],{type:src.mimeType}))
   }
   if(mesh.isInstancedMesh)mesh.computeBoundingSphere();
   if(['indoors','detail','seat'].includes(mesh.userData.kind)){
    const s=mesh.isInstancedMesh?mesh.boundingSphere:geo.boundingSphere;
    mesh.userData.center=mesh.isInstancedMesh?s.center:s.center.clone().applyQuaternion(mesh.quaternion).add(mesh.position);
    mesh.userData.r2=((mesh.userData.kind==='detail'?20:mesh.userData.kind==='seat'?18:55)+s.radius)**2;
   }
   mesh.updateMatrix();mesh.matrixAutoUpdate=false;group.add(mesh);meshes.push(mesh)
  }
 }
 onProgress?.(.68);
 // The three interior shots and the default room in each building use this set.
 await Promise.all([13,51,61,91,97].map(id=>book.touch(id)))
 return {groups,meshes,tiles,book,inside:meshes.filter(m=>m.userData.center),lights:head.scenes[0].extras?.lights||[],people:meshes.filter(m=>m.userData.actors)};
}
