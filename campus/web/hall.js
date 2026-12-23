import {roomPicker} from './rooms.js'
import {guided,routeTime,walkMarks} from './bell.mjs'
import {look,lens,walkStep,spot,schools,spaces,labelAt,clamp,blockAt,blocks,floorAt,height,classroomAt} from './lessonwalk.mjs'

export function hall({canvas,$,icon,clock,notify,awake,onAudio,onLeave,toggleHud,book,cards}){
 const panel=$('#interior'), seek=$('#walkSeek'),pad=$('#pad'),knob=pad.querySelector('i')
 const building=$('#building'),floor=$('#storey'),dest=$('#roomPoint')
 const options=(el,all)=>all.forEach((s,i)=>el.add(new Option(s,String(i))))
 options(building,schools.map((name,i)=>name+' · '+['高一','高二','高三'][i]));options(floor,['院底','一层','二层','三层','四层'])
 options(dest,['教室后排','讲台回望','玻璃长廊','折返楼梯','玻璃门厅','下沉内院','台阶上方','桥下通道','黑板前'])
 const keys=new Set
 const state={active:false,playing:false,time:0,animation:0,tag:'',eye:null,scrub:false,rate:1}
 let dx=0,dy=0,yawAim=0,pitchAim=0,pointer=null,ctrl=null,angle=0,px=0,py=0,pace=0,follow=false
 let lastName='',i=0,k=2,id=0,wing=-1,bay=3
 const picker=roomPicker({$,book,cards,
  current:()=>({building:i,floor:k,room:classroomAt(state.eye.p)}),
  choose:visitRoom,
  freeze:()=>{
   clear()
   const resume=state.playing
   if(resume)stop(false)
   return ()=>{if(resume&&state.active)go(state.time,true)}
  }
 })
 function visitRoom(r,point=0){
  building.value=r.building
  floor.value=r.floor
  dest.value=point
  wing=r.wing
  bay=r.bay
  jumpPoint('room')
 }
 function setEye(eye){
  state.eye=eye;yawAim=eye.yaw;pitchAim=eye.pitch
 }
 function hud(){
  $('#follow').innerHTML=icon(state.playing?'pause':'play')+(state.playing?'暂停跟走':state.time<.02||state.time>routeTime-.01?'下课路线':'继续跟走')
  $('#follow').title=state.playing?'暂停下课路线':'从路线位置继续'
  $('#follow').setAttribute('aria-pressed',String(state.playing))
  $('#travelMode').textContent=state.playing?'下课路线':follow?'已暂停':'自由行走'
  panel.classList.toggle('guiding',state.playing)
  awake()
 }
 function display(){
  let [name,where]=labelAt(state.eye.p)
  const q=state.eye.p
  const b=blockAt(q[0],q[1]),j=floorAt(q[2])
  const room=classroomAt(q)
  const key=(room?.id??-1)+'-'+id+b+name+where+j+(follow?1:0)+(q[1]<blocks[b][1]?'N':'S')
  if(lastName!==key){
   lastName=key
   i=b;k=j
   if(room){wing=room.wing;bay=room.bay}
   else if(j&&Math.abs(q[1]-blocks[b][1])>9.89)wing=q[1]<blocks[b][1]?-1:1
   const lesson=room&&cards[room.id]
   $('#readBoard').hidden=!lesson
   $('#schoolName').textContent=name+(lesson?' · '+lesson.subject:'')
   $('#roomStatus').textContent=where
   const loc=where.includes('楼梯')||where.includes('梯厅')?3:where.includes('长廊')?2:where.includes('门厅')?4:where.includes('桥下')?7:where.includes('教室')?id===1||id===8?id:0:where.includes('侧门')||where.includes('楼外')?5:j?6:5
   building.value=i;floor.value=k;dest.value=loc;id=loc
   $('#mapArea').textContent=schools[b]+' · '+['院底','一层','二层','三层','四层'][j]
   $('#mapSide').textContent=(q[1]<blocks[i][1]?'北':'南')+(room?' '+'ABCDE'[room.bay]:'侧')
   const sc=b===0?1:-1,up=b===2?-1:1
   $('#walls').setAttribute('transform','translate('+(b===0?0:94)+' '+(b===2?54:0)+') scale('+sc+' '+up+')')
  }
  let x=blocks[b][0]===1?94-q[0]:-q[0],z=q[1]-blocks[b][1]+27
  $('#player').setAttribute('transform','translate('+clamp(x,1.8,92.2)+' '+clamp(z,1.4,52.6)+') rotate('+(180-state.eye.yaw*180/Math.PI)+')')
  const tc=clock(state.time)
  if(tc!==$('#walkTime').textContent)$('#walkTime').textContent=tc
  if(!state.scrub)seek.value=state.time
  seek.style.setProperty('--progress',100*state.time/routeTime+'%')
 }
 function clear(){keys.clear();dx=0;dy=0;ctrl=null;pointer=null;knob.style.transform=''}
 function stop(free=true){
  if(!state.playing&&(!follow||!free))return
  state.playing=false
  if(free)follow=false
  hud();onAudio()
 }
 function enter(t=0,run=false){
  panel.hidden=false;document.body.classList.add('inside')
  wing=-1;bay=3
  state.active=true;clear();lastName='';id=0
  state.time=t;state.animation=t;state.playing=run;follow=run
  setEye(guided(t).eye)
  display();hud();onAudio()
  if(!run)notify(matchMedia('(pointer:coarse)').matches?'左侧摇杆行走　·　拖动画面环顾':'WASD 行走　·　拖动环顾　·　空格跟走')
 }
 function leave(){
  state.playing=false;state.active=false;clear();panel.hidden=true
  document.body.classList.remove('inside')
  onLeave()
 }
 function jumpPoint(change){
  let a=Number(building.value),h=Number(floor.value),u=Number(dest.value)
  if(change==='floor'){
   if(h===0&&(u<4||u===8))u=4
   if(h!==0&&u>3&&u!==8)u=0
  }
  if((u<4||u===8)&&!h)h=2
  if(u===6)h=1
  if(u>3&&u!==6&&u!==8)h=0
  if(change==='building'){wing=-1;bay=2-blocks[a][0]}
  id=u;i=a;k=h;lastName='';clear();stop()
  setEye(look(...spot(i,k,id,wing,bay)))
  display();hud();canvas.focus?.({preventScroll:true})
 }
 dest.onchange=()=>jumpPoint('point')
 floor.onchange=()=>jumpPoint('floor')
 building.onchange=()=>jumpPoint('building')
 function go(t,play){
  state.time=clamp(t,0,routeTime);state.animation=state.time
  clear();state.playing=play;follow=true
  setEye(guided(state.time).eye)
  display();hud();onAudio()
 }
 function toggle(){
  if(state.playing)stop(false)
  else go(state.time>=routeTime-.02?0:state.time,true)
 }
 $('#follow').onclick=toggle;$('#restart').onclick=()=>go(0,true)
 $('#leave').onclick=leave;$('#clean').onclick=toggleHud
 $('#jumpMark').onclick=()=>go(walkMarks.find(p=>p.start>state.time+.08)?.start||0,true)
 $('#walkEnd').textContent=clock(routeTime);seek.max=routeTime
 let resume=false
 seek.onpointerdown=e=>{state.scrub=true;resume=state.playing;stop(false);seek.setPointerCapture(e.pointerId)}
 seek.oninput=()=>go(+seek.value,false)
 seek.onpointerup=seek.onpointercancel=seek.onlostpointercapture=()=>{
  if(state.scrub){state.scrub=false;go(+seek.value,resume)}
 }
 const useStick=e=>{
  if(e.pointerId!==ctrl)return
  const b=pad.getBoundingClientRect(),p=e.clientX-b.x-b.width/2,q=e.clientY-b.y-b.height/2
  let radius=b.width*.336,l=Math.max(radius,Math.hypot(p,q))
  dx=p/l;dy=q/l;knob.style.transform='translate('+dx*radius+'px,'+dy*radius+'px)'
 }
 pad.onpointerdown=e=>{e.preventDefault();stop();ctrl=e.pointerId;pad.setPointerCapture(ctrl);useStick(e)}
 pad.onpointermove=useStick
 pad.onpointercancel=pad.onpointerup=pad.onlostpointercapture=e=>{if(e.pointerId===ctrl){ctrl=null;dx=0;dy=0;knob.style.transform=''}}
 canvas.addEventListener('pointerdown',e=>{
  if(!state.active||e.button!==0||pointer!=null)return
  pointer=e.pointerId;px=e.clientX;py=e.clientY;canvas.setPointerCapture(pointer)
 })
 canvas.addEventListener('pointermove',e=>{
  if(!state.active||pointer!==e.pointerId)return
  if(Math.abs(e.clientX-px)+Math.abs(e.clientY-py)<.8)return
  stop()
  let scale=1.9/Math.max(305,Math.min(innerWidth,innerHeight))
  yawAim-=(e.clientX-px)*scale;pitchAim=clamp(pitchAim+(e.clientY-py)*scale,-1.417,1.389)
  px=e.clientX;py=e.clientY
 })
 for(const name of ['pointerup','pointercancel','lostpointercapture'])canvas.addEventListener(name,e=>{if(pointer===e.pointerId)pointer=null})
 canvas.addEventListener('wheel',e=>{
  if(!state.active)return
  e.preventDefault();stop()
  state.eye.f=clamp(state.eye.f+e.deltaY*.035,30,88)
 },{passive:false})
 function key(e,key){
  if(picker.open)return true
  if(key==='g'&&!e.repeat){picker.list();return true}
  if(key==='l'&&!e.repeat){picker.read();return true}
  if(key==='escape'||key==='b'){if(!e.repeat)leave();return true}
  if(e.target===seek||e.target instanceof HTMLSelectElement)return key!=='h'
  if(key===' '){
   if(e.target instanceof HTMLButtonElement&&e.target.matches(':focus-visible'))return true
   e.preventDefault();if(!e.repeat)toggle();return true
  }
  if(key==='r'&&!e.repeat){go(0,true);return true}
  if(['w','a','s','d','arrowup','arrowdown','arrowleft','arrowright','shift'].includes(key)){
   e.preventDefault();stop();keys.add(key);if(e.shiftKey)keys.add('shift');return true
  }
  return !['m','f','h','tab'].includes(key)
 }
 window.addEventListener('keyup',e=>keys.delete(e.key.toLowerCase()))
 window.addEventListener('blur',clear)
 function render(dt,viewer,sync){
  if(picker.open)return
  if(state.playing){
   state.time=clamp(sync??state.time+dt,0,routeTime);state.animation=state.time
   setEye(guided(state.time).eye)
   if(state.time>=routeTime-.018){stop(false);notify('到达修远楼外　·　可以自由行走')}
  }else{
   const eye=state.eye
   if(!follow)state.animation+=dt
   const get=(k)=>keys.has(k)?1:0
   yawAim+=dt*(get('arrowright')-get('arrowleft'))*1.346
   eye.yaw=mix(eye.yaw,yawAim,1-Math.exp(-21.3*dt))
   eye.pitch=mix(eye.pitch,pitchAim,1-Math.exp(-21.3*dt))
   let strafe=get('d')-get('a')+dx,fwd=get('w')-get('s')+get('arrowup')-get('arrowdown')-dy
   if(fwd||strafe){
    const rate=(keys.has('shift')?3.83:1.94)*dt/Math.max(1,Math.hypot(fwd,strafe))
    let u=Math.sin(eye.yaw),v=Math.cos(eye.yaw)
    eye.p=walkStep(eye.p,(u*fwd+v*strafe)*rate,(v*fwd-u*strafe)*rate)
   }
  }
  const {p,o,f}=lens(state.eye)
  const a=innerWidth/innerHeight
  let vf=2*Math.atan(Math.tan(f*Math.PI/360)*clamp(1.39/a,1,1.781))*180/Math.PI
  viewer.anchor=null;viewer.view(p,o,Math.min(92,vf),state.playing?guided(state.time).r:0);display()
 }
 const mix=(a,b,k)=>a+(b-a)*k
 return Object.assign(state,{enter,leave,render,key,go,visitRoom,list:picker.list,isPicking:()=>picker.open})
}
