import {dusk} from './dusk.js'
import {Finish} from './finish.js'
import {movePeople} from './life.js'
import * as T from 'three'
import {sky,loadSite} from './load.js'
import {vertex,depthFrag,fragment,skyVert,skyFrag} from './shaders.js'
export const vector=([x,d,h])=>new T.Vector3(x,h,-d)
const U=x=>({value:x}), vec=(...a)=>new T.Vector3(...a);
const themes=[
 {sun:[.8,.73,.51],beam:[1.64,1.456,1.19],zenith:[.346,.433,.557],haze:[.745,.873,1.08],gain:.94,rot:.59497,fog:1.},
 {sun:[.945,.309,-.236],beam:[2.155,1.227,.643],zenith:[.386,.412,.521],haze:[1.08,.738,.52],gain:1.05,rot:.61181,fog:1.122},
 {sun:[.74,.48,-.32],beam:[.072,.082,.122],zenith:[.114,.173,.297],haze:[.218,.324,.558],gain:.447,rot:.59448,fog:1.219}
];
function shadowTarget(size){
 const depth=new T.DepthTexture(size,size,T.UnsignedIntType);depth.compareFunction=T.LessEqualCompare;depth.magFilter=T.LinearFilter;depth.minFilter=T.LinearFilter;
 return new T.WebGLRenderTarget(size,size,{type:T.UnsignedByteType,depthTexture:depth,depthBuffer:true,magFilter:T.NearestFilter,minFilter:T.NearestFilter})
}
export class Viewer {
 constructor(canvas,options={}){
  const r=this.r=new T.WebGLRenderer({canvas,alpha:false,antialias:options.post===false,preserveDrawingBuffer:!!options.test,powerPreference:'high-performance'});
  const scene=this.scene=new T.Scene(),camera=this.camera=new T.PerspectiveCamera(43,1,.29,2800);
  this.showPeople=true;camera.layers.enable(1);
  this.target=vector([0,158,11]);this.index=-1;this.last=vec(1e5,0,0);
  this.resize(options.width||innerWidth,options.height||innerHeight);
  this.fade=1
  if(options.post!==false)this.finish=new Finish(this.w,this.h,options)
  const A=options.farSize||4096,B=options.nearSize||2048;
  const u=this.u={time:U(0),env:U(null),skyU:U(.59),skyGain:U(1.),sun:U(vec(0,1,0)),beam:U(vec()),haze:U(vec()),zenith:U(vec()),fogScale:U(1),night:U(0),golden:U(0),
   shadeMap:U(null),nearMap:U(null),texels:U(new T.Vector2(1/A,1/B)),shadePV:U(new T.Matrix4()),nearPV:U(new T.Matrix4()),tiles:U(null)};
  u.bakedLights=U(null);u.reflectMode=U(0);u.reflection=U(null);u.reflectionPV=U(new T.Matrix4());
  this.actors=shadowTarget(1536);u.actorMap=U(this.actors.depthTexture);u.actorPV=U(new T.Matrix4());u.showPeople=U(1);
  this.mirror=new T.WebGLRenderTarget(800,450,{generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter});
  this.farShadow=shadowTarget(A);this.nearShadow=shadowTarget(B);
  const mk=(v,f,opts)=>new T.ShaderMaterial({uniforms:u,vertexShader:v,fragmentShader:f,glslVersion:T.GLSL3,...opts});
  this.mat=mk(vertex,fragment,{side:T.DoubleSide});
  this.glassMat=mk(vertex,fragment,{side:T.DoubleSide,transparent:true,forceSinglePass:true,depthWrite:false});
  this.depthMat=mk(vertex,depthFrag,{colorWrite:false,side:T.DoubleSide});
  this.skybox=new T.Mesh(new T.BoxGeometry(1,1,1),mk(skyVert,skyFrag,{depthWrite:false,side:T.BackSide}));
  this.skybox.frustumCulled=false;this.skybox.renderOrder=40;scene.add(this.skybox);
 }
 resize(w,h){this.w=w;this.h=h;this.finish?.resize(w,h);this.r.setSize(w,h,false);this.camera.aspect=w/h;this.camera.updateProjectionMatrix()}
 async start(onProgress){
  this.skies=await Promise.all([0,1,2].map(i=>sky('sky'+i+'.jpg')));
  this.model=await loadSite(this.scene,this.mat,onProgress,this.glassMat);
  this.lamps=dusk(this.scene,this.model.lights,this.u);
  this.scene.updateMatrixWorld(true);this.light(0);onProgress?.(.84);
 }
 light(i){
  if(i===this.index)return;
  const a=themes[i];this.index=i;const u=this.u;
  for(const key of ['sun','beam','haze','zenith'])u[key].value.fromArray(a[key]);
  u.sun.value.normalize();u.skyU.value=a.rot;u.skyGain.value=a.gain;u.env.value=this.skies[i];u.night.value=i===2?1:0;u.golden.value=i===1?1:0;u.fogScale.value=a.fog;
  if(i===2)this.camera.layers.enable(2);else this.camera.layers.disable(2);
  this.updateShadow(this.farShadow,vec(0,8,-190),355,u.shadePV);
  u.shadeMap.value=this.farShadow.depthTexture;this.last.x=1e5;
 }
 updateShadow(buf,f,size,uniform,actors=false){
  const {scene,skybox,r,u}=this;
  const L=new T.OrthographicCamera(-size,size,size,-size,8,1080);
  if(actors)L.layers.set(1);
  L.position.copy(f).addScaledVector(u.sun.value,530);L.lookAt(f);L.updateMatrixWorld();
  uniform.value.multiplyMatrices(L.projectionMatrix,L.matrixWorldInverse);
  skybox.visible=false;scene.overrideMaterial=this.depthMat;
  r.setRenderTarget(buf);r.render(scene,L);r.setRenderTarget(null);
  scene.overrideMaterial=null;skybox.visible=true;
 }
 view(p,t,fov=43,roll=0){
  const cam=this.camera;cam.position.copy(vector(p));this.target.copy(vector(t));cam.lookAt(this.target);cam.rotateZ(roll);
  cam.fov=fov;cam.near=(Math.abs(p[0])<94&&p[1]>229&&p[1]<369&&p[2]<22)?.059:Math.max(.23,Math.min(12.,(cam.position.y-2.1)*.045));cam.updateProjectionMatrix();
 }
 reflectWater(){
  const {camera:c,scene,u,r,mirror}=this;
  u.reflectMode.value=0;u.reflection.value=null;
  if(c.position.distanceToSquared(vec(145,0,-163))>90*90 && c.position.distanceToSquared(vec(194,0,-240))>78*78)return;
  const d=c.getWorldDirection(new T.Vector3()), h=.103;
  const t=c.position.clone().addScaledVector(d,39);
  if(t.x<72||c.position.y<h+.01)return;
  const scale=this.w>2400?.7:.52;
  mirror.setSize(Math.max(240,Math.round(this.w*scale)),Math.max(150,Math.round(this.h*scale)));
  const cam=c.clone();cam.position.y=2*h-c.position.y;
  cam.up.set(0,1,0).applyQuaternion(c.quaternion);cam.up.y*=-1;
  d.y*=-1;cam.lookAt(cam.position.clone().add(d));cam.updateMatrixWorld();
  u.reflectionPV.value.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse);
  u.reflectMode.value=1;this.skybox.position.copy(cam.position);
  r.setRenderTarget(mirror);r.render(scene,cam);r.setRenderTarget(null);
  u.reflectMode.value=2;u.reflection.value=mirror.texture;this.skybox.position.copy(c.position);
 }
 draw(time){
  const {r,camera,scene,u}=this;u.time.value=time;
  this.skybox.position.copy(camera.position);
  this.model.book.update(camera.position);
  for(const m of this.model.inside)m.visible=m.userData.center.distanceToSquared(camera.position)<m.userData.r2;
  const c=this.anchor||camera.position.clone().lerp(this.target,.61);
  if(this.last.distanceTo(c)>(this.anchor ? .012 : 23)){
   this.last.copy(c);this.updateShadow(this.nearShadow,c,73,u.nearPV);u.nearMap.value=this.nearShadow.depthTexture;
  }
  this.u.showPeople.value=this.showPeople?1:0;
  if(this.showPeople){
   camera.layers.enable(1);
   movePeople(this.model.people,time);
   if(camera.position.y<190.&&this.index!==2){
    let ao=camera.position.clone().addScaledVector(camera.getWorldDirection(new T.Vector3()),Math.min(80.,12+camera.position.distanceTo(this.target)*.59));
    ao.y=2.2;ao.x=Math.round(ao.x*12.)/12.;ao.z=Math.round(ao.z*12.)/12.;
    this.updateShadow(this.actors,ao,66,u.actorPV,true)
   }else this.u.showPeople.value=0;
  }else camera.layers.disable(1);
  this.lamps.material.uniforms.height.value=this.h;
  this.reflectWater();
  if(this.finish)r.setRenderTarget(this.finish.frame);
  r.render(scene,camera)
  this.count=[r.info.render.calls,r.info.render.triangles];
  this.finish?.draw(r,camera,this.index,this.fade)
 }
}
