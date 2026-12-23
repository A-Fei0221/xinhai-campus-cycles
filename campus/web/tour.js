import {inspections} from './inspection.js'
import {hall} from './hall.js'
import * as T from 'three'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
import {Viewer,vector} from './engine.js'
import {at,chapters,duration,anchor} from './timeline.mjs'
const $=s=>document.querySelector(s),all=s=>[...document.querySelectorAll(s)]
const data=window.CAMPUS_DATA,canvas=$('#view'),seek=$('#seek'),thumb=$('#thumb'),music=new Audio()
const icons={
 door:'<path d="M4 21h16M6 21V3h12v18M6 3l9 2.6V21m-3-8h.35"/>',
 play:'<path d="M6 4.2q0-1.2 1.2-.6l12.3 7.5q1.2.8 0 1.6L7.2 20.4Q6 21 6 19.8Z"/>',
 pause:'<rect x="5.5" y="4" width="4" height="16" rx="1"/><rect x="14.5" y="4" width="4" height="16" rx="1"/>',
 prev:'<path d="M4.5 5v14"/><path d="M19 5 8 12l11 7Z" fill="currentColor"/>',
 next:'<path d="M19.5 5v14"/><path d="m5 5 11 7-11 7Z" fill="currentColor"/>',
 people:'<circle cx="9" cy="8" r="3.5"/><path d="M2 20c0-4.1 2.9-6.3 7-6.3s7 2.2 7 6.3M16 5c3.9.4 4.1 6.1.2 6.6M18 14.3c2.5.8 4 2.6 4 5.7"/>',
 music:'<path d="M10 18V5l10-2v13M10 9l10-2"/><ellipse cx="6.5" cy="18" rx="3.5" ry="2.6"/><ellipse cx="16.5" cy="16" rx="3.5" ry="2.6"/>',
 muted:'<path d="M11.7 4 6 9H3v6h3l5.7 5ZM16 10l5 5m-5 0 5-5"/>',
 sun:'<circle cx="12" cy="12" r="4.5"/><path d="M12 1.5V4m0 16v2.5M1.5 12H4m16 0h2.5M4.55 4.55l1.8 1.8m11.3 11.3 1.8 1.8M4.55 19.45l1.8-1.8m11.3-11.3 1.8-1.8"/>',
 gold:'<path d="M2 17h20M6 21h12M6 14a6 6 0 0 1 12 0M12 2v3M2 9l2 1M22 9l-2 1M5 4l1.8 2M19 4l-1.8 2"/>',
 moon:'<path d="M20.9 14A9.3 9.3 0 0 1 10 3.1 9.1 9.1 0 1 0 20.9 14Z"/><path d="M17.8 2.5v6.2m-3.1-3.1h6.2"/>',
 auto:'<path d="M4 11a8 8 0 0 1 13.6-5.1L20 8m0-5v5h-5M20 13A8 8 0 0 1 6.4 18L4 16m0 5v-5h5"/><circle cx="12" cy="12" r="2"/>',
 arrow:'<path d="m6 9 6 6 6-6"/>',check:'<path d="m5 12 4 4L19 6"/>',
 full:'<path d="M4 9V4h5m6 0h5v5m0 6v5h-5m-6 0H4v-5"/>',
 small:'<path d="M4 9h5V4m6 0v5h5m0 6h-5v5m-6 0v-5H4"/>',
 help:'<circle cx="12" cy="12" r="9.5"/><path d="M9.4 9a2.8 2.8 0 1 1 4.35 2.34C12.4 12.3 12 12.8 12 14m0 2.75v.32"/>',
 eye:'<path d="M2 12Q12-2 22 12 12 26 2 12Z"/><circle cx="12" cy="12" r="3.1"/>',
 map:'<path d="m3 5 6-2 6 2 6-2v16l-6 2-6-2-6 2Zm6-2v16m6 2V5"/>',
 list:'<path d="M9 5.5h12M9 12h12M9 18.5h12M3 5.5h1M3 12h1M3 18.5h1"/>',
 x:'<path d="m5 5 14 14m0-14L5 19"/>',
 back:'<path d="m9 4-5 5 5 5M4 9h10a5 5 0 0 1 0 10H9"/>',
}
function icon(name){return '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true">'+icons[name]+'</svg>'}
function button(sel,name,title){
 const el=$(sel);el.innerHTML=icon(name);el.title=title;el.setAttribute('aria-label',title)
}
for(const b of all('[data-icon]')){
 b.innerHTML=icon(b.dataset.icon)+b.innerHTML
 b.setAttribute('aria-label',b.title)
}
$('#badge').setAttribute('href','data:image/jpeg;base64,'+data['xinhai-emblem.jpg'])
$('#resume').innerHTML=icon('back')+'<span>回到镜头</span>'
$('#resume').setAttribute('aria-label','回到镜头')
const themes=['晴日','夕阳','蓝调'],themeIcons=['sun','gold','moon']
const count=chapters.length
const pad=v=>String(v).padStart(2,'0')
const clock=t=>pad(Math.floor(t/60))+':'+pad(Math.floor(t%60))
const clamp=(v,a,b)=>Math.min(b,Math.max(a,v))
const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches,touch=matchMedia('(pointer:coarse)').matches
let hallView, resumeCampus=false, previousAudio='', current=-1,running=!reduced,manual=false,ready=false,sceneTime=0,theme=-1,rate=1,viewer,orbit,audioOn=false,dirty=true
let locked=false,hover=false,dragging=false,wasRunning=false,modal=null,lastButton=null,tipTimer,hideTimer,noteTimer
let transition=null,last=0,fpsTime=0,fpsN=0,quality=1,seekKey=false
const moveKeys=new Set,stops=[],rows=[],pins=[]
const detail=inspections({$,open:()=>pane('detail'),close:()=>closePane(false),activate:showDetail,leave:()=>jump(sceneTime,false)})
function showDetail(s){
 const chapter=chapters[s.chapter]
 const t=s.shot!=null?s.time:chapter.start+.44*chapter.duration
 jump(t,false)
 clearTimeout(tipTimer);$('#tip').classList.remove('visible')
 detail.begin(s,viewer,()=>{dirty=true})
 manual=true;locked=false;viewer.anchor=null
 viewer.view(s.eye,s.aim,detail.lens(viewer.camera.aspect))
 orbit.target.copy(viewer.target)
 orbit.update();updateLight();state()
}
function notify(label){
 $('#toast').textContent=label;$('#toast').classList.add('visible')
 clearTimeout(noteTimer);noteTimer=setTimeout(()=>$('#toast').classList.remove('visible'),1700)
}
function awake(){
 if(locked)return
 document.body.classList.remove('quiet')
 clearTimeout(hideTimer)
 if((running||hallView?.playing)&&!dragging&&!hover&&!modal&&$('#lights').hidden){
  hideTimer=setTimeout(()=>{
   if((running||hallView?.playing)&&!locked&&!dragging&&!hover&&!modal&&$('#lights').hidden)document.body.classList.add('quiet')
  },touch?4750:5400)
 }
}
function toggleHud(){
 const hidden=document.body.classList.contains('quiet')
 if(hidden){locked=false;awake()}
 else{locked=true;document.body.classList.add('quiet');$('#lights').hidden=true;notify(touch?'轻触画面恢复界面':'按 H 或点一下画面恢复界面')}
}
$('#hide').onclick=toggleHud
window.addEventListener('pointermove',e=>{if(e.pointerType==='mouse')awake()},{passive:true})
document.addEventListener('focusin',e=>{if(e.target.closest('button,input')){locked=false;awake()}})
for(let el of all('nav,.transport')){
 el.onpointerenter=e=>{if(e.pointerType==='mouse'){hover=true;awake()}}
 el.onpointerleave=()=>{hover=false;awake()}
}
canvas.addEventListener('pointerdown',()=>{locked=false;awake();lightClose()})
function syncMusic(force=false){
 if(!audioOn||!(hallView?.active?hallView.playing:running)||document.hidden){music.pause();return}
 const t=hallView?.active?hallView.time:sceneTime
 const file=hallView?.active&&(data['walk-score.mp3']||data.audio?.['walk-score.mp3'])?'walk-score.mp3':'score.mp3'
 if(file!==previousAudio){music.pause();music.preload='auto';music.src=data.audio?.[file]||'data:audio/mpeg;base64,'+data[file];music.volume=.82;previousAudio=file}
 if(force||Math.abs(music.currentTime-t)>.36)music.currentTime=Math.min(duration-.03,t)
 if(music.paused)music.play().catch(e=>{
  if(e.name==='AbortError')return
  audioOn=false;button('#music','muted','开启音乐');$('#music').setAttribute('aria-pressed','false')
  notify('点音乐按钮重试')
 })
}
function toggleAudio(){
 audioOn=!audioOn
 $('#music').setAttribute('aria-pressed',String(audioOn))
 button('#music',audioOn?'music':'muted',audioOn?'关闭音乐':'开启音乐')
 if(audioOn&&!running&&!hallView?.playing)notify('继续播放时将开启配乐')
 else notify(audioOn?'放学以后　·　配乐已开':'配乐已关')
 syncMusic(true)
}
$('#music').onclick=toggleAudio
function lightClose(){$('#lights').hidden=true;$('#light').setAttribute('aria-expanded','false')}
function updateLight(){
 const i=theme<0?(hallView?.active?0:(detail.current?.light??chapters[Math.max(0,current)].light)):theme
 const s=$('#light')
 s.innerHTML=icon(themeIcons[i])+'<span>'+themes[i]+'</span>'+icon('arrow')
 s.setAttribute('aria-label','切换光照，当前'+(theme<0?'跟随镜头，':'')+themes[i])
 for(let e of all('#lights button')){
  const selected=Number(e.dataset.index)===theme
  e.classList.toggle('selected',selected);e.setAttribute('aria-pressed',String(selected))
 }
 dirty=true
}
for(let i=-1;i<3;i++){
 const el=document.createElement('button');el.dataset.index=i
 el.innerHTML=icon(i===-1?'auto':themeIcons[i])+(i===-1?'跟随镜头':themes[i])+'<span class="tick">'+icon('check')+'</span>'
 el.onclick=()=>{theme=i;lightClose();updateLight();awake();notify(theme<0?'已恢复镜头光照':themes[i]+'光照')}
 $('#lights').appendChild(el)
}
$('#light').onclick=()=>{const p=$('#lights');p.hidden=!p.hidden;$('#light').setAttribute('aria-expanded',String(!p.hidden));awake()}
document.addEventListener('pointerdown',e=>{if(!e.target.closest('#light,#lights'))lightClose()},true)
$('#people').onclick=()=>{
 viewer.showPeople=!viewer.showPeople;$('#people').setAttribute('aria-pressed',String(viewer.showPeople))
 button('#people','people',viewer.showPeople?'隐藏人物':'显示人物');notify(viewer.showPeople?'显示人物':'隐藏人物');dirty=true
}
async function fullscreen(){
 try{
  if(document.fullscreenElement)await document.exitFullscreen()
  else if(document.documentElement.requestFullscreen)await document.documentElement.requestFullscreen()
  else if(document.webkitFullscreenElement)document.webkitExitFullscreen()
  else if(document.documentElement.webkitRequestFullscreen)document.documentElement.webkitRequestFullscreen()
  else toggleHud()
 }catch{notify('当前浏览器未允许全屏')}
}
$('#full').onclick=fullscreen
function fullIcon(){
 const active=document.fullscreenElement||document.webkitFullscreenElement
 button('#full',active?'small':'full',active?'退出全屏':'全屏')
 resize()
}
document.addEventListener('fullscreenchange',fullIcon)
document.addEventListener('webkitfullscreenchange',fullIcon)
function paint(){
 const s=at(sceneTime).shot
 const swap=current!==s.index
 current=s.index
 if(swap||manual!==!$('#resume').hidden){
  $('#resume').hidden=!manual
  $('#shotNo').textContent=manual?'自由视角':pad(current+1)+' / '+count
  $('#where').textContent=manual?'拖动旋转 · 双指缩放':s.landmark
  $('#current').textContent=manual?'校园漫游':s.name
  if(swap){
   const k=$('#text');k.classList.remove('enter');void k.offsetWidth;k.classList.add('enter')
   rows.forEach((r,i)=>{r.classList.toggle('selected',i===current);r.setAttribute('aria-current',i===current?'true':'false')})
   pins.forEach(p=>p.classList.toggle('selected',Number(p.dataset.index)===current))
   updateLight()
  }
 }
 const t=clock(sceneTime)
 if($('#elapsed').textContent!==t)$('#elapsed').textContent=t
 if(!dragging)seek.value=sceneTime
 seek.setAttribute('aria-valuetext',t+' '+s.landmark)
 for(let i=0;i<count;i++){
  if(!swap&&i!==current)continue
  const p=i<current?1:i>current?0:(sceneTime-s.start)/s.duration
  stops[i].style.width=100*p+'%';stops[i].classList.toggle('accent',i===current)
 }
 $('#knob').style.left=100*sceneTime/duration+'%'
}
function state(){
 button('#play',running?'pause':'play',running?'暂停':'播放')
 paint();syncMusic(true);dirty=true;awake()
}
function jump(t,play=running){
 if(detail.current){detail.finish();updateLight()}
 sceneTime=clamp(t,0,duration-.0001)
 running=play;manual=false;moveKeys.clear();transition=null
 orbit.enableDamping=false;orbit.update();orbit.enableDamping=true
 state()
}
function go(i,play=running){
 const s=chapters[(i+count)%count]
 jump(s.start+(play?0:.427*s.duration),play)
}
function play(){
 if(!ready)return
 if(detail.current){detail.finish();updateLight()}
 if(manual){moveKeys.clear();transition=null;manual=false}
 running=!running
 if(running&&sceneTime>=duration-.015)sceneTime=0
 state()
}
$('#prev').onclick=()=>go(current-1);$('#next').onclick=()=>go(current+1);$('#play').onclick=play
$('#resume').onclick=()=>jump(sceneTime,false)
seek.max=duration;$('#length').textContent=clock(duration)
for(const s of chapters){
 const part=document.createElement('span'),fill=document.createElement('i')
 part.style.flex=s.duration+' 1 0';part.appendChild(fill);$('#ticks').appendChild(part);stops.push(fill)
 const item=document.createElement('button')
 item.innerHTML='<span class="num">'+pad(s.index+1)+'</span><img alt=""><span class="two"><strong>'+s.name+'</strong><small>'+s.landmark+'</small></span><time>'+clock(s.start)+'</time>'
 item.querySelector('img').src=data.thumbs[s.index]
 item.onclick=()=>{closePane(false);go(s.index,true)}
 rows.push(item);$('#gallery').appendChild(item)
}
function previewAt(e){
 const b=seek.getBoundingClientRect(),u=clamp((e.clientX-b.x)/b.width,0,1)
 const t=u*duration,i=at(t).shot.index
 thumb.hidden=false
 if(thumb.dataset.index!=i){
  thumb.dataset.index=String(i);thumb.querySelector('img').src=data.thumbs[i];thumb.querySelector('b').textContent=chapters[i].name
 }
 thumb.querySelector('em').textContent=clock(t)
 const limit=thumb.offsetWidth*.5+4
 thumb.style.left=clamp(u*b.width,limit-b.left,innerWidth-b.left-limit)+'px'
}
seek.onpointermove=previewAt
seek.onpointerleave=()=>{if(!dragging)thumb.hidden=true}
seek.onpointerdown=e=>{dragging=true;wasRunning=running;running=false;music.pause();seek.setPointerCapture(e.pointerId);previewAt(e)}
seek.oninput=()=>{jump(Number(seek.value),false)}
function endSeek(e){
 if(!dragging)return
 dragging=false;thumb.hidden=true;jump(Number(seek.value),wasRunning)
}
seek.onpointerup=endSeek;seek.onpointercancel=endSeek;seek.onlostpointercapture=endSeek

