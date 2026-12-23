import {Viewer,vector} from './engine.js'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
import {Vector3} from 'three'
const $=s=>document.querySelector(s), canvas=$('canvas'), viewer=new Viewer(canvas)
const a=new OrbitControls(viewer.camera,canvas);
a.minDistance=2;a.maxDistance=670;a.maxPolarAngle=Math.PI*.496;a.enableDamping=true;
const tracks=[
 ['苍梧路 · 校园全景',[-70,-148,92],[50,-112,68],[0,146,7],37],
 ['北门 · 迎宾大道',[4,-35,3],[-4.8,-22.5,5.8],[0,4,5.65],40],
 ['行健石 · 顺成楼',[-9.8,74.8,4.7],[7,85.5,5.4],[0,130,7.48],40],
 ['图书馆 · 天文圆顶',[177,14,34],[137,-13,32],[129,55,17],34],
 ['怡园 · 文轩亭',[123.41,149.48,1.861],[129.618,152.319,1.507],[140.03,142.7,2.157],29],
 ['校友桥 · 求实广场',[-39,265,30],[-22,251,21],[1,305,8],49],
 ['紫色跑道 · 田径场',[-204,393,35],[-160,381,18],[-124,303,8],44],
 ['新海 · 俯瞰校园',[-293,-21,217],[-176,-142,255],[0,193,0],48]
]
let index=0,t=0,run=true,manual=false,light=0
function resize(){let s=Math.min(devicePixelRatio,1.55,2160/innerWidth);viewer.resize(Math.round(innerWidth*s),Math.round(innerHeight*s))}
function name(){ $('#counter').innerText='0'+(index+1)+'　/　08'; $('#place').innerText=tracks[index][0]; $('#play').innerText=run?'暂停':'播放' }
function go(i){index=(i+tracks.length)%tracks.length;t=0;manual=false;name()}
function tog(){run=!run;manual=false;name()}
$('#prev').onclick=()=>go(index-1);$('#next').onclick=()=>go(index+1);$('#play').onclick=tog
$('#light').onclick=()=>{light=(light+1)%3;viewer.light(light);$('#light').innerText=['晴日 ◐','落日 ◐','暮色 ◐'][light]}
$('#full').onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()
a.addEventListener('start',()=>{manual=true;run=false;name()})
window.onkeydown=e=>{if(e.code=='Space'){e.preventDefault();tog()}if(e.key=='ArrowLeft')go(index-1);if(e.key=='ArrowRight')go(index+1)}
resize();window.onresize=resize
viewer.start().then(()=>{
 let prev=performance.now()
 function loop(now){
  let dt=Math.min(.08,(now-prev)*.001);prev=now
  if(run){t+=dt;if(t>10)go(index+1)}
  if(manual){a.update();viewer.target.copy(a.target)}
  else{
   const [n,p,q,o,f]=tracks[index],v=vector(p).lerp(vector(q),t/10)
   viewer.view([v.x,-v.z,v.y],o,f);a.target.copy(viewer.target)
  }
  viewer.draw(now*.001);requestAnimationFrame(loop)
 }
 name();loop(prev);$('#load').remove()
}).catch(e=>{$('#load').innerText=e.message})
