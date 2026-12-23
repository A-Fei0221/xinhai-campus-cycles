import {schools,roomIndex} from './lessonwalk.mjs'
const grades=['高一','高二','高三'],levels=['一层','二层','三层','四层']
const bayName=n=>'ABCDE'[n]
const label=room=>(room.wing>0?'南':'北')+bayName(room.bay)
export function roomPicker({$,cards,book,current,choose,freeze}){
 const picker=$('#lessonPicker'),title=$('#lessonHeader'),sub=$('#lessonKicker')
 const grid=$('#lessonGrid'),detail=$('#lessonDetail'),board=$('#boardPrint')
 let b=0,k=1,shown=null,resume=null
 const add=(root,t,fn)=>{
  const el=document.createElement('button')
  el.type='button';el.textContent=t;el.onclick=fn;root.append(el)
  return el
 }
 const gradesUI=schools.map((n,i)=>add($('#gradeTab'),n+' · '+grades[i],()=>{b=i;draw()}))
 const floorsUI=levels.map((n,i)=>add($('#levelTab'),n,()=>{k=i+1;draw()}))
 function open(){
  if(picker.open)return
  resume=freeze()
  picker.showModal()
 }
 function select(room,target=0){
  resume=null
  picker.close()
  choose(room,target)
 }
 function draw(){
  shown=null
  grid.hidden=false;detail.hidden=true
  title.textContent='选择教室'
  sub.textContent='新海园　/　'+schools[b]+'　/　'+levels[k-1]
  gradesUI.forEach((ui,n)=>ui.setAttribute('aria-pressed',n===b))
  floorsUI.forEach((ui,n)=>ui.setAttribute('aria-pressed',n===k-1))
  for(const wing of [-1,1]){
   const div=$(wing===1?'#southRooms':'#northRooms')
   div.replaceChildren()
   for(let pos=0;pos<5;pos++){
    const j=wing<0?pos:4-pos
    const row=cards[roomIndex(b,k,wing,j)]
    const el=add(div,'',()=>select(row))
    el.dataset.room=row.id;el.title=row.title
    el.setAttribute('aria-label',schools[b]+levels[k-1]+label(row)+' · '+row.subject+' · '+row.title)
    el.setAttribute('aria-current',row.id===current().room?.id)
    const serial=document.createElement('b'),subject=document.createElement('span'),topic=document.createElement('small')
    serial.textContent=bayName(j);subject.textContent=row.subject;topic.textContent=row.title
    el.append(serial,subject,topic)
   }
  }
  picker.scrollTop=0
 }
 function list(){
  const here=current()
  b=here.building;k=Math.max(1,here.floor)
  draw();open()
  gradesUI[b].focus({preventScroll:true})
 }
 async function read(){
  const room=current().room
  if(!room)return list()
  const row=cards[room.id]
  sub.textContent=[schools[row.building],levels[row.floor],label(row),grades[row.building]+row.subject].join('　/　')
  title.textContent=row.title
  grid.hidden=true;detail.hidden=false;shown=row
  const words=$('#lessonReading')
  words.replaceChildren()
  for(const [caption,text] of [['题目',row.given+' '+row.prompt],['板书',[...row.left,...row.right].join('　')],['课后',row.follow]]){
   const p=document.createElement('p'),tag=document.createElement('b')
   tag.textContent=caption;p.append(tag,document.createTextNode(text));words.append(p)
  }
  board.width=2048;board.height=1152;board.hidden=true
  board.setAttribute('aria-label',row.title+'课堂课件')
  open()
  picker.scrollTop=0
  await book.touch(room.id)
  if(shown!==row||!picker.open)return
  const ctx=board.getContext('2d'),sheet=book.rooms.get(room.id).sheet.value.image
  ctx.fillStyle='#192124';ctx.fillRect(0,0,2048,1152)
  ctx.drawImage(sheet,0,0,1024,576,0,0,2048,1152)
  board.hidden=false
 }
 $('#chooseClass').onclick=list
 $('#indoorMap').onclick=e=>{if(e.target.closest('button'))return;list()}
 $('#readBoard').onclick=read
 $('#fromBoard').onclick=list
 $('#atBoard').onclick=()=>{if(shown)select(shown,8)}
 $('#closeClass').onclick=()=>picker.close()
 picker.onclose=()=>{shown=null;resume?.();resume=null}
 picker.addEventListener('click',e=>{
  if(e.target!==picker)return
  const b=picker.getBoundingClientRect()
  if(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom)picker.close()
 })
 return {list,read,get open(){return picker.open}}
}
