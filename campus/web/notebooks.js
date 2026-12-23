// All 120 rooms have independent, full-size textures in the GLB. A low-res
// sheet and a small LRU make full resolution affordable on integrated GPUs.
import * as T from 'three'
export function notebooks(material,overview){
 const rooms=new Map(),recent=new Map()
 const limit=6
 overview.wrapS=overview.wrapT=T.ClampToEdgeWrapping
 overview.generateMipmaps=false
 overview.minFilter=overview.magFilter=T.LinearFilter
 function add(mesh,id,blob){
  const focus=mesh.geometry.boundingSphere.center.clone().applyQuaternion(mesh.quaternion).add(mesh.position)
  const sheet={value:overview},tile={value:new T.Vector4(id%12/12,Math.floor(id/12)/10,1/12,1/10)}
  const ink=new T.ShaderMaterial({
   uniforms:{...material.uniforms,sheet,tile},defines:{STUDY:1},vertexShader:material.vertexShader,
   fragmentShader:material.fragmentShader,side:T.DoubleSide,glslVersion:T.GLSL3
  })
  mesh.material=ink;mesh.visible=false
  mesh.userData.lesson=id
  rooms.set(id,{id,mesh,focus,source:blob,sheet,tile,small:tile.value.clone()})
 }
 function touch(id){
  const row=rooms.get(id)
  if(!row)return Promise.resolve()
  if(recent.has(id)){
   recent.delete(id);recent.set(id,row)
   return row.pending
  }
  recent.set(id,row)
  if(recent.size>limit){
   const old=recent.values().next().value
   recent.delete(old.id)
   if(old.sheet.value!==overview){
    old.sheet.value.dispose()
    old.sheet.value.image.close?.()
    old.sheet.value=overview
    old.tile.value.copy(old.small)
   }
  }
  row.pending=(async()=>{
   let image
   try{image=await createImageBitmap(row.source,{colorSpaceConversion:'none'})}
   catch{
    const url=URL.createObjectURL(row.source)
    try{image=new Image();image.src=url;await image.decode()}
    finally{URL.revokeObjectURL(url)}
   }
   if(!recent.has(id)||row.pending!==load){image.close?.();return}
   const tex=new T.Texture(image)
   tex.flipY=false;tex.anisotropy=4;tex.needsUpdate=true
   row.sheet.value=tex;row.tile.value.set(0,0,1,1)
  })()
  const load=row.pending
  return load
 }
 function update(p){
  for(const {id,mesh,focus} of rooms.values()){
   const dy=Math.abs(p.y-focus.y),dx=Math.abs(p.x-focus.x),dz=Math.abs(p.z-focus.z)
   mesh.visible=dy<10&&dx<23&&dz<21
   if(dy<2.38&&dx<4.94&&dz<6.49)touch(id)
  }
 }
 return {add,update,touch,rooms,recent}
}
