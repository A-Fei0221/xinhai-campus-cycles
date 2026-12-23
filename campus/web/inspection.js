import {sections,studies,findStudy} from './studies.mjs'
import {showUniforms} from './showcase.mjs'

// The visitors' index and its temporary poses never mutate the GLB or the film.
export function inspections({$,open,close,activate,leave}){
 const index=$('#studyList'),bar=$('#studyBar')
 const serial=n=>String(n).padStart(2,'0')
 const buttons=new Map()
 let current=null,undo
 function pick(s){
  if(!s)return
  close();activate(s)
 }
 for(const group of sections){
  const h=document.createElement('h3'),grid=document.createElement('div')
  h.textContent=group.label
  grid.className='studyGrid'
  for(const s of studies.filter(s=>s.section===group.id)){
   const b=document.createElement('button')
   b.type='button';b.dataset.study=s.id
   b.title=s.note;b.textContent=s.name
   b.setAttribute('aria-pressed','false')
   b.onclick=()=>pick(s)
   buttons.set(s,b);grid.append(b)
  }
  index.append(h,grid)
 }
 const hash=h=>{try{history.replaceState(history.state,'',h||location.pathname+location.search)}catch{}}
 function finish(clear=true){
  if(!current)return
  undo?.();undo=null
  buttons.get(current).setAttribute('aria-pressed','false')
  if(clear&&location.hash==='#view-'+current.id)hash('')
  current=null
  document.body.classList.remove('examining')
  bar.hidden=true
 }
 function begin(s,viewer,onTexture){
  finish(false)
  current=s
  document.body.classList.add('examining')
  if(s.yaw!=null){
   const restore=showUniforms(viewer.model.people,s.yaw,s.eye[1]<88.61)
   const visible=viewer.showPeople
   if(!visible)$('#people').click()
   undo=()=>{
    restore()
    if(viewer.showPeople!==visible)$('#people').click()
   }
  }
  if(s.room!=null)viewer.model.book.touch(s.room).then(onTexture)
  bar.hidden=false
  $('#studyNum').textContent=serial(studies.indexOf(s)+1)+' / '+studies.length
  $('#studyGroup').textContent=sections.find(g=>g.id===s.section).label
  $('#studyName').textContent=s.name
  $('#studyCaption').textContent=s.note
  buttons.get(s).setAttribute('aria-pressed','true')
  hash('#view-'+s.id)
 }
 function step(direction){
  if(current)pick(studies[(studies.indexOf(current)+direction+studies.length)%studies.length])
 }
 function lens(aspect){
  const s=current
  // Reserve the edges of wide frames for the title bar and the controls.
  const minimum=s.yaw!=null?(s.id.startsWith('uniform')?1.31:1.17):1
  const scale=Math.max(minimum,Math.min(4.1,(s.yaw!=null?1.79:1.638)/aspect))
  return Math.min(103,2*Math.atan(Math.tan(s.fov*Math.PI/360)*scale)*180/Math.PI)
 }
 $('#studyPrev').onclick=()=>step(-1)
 $('#studyNext').onclick=()=>step(1)
 $('#studyReset').onclick=()=>pick(current)
 $('#studySelect').onclick=open
 $('#studyExit').onclick=leave
 return {
  get current(){return current},findStudy,step,begin,finish,lens,
  reveal(){buttons.get(current)?.scrollIntoView({block:'center'})}
 }
}
