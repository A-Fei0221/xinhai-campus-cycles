// Check the actual exported meshes, including instanced seats, trees and lamps.
import assert from 'node:assert/strict'
import fs from 'node:fs'
import {Box3,Vector3,Matrix4,Quaternion,Triangle} from 'three'
const bytes=fs.readFileSync(process.argv[2]||'build/xinhai.glb')
const end=20+bytes.readUInt32LE(12)
const doc=JSON.parse(bytes.toString('utf8',20,end))
const vec=a=>new Vector3().fromArray(a)
function data(id){
 const a=doc.accessors[id],v=doc.bufferViews[a.bufferView]
 const Type=({5123:Uint16Array,5125:Uint32Array,5126:Float32Array})[a.componentType]
 return new Type(bytes.buffer,bytes.byteOffset+end+8+(v.byteOffset||0)+(a.byteOffset||0),a.count*(a.type==='VEC3'?3:1))
}
// Campus coordinates [x,south,height] become [x,height,-south] in glTF.
const passage=new Box3(vec([-116,.165,-313]),vec([-100.5,2.4,-307.65]))
const tri=new Triangle()
let floor=0
for(const node of doc.nodes){
 if(node.mesh==null)continue
 const matrix=new Matrix4().compose(vec(node.translation),new Quaternion().fromArray(node.rotation),vec(node.scale))
 for(const p of doc.meshes[node.mesh].primitives){
  const a=doc.accessors[p.attributes.POSITION]
  const bounds=new Box3(vec(a.min),vec(a.max)).applyMatrix4(matrix)
  if(node.name==='西看台 · 主席台北侧通道'&&bounds.min.x< -115&&bounds.max.x> -101)floor++
  if(!bounds.intersectsBox(passage))continue
  const pos=data(p.attributes.POSITION),indices=data(p.indices)
  for(let i=0;i<indices.length;i+=3){
   tri.a.fromArray(pos,3*indices[i]).applyMatrix4(matrix)
   tri.b.fromArray(pos,3*indices[i+1]).applyMatrix4(matrix)
   tri.c.fromArray(pos,3*indices[i+2]).applyMatrix4(matrix)
   if(passage.intersectsTriangle(tri))assert.fail('Blocked by '+node.name+' '+JSON.stringify(tri))
  }
 }
}
assert(floor,'Missing approach paving')
console.log('North passage clear across 5.35 m, from campus road to track')