$('#plan').style.backgroundImage='url("'+data.plan+'")'
for(const [name,x,d,shotName] of [
 ['北门',0,2,'走进新海'],['天文台',125,56,'穹顶之下'],['行健石',0,68.47,'行健'],['钟楼',-103,90,'钟楼下'],
 ['文轩亭',140.03,142.7,'风过怡园'],['顺成楼',0,169,'铜金校徽'],['纪念装置',-110,174,'1930 — 2026'],
 ['校友桥',0,221,'过校友桥'],['登高楼',64,256,'窗边'],['紫色跑道',-163,322,'紫色跑道'],
 ['南门',0,419,'南门外'],['普爱石',0,383.11,'普爱'],['篮球场',-150,169,'球场一角'],['图书馆',122,99,'书声'],
 ['求实广场',0,297,'向心'],['修远楼',54,348,'长廊的灯'],['凌云楼',-61,345,'后排的视角']
]){
 const index=chapters.findIndex(s=>s.name===shotName)
 if(index<0)throw Error('缺少镜头 '+shotName)
 const el=document.createElement('button');el.textContent=name;el.dataset.index=index
 el.style.left=(50+(3-x)*100/482)+'%';el.style.top=(50+(d-209)*100/482)+'%'
 el.onclick=()=>{closePane(false);go(index,true)}
 $('#plan').appendChild(el);pins.push(el)
}
function tab(mode){
 const panels=[['list','tabList','gallery'],['map','tabMap','maps'],['detail','tabStudy','studyList']]
 for(const [name,button,panel] of panels){
  $('#'+panel).hidden=mode!==name
  $('#'+button).setAttribute('aria-pressed',String(mode===name))
 }
 if(mode==='list'&&current>=0)rows[current].scrollIntoView({block:'nearest'})
 if(mode==='detail')detail.reveal()
}
function pane(mode){
 if(modal)return
 lightClose();moveKeys.clear();locked=false;lastButton=document.activeElement
 modal=mode==='help'?$('#guide'):$('#drawer')
 wasRunning=running;running=false;music.pause()
 $('#veil').hidden=false;modal.hidden=false;$('#hud').inert=true
 if(mode!=='help')tab(mode)
 state();(mode==='help'?$('#ok'):$('#close')).focus({preventScroll:true})
}
function closePane(restore=true){
 if(!modal)return
 modal.hidden=true;$('#veil').hidden=true;$('#hud').inert=false;modal=null
 if(lastButton?.offsetWidth)lastButton.focus({preventScroll:true})
 if(restore){running=wasRunning;state()}
}
$('#browse').onclick=()=>pane('list');$('#map').onclick=()=>pane('map')
$('#tabList').onclick=()=>tab('list');$('#tabMap').onclick=()=>tab('map');$('#tabStudy').onclick=()=>tab('detail')
$('#close').onclick=$('#ok').onclick=$('#veil').onclick=()=>closePane()
$('#help').onclick=()=>pane('help')
function free(){
 if(!ready||hallView?.active)return
 transition=null
 if(!manual){
  running=false;manual=true;viewer.anchor=null
  orbit.target.copy(viewer.target);state()
 }
 dirty=true
}
function overhead(){
 closePane(false);detail.finish();free();updateLight()
 const z=265/Math.tan(43*Math.PI/360)/Math.min(1,viewer.camera.aspect)
 const pos=[3,210,Math.min(1621,z)]
 viewer.view(pos,[3,209,1],43)
 orbit.target.copy(viewer.target);orbit.maxDistance=1950
 orbit.update();dirty=true
}
$('#mapTop').onclick=overhead
const ray=new T.Raycaster(),ndc=new T.Vector2()
function focusHere(x,y){
 if(!ready||hallView?.active)return
 ndc.set(2*x/innerWidth-1,1-2*y/innerHeight)
 const cam=viewer.camera
 ray.setFromCamera(ndc,cam)
 const candidates=viewer.model.meshes.filter(m=>!['people','hill','skyline','distant','plant','trees'].includes(m.userData.kind))
 const hit=ray.intersectObjects(candidates,false)[0]
 if(!hit||hit.distance<1.38){notify('请双击楼体或地面');return}
 free()
 const target=hit.point.clone(),eye=cam.position.clone()
 if(target.y<.25)target.y=.25
 const r=clamp(hit.distance*.53,3.4,98.)
 const p=eye.clone().sub(target).normalize().multiplyScalar(r).add(target)
 p.y=Math.max(p.y,1.61)
 transition={time:performance.now(),eye,p,aim:orbit.target.clone(),target}
}
canvas.addEventListener('dblclick',e=>{if(e.button===0)focusHere(e.clientX,e.clientY)})
let tapStart=null,doubleStamp=0,tapX=0,tapY=0
canvas.addEventListener('pointerdown',e=>{if(e.pointerType==='touch')tapStart={x:e.clientX,y:e.clientY}})
canvas.addEventListener('pointerup',e=>{
 if(!tapStart||e.pointerType!=='touch')return
 const x=e.clientX,y=e.clientY,t=performance.now()
 if(Math.hypot(x-tapStart.x,y-tapStart.y)<9){
  if(t-doubleStamp<350&&Math.hypot(x-tapX,y-tapY)<21){doubleStamp=0;focusHere(x,y)}
  else{doubleStamp=t;tapX=x;tapY=y}
 }
 tapStart=null
})
function move(dt,now){
 const c=viewer.camera
 if(transition){
  let k=clamp((now-transition.time)/(reduced?1:745),0,1)
  k=k*k*(3-2*k);const q=transition
  c.position.lerpVectors(q.eye,q.p,k);orbit.target.lerpVectors(q.aim,q.target,k)
  dirty=true
  if(k>=1)transition=null
 }
 if(moveKeys.size>0){
  const forward=c.getWorldDirection(new T.Vector3());forward.y=0;forward.normalize()
  const right=forward.clone().cross(c.up).normalize()
  const axis=(pos,neg)=>Number(moveKeys.has(pos))-Number(moveKeys.has(neg))
  const delta=forward.multiplyScalar(axis('w','s')).addScaledVector(right,axis('d','a'))
  delta.y=axis('e','q')
  const speed=clamp(c.position.y*.44,4,46)*(moveKeys.has('shift')?2.75:1)
  delta.normalize().multiplyScalar(dt*speed);c.position.add(delta);orbit.target.add(delta);dirty=true
 }
 orbit.update()
 const y=clamp(c.position.y,.44,1850)
 if(y!==c.position.y){orbit.target.y+=y-c.position.y;c.position.y=y;dirty=true}
 if(orbit.target.y<0)orbit.target.y=0
 viewer.target.copy(orbit.target)
 const near=clamp(.019*(c.position.y-2.),.118,7)
 if(c.near!==near){c.near=near;c.updateProjectionMatrix()}
}
window.addEventListener('keydown',e=>{
 if(!ready||e.metaKey||e.ctrlKey||e.altKey)return
 const key=e.key.toLowerCase()
 if(!modal&&hallView?.active){
  if(key==='escape'&&!$('#lights').hidden){lightClose();return}
  if(key==='escape'&&locked){locked=false;awake();return}
  if(hallView.key(e,key))return
 }
 if(key==='b'&&!e.repeat&&!modal){enterSchool();return}
 if(modal){
  if(key==='escape'){closePane();return}
  if(key==='tab'){
   let btns=[...modal.querySelectorAll('button')].filter(b=>b.offsetHeight)
   if(e.shiftKey&&document.activeElement===btns[0]){e.preventDefault();btns.at(-1)?.focus()}
   else if(!e.shiftKey&&document.activeElement===btns.at(-1)){e.preventDefault();btns[0].focus()}
  }
  return
 }
 if(key==='escape'){
  if(!$('#lights').hidden){lightClose();return}
  if(locked){locked=false;awake();return}
  if(manual)jump(sceneTime,false)
  return
 }
 if(key==='h'){e.preventDefault();if(!e.repeat)toggleHud();return}
 if(key==='tab'){locked=false;awake();return}
 if(key==='i'&&!e.repeat){e.preventDefault();pane('detail');return}
 if(detail.current){
  if(key==='arrowleft'||key==='arrowright'){e.preventDefault();detail.step(key==='arrowleft'?-1:1);return}
  if(key==='r'&&!e.repeat){e.preventDefault();showDetail(detail.current);return}
 }
 if(e.code==='Space'&&e.target instanceof HTMLButtonElement&&e.target.matches(':focus-visible'))return
 if(e.target===seek&&['home','end','arrowleft','arrowright','arrowup','arrowdown'].includes(key))return
 awake()
 if(e.code==='Space'){e.preventDefault();if(!e.repeat)play()}
 if(key==='arrowleft'||key==='arrowright'){e.preventDefault();go(current+(key==='arrowleft'?-1:1))}
 if(key==='home')jump(0)
 if(key==='end')jump(duration-.02,false)
 if(key==='m'&&!e.repeat)toggleAudio()
 if(key==='f'&&!e.repeat)fullscreen()
 if(key==='g')pane('map')
 if(key==='c')pane('list')
 if(key==='?')pane('help')
 if(['w','a','s','d','q','e'].includes(key)){e.preventDefault();free();moveKeys.add(key);if(e.shiftKey)moveKeys.add('shift')}
})
window.addEventListener('keyup',e=>moveKeys.delete(e.key.toLowerCase()))
window.addEventListener('blur',()=>{moveKeys.clear();hover=false})
document.addEventListener('visibilitychange',()=>{last=performance.now();syncMusic(true)})
function resize(){
 if(!viewer)return
 let scale=Math.min(devicePixelRatio||1,touch?1.43:1.75,Math.sqrt((touch?1710000:3456000)/(innerWidth*innerHeight)))*quality
 const w=Math.max(2,Math.round(innerWidth*scale)),h=Math.max(2,Math.round(innerHeight*scale))
 viewer.resize(w,h)
 if(detail.current&&!hallView?.active){
  viewer.camera.fov=detail.lens(viewer.camera.aspect)
  viewer.camera.updateProjectionMatrix()
 }
 dirty=true
}
window.addEventListener('resize',resize)
function enterSchool(guide=false){
 if(!ready||hallView.active)return
 if(modal)closePane(false)
 detail.finish()
 resumeCampus=running;running=false;manual=false;transition=null;moveKeys.clear()
 orbit.enabled=false;lightClose();locked=false
 hallView.enter(0,guide);updateLight();dirty=true
}
$('#school').onclick=()=>enterSchool()
function leaveSchool(){
 orbit.enabled=true;locked=false;running=resumeCampus
 jump(sceneTime,running);updateLight();awake()
}
function rail(){
 const {p,o,f,r,shot}=at(sceneTime)
 const a=innerWidth/innerHeight
 const lens=2*Math.atan(Math.tan(f*Math.PI/360)*clamp(1.54/a,1,2.24))*180/Math.PI
 if(a<.9){
  const k=1-a/.9
  if(shot.name==='走进新海'){p[1]-=k*16.4;o[1]-=k*3}
  if(shot.name==='四颗星'){o[0]-=k*.707}
  if(shot.name==='1930 — 2026'){p[0]-=k*4.3}
  if(shot.name==='窗边')o[1]-=k*2.9
 }
 viewer.anchor=vector(anchor(shot.index))
 viewer.view(p,o,Math.min(89,lens),r);orbit.target.copy(viewer.target)
}
function frame(now){
 requestAnimationFrame(frame)
 if(!ready||document.hidden){last=now;return}
 const delta=Math.max(0,now-last),dt=Math.min(.17,delta*.001)
 last=now
 if(hallView.active){
  const sync=hallView.playing&&audioOn&&!music.paused&&Math.abs(music.currentTime-hallView.time)>.225?music.currentTime:null
  if(hallView.isPicking())return
  hallView.render(dt,viewer,sync)
  viewer.light(theme<0?0:theme);viewer.draw(hallView.animation)
  return
 }
 if(running){
  sceneTime+=dt
  if(sceneTime>=duration){sceneTime=0;syncMusic(true)}
  if(audioOn&&!music.paused&&Math.abs(music.currentTime-sceneTime)>.235)sceneTime=clamp(music.currentTime,0,duration-.0001)
  paint();dirty=true
  if(delta>0&&delta<400){
   fpsTime+=delta;fpsN++
   if(fpsN>=84){
    if(fpsTime/fpsN>40&&quality>.66){quality=Math.max(.65,quality*.84);resize()}
    fpsN=0;fpsTime=0
   }
  }
 }
 if(manual)move(dt,now)
 if(!dirty)return
 if(!manual)rail()
 viewer.light(theme<0?(detail.current?.light??chapters[current].light):theme);viewer.draw(detail.current?.time??sceneTime)
 dirty=false
}
function fail(msg){
 ready=false;music.pause()
 const l=$('#load');l.hidden=false;l.classList.remove('out')
 $('#loading').textContent=msg;$('#retry').hidden=false;$('#retry').onclick=()=>location.reload()
}
async function boot(){
 try{
  if(!window.DecompressionStream)throw Error('请使用支持离线解压的新版 Chrome、Edge 或 Safari')
  if(!window.WebGL2RenderingContext)throw Error('当前浏览器需要开启 WebGL 2 和硬件加速')
  viewer=new Viewer(canvas,{farSize:touch?2048:4096,nearSize:touch?1024:2048,taps:touch?8:12,samples:touch?2:4})
  orbit=new OrbitControls(viewer.camera,canvas)
  orbit.minDistance=.63;orbit.maxDistance=1950
  orbit.minPolarAngle=.002;orbit.maxPolarAngle=Math.PI-.015
  orbit.enableDamping=true;orbit.dampingFactor=.085;orbit.rotateSpeed=.51;orbit.zoomSpeed=.78
  orbit.addEventListener('start',free)
  orbit.addEventListener('change',()=>{dirty=true})
  canvas.addEventListener('webglcontextlost',e=>{e.preventDefault();fail('图形设备暂时不可用，请关闭其他大型页面后重试')})
  resize()
  $('#progress').style.width=data.audio?'71%':'8%'
  await viewer.start(n=>{
   $('#progress').style.width=Math.round(data.audio?71+n*28:n*100)+'%'
   $('#loading').textContent=n<.4?'正在载入建筑与贴图':n<.8?'正在布置绿化与街景':'正在准备光照和镜头'
  })
  hallView=hall({canvas,$,icon,clock,notify,awake,book:viewer.model.book,cards:data.curriculum,onAudio:()=>syncMusic(true),onLeave:leaveSchool,toggleHud})
  state();rail();viewer.light(chapters[0].light);viewer.draw(0)
  $('#progress').style.width='100%';$('#loading').textContent='准备就绪'
  await new Promise(resolve=>requestAnimationFrame(resolve))
  $('#load').classList.add('out')
  setTimeout(()=>{$('#load').hidden=true},550)
  ready=true;last=performance.now();requestAnimationFrame(frame);awake()
  $('#tip').textContent=touch?'拖动旋转　·　双指缩放':'拖动旋转　·　滚轮缩放　·　双击靠近'
  const tip=$('#tip');if(!reduced){tip.classList.add('visible');tipTimer=setTimeout(()=>tip.classList.remove('visible'),3370)}
  const route=location.hash.slice(1)
  const direct={south:'南门外',sign:'题名',north:'走进新海',lane:'车道旁',library:'书声',garden:'风过怡园',court:'门厅前',track:'紫色跑道',crest:'铜金校徽',basket:'球场一角'}
  const target=chapters.find(s=>s.name===direct[route])
  if(target)jump(target.start+target.duration*.44,false)
  if(route==='details')pane('detail')
  if(route.startsWith('view-')){
   const s=detail.findStudy(route.slice(5))
   if(s)showDetail(s)
  }
  if(location.hash==='#school'||location.hash==='#walk')enterSchool(location.hash==='#walk')
  if(route==='rooms'){enterSchool();hallView.list()}
  const entry=/^room-([0-9]{1,3})$/.exec(route)
  if(entry&&data.curriculum?.[+entry[1]]){enterSchool();hallView.visitRoom(data.curriculum[+entry[1]],8)}
  return true
 }catch(e){
  console.error(e);fail(/WebGL/i.test(e.message)?'无法启动 WebGL 2。请检查浏览器的图形加速设置。':e.message)
  return false
 }
}
window.xhMain=boot()
if(!data.audio)window.ready=window.xhMain
