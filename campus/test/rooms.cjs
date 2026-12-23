// Verify all linked boards, both wings, every floor and the room catalogue UI.
const fs=require('node:fs'),crypto=require('node:crypto'),assert=require('node:assert/strict')
const {pathToFileURL}=require('node:url'),path=require('node:path')
const core=require('./shots.cjs')
const page=pathToFileURL(path.resolve(process.argv[2]||'build/test.html')).href
const hash=x=>crypto.createHash('sha256').update(x).digest('hex')
async function main(){
 const {blocks,surface,spot,roomIndex,classroomAt}=await import('../web/lessonwalk.mjs')
 const data=JSON.parse(fs.readFileSync('build/lessons.json'))
 const glb=fs.readFileSync('build/xinhai.glb'),end=glb.readUInt32LE(12)+20
 const root=JSON.parse(glb.subarray(20,end)),titles=new Set(),pictures=new Set(),poses=[]
 const rooms=root.nodes.filter(n=>root.meshes[n.mesh]?.extras?.tag==='lesson')
 assert.equal(rooms.length,120)
 for(const row of data){
  const {building:i,floor:k,wing:w,bay:j,id}=row,[s,d]=blocks[i]
  assert.equal(id,roomIndex(i,k,w,j))
  const x=s*52.38+w*(j-2)*9.24,h=3.58+(k-1)*4.104
  for(const pt of [0,1,8]){
   const [p]=spot(i,k,pt,w,j)
   const z=surface(...p)
   assert(z!=null&&Math.abs(z-p[2])<.005,'surface '+id+' '+pt+' '+p+' '+z)
   assert.equal(classroomAt(p)?.id,id)
   if(pt===8)poses.push([p[0],p[2]+1.59,-p[1]])
  }
  const node=rooms.find(n=>Math.abs(n.translation[0]-x)<.01&&Math.abs(n.translation[1]-h)<.01&&Math.abs(n.translation[2]+d+w*9.89)<.01)
  assert(node?.name.includes(row.title),id+' '+row.title)
  const mesh=root.meshes[node.mesh]
  assert.equal(mesh.primitives.length,1)
  const prim=mesh.primitives[0],m=root.materials[prim.material]
  assert.equal(root.accessors[prim.attributes.POSITION].count,16)
  const pic=root.images[root.textures[m.pbrMetallicRoughness.baseColorTexture.index].source]
  assert.equal(pic.name,'study'+('00'+id).slice(-3)+'.jpg')
  const view=root.bufferViews[pic.bufferView],start=end+8+view.byteOffset
  pictures.add(hash(glb.subarray(start,start+view.byteLength)))
  titles.add(row.title)
 }
 assert.equal(titles.size,120);assert.equal(pictures.size,120)
 console.log('120/120 positions and images, 360/360 walkable spots')
 await core(async p=>{
  let errors=[]
  p.on('pageerror',e=>errors.push(e.message))
  const stats=await p.evaluate(async poses=>{
   const {rooms,update,recent,touch}=app.model.book
   let peak=0
   for(let i=0;i<poses.length;i++){
    update(app.camera.position.clone().fromArray(poses[i]))
    await touch(i)
    const r=rooms.get(i)
    if(!r.mesh.visible||r.sheet.value.image.width!==1024||r.sheet.value.image.height!==1408||r.tile.value.z!==1)throw Error('Sheet '+i)
    peak=Math.max(peak,recent.size)
   }
   return [peak,rooms.size]
  },poses)
  assert(!errors.length);assert.equal(stats[1],120);assert(stats[0]<=6)
  console.log('Full textures',stats[1],'cache peak',stats[0])
 },{width:672,height:378,near:1024,far:1024,samples:1})
 await core(async p=>{
  const errors=[]
  p.on('pageerror',e=>errors.push(e.message))
  const snap=async name=>p.screenshot({path:'test/'+name+'.jpg',quality:92})
  p.setDefaultTimeout(5300)
  await p.waitForSelector('#load',{state:'hidden',timeout:10000})
  await p.click('#school')
  for(const [i,width,height] of [[0,1366,768],[2,390,844],[1,844,390]]){
   const k=i+1,w=i===1?-1:1,j=i+1
   const id=roomIndex(i,k,w,j)
   await p.setViewportSize({width,height})
   await p.click('#chooseClass')
   await p.locator('#gradeTab button').nth(i).click()
   await p.locator('#levelTab button').nth(k-1).click()
   assert.equal(await p.locator('[data-room]').count(),10)
   await snap('classIndex'+width)
   await p.click('[data-room="'+id+'"]')
   await p.waitForTimeout(176)
   assert.equal(await p.innerText('#mapSide'),(w>0?'南 ':'北 ')+'ABCDE'[j])
   await p.click('#readBoard')
   await p.waitForSelector('#boardPrint',{state:'visible'})
   assert.equal(await p.innerText('#lessonHeader'),data[id].title)
   const ok=await p.evaluate(()=>{
    const bounds=s=>document.querySelector(s).getBoundingClientRect(),a=bounds('#boardPrint'),b=bounds('#lessonPicker'),c=bounds('#lessonHeader')
    return a.x>b.x&&a.right<b.right&&a.y>=c.bottom&&a.height>=80
   })
   assert(ok,'board must be inside the lesson viewer')
   await snap('classRead'+width)
   await p.click('#atBoard')
   await p.waitForTimeout(250)
   assert.equal(await p.inputValue('#roomPoint'),'8')
   await snap('classVisit'+width)
   await p.selectOption('#roomPoint','1')
   await p.selectOption('#roomPoint','0')
   await p.keyboard.press('g')
   await p.waitForSelector('#lessonPicker[open]')
   await p.keyboard.press('Escape')
   await p.waitForSelector('#lessonPicker',{state:'hidden'})
   assert(await p.isVisible('#interior'))
  }
  assert.deepEqual(errors,[])
  console.log('Classroom selection, blackboard reader, mobile and landscape passed')
 },{width:1366,height:768,page})
}
main().catch(e=>{console.error(e);process.exitCode=1})
