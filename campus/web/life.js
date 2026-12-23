import {Matrix4,Vector3,Quaternion,Color} from 'three'
const tau=Math.PI*2,pi=Math.PI
const pos=new Vector3(),q=new Quaternion(),s=new Vector3(),matrix=new Matrix4(),up=new Vector3(0,1,0)
const gait=new Color()
// Constant-speed travel along the lanes, including tangential transitions.
function lap(cx,cy,r,h,d){
 const L=h*2,k=Math.PI*r
 d%=2*(L+k)
 if(d<L)return [cx+r,cy-h+d,0]
 if(d<k+L){
  const a=(d-L)/r;return [cx+r*Math.cos(a),cy+h+r*Math.sin(a),a]
 }
 if(d<k+2*L)return [cx-r,cy+h-(d-L-k),pi]
 const a=(d-2*L-k)/r+pi
 return [cx+r*Math.cos(a),cy-h+r*Math.sin(a),a]
}
// A long straight section with a small semicircular return at either end.
function walk(x,y,u,v,d){
 const R=.349
 let dx=u-x,dy=v-y,l=Math.hypot(dx,dy),a=Math.atan2(-dx,dy)
 dx/=l;dy/=l
 d%=2*(l+pi*R)
 let along=0,across=0
 if(d<=l)along=d
 else if(d<l+pi*R){
  const h=(d-l)/R
  along=l+R*Math.sin(h);across=R*(1-Math.cos(h));a+=h
 }else if(d<2*l+pi*R){along=2*l+pi*R-d;across=R*2;a+=pi}
 else{
  const h=(d-2*l-pi*R)/R
  along=-R*Math.sin(h);across=R*(1+Math.cos(h));a+=pi+h
 }
 return [x+dx*along-dy*across,y+dy*along+dx*across,a]
}
export function onRoute(motion,seconds){
 const [run,a,b,c,d,start,v]=motion
 if(run>1)return [a,b,c]
 return (run?lap:walk)(a,b,c,d,start+seconds*v)
}
export function movePeople(people,seconds) {
 for(const mesh of people){
  let i=0
  for(const node of mesh.userData.actors){
   const [run,a,b,c,d,start,v,phase]=node.extras.motion
   const [x,y,r]=onRoute(node.extras.motion,seconds)
   pos.set(x,node.translation[1],-y)
   q.setFromAxisAngle(up,r);s.fromArray(node.scale)
   mesh.setMatrixAt(i,matrix.compose(pos,q,s))
   gait.r=(phase+seconds*v*tau/(run>1?1:s.x*(run?2.28:1.266)))%tau;gait.g=run;gait.b=0
   mesh.setColorAt(i,gait)
   ++i
  }
  mesh.instanceMatrix.needsUpdate=true;mesh.instanceColor.needsUpdate=true
  mesh.computeBoundingSphere()
 }
}
// Right-handed Y-up coordinates. In the sagittal plane, (forward, up)
// rotates about the actor's local X axis. Inverse kinematics keeps the stance
// foot planted whilst the centre of mass continues to move.
export const skin=`
const float twopi=6.283185307;
void hinge(inout vec2 p,inout vec2 n,vec2 o,float a){
 float c=cos(a),s=sin(a);
 mat2 r=mat2(c,s,-s,c);p=r*(p-o)+o;n=r*n;
}
void pose(inout vec4 pt,inout vec3 normal0,int id,float phase,float run){
 float t=fract(phase/twopi);
 bool second=(id>=2&&id<=9)?(id%4<2):id==11;
 float stride=fract(t+(second?.5:0.));
 vec2 p=vec2(-pt.z,pt.y),n=vec2(-normal0.z,normal0.y);
 vec2 hip=vec2(.0,.909);
 if(run>1.5){
  float breath=sin(phase),lean=-.058+.031*breath;
  if(id==1||id>=6&&id<=9){
   if(id>=6){
    bool speaking=run>2.5&&id<8;
    float lift=speaking?.426+.24*breath:.052;
    float elbow=speaking?1.041+.298*cos(phase):.21;
    if(id%2==1)hinge(p,n,vec2(0.,1.046),elbow);
    hinge(p,n,vec2(0.,1.327),lift-.126+.045*sin(phase+(second?1.83:0.)));
   }
   hinge(p,n,hip,lean);
  }else{
   float move=second?.109:-.109;
   if(id>=10)hinge(p,n,vec2(0.,.09),-move);
   hinge(p,n,hip,move);
  }
  pt.z=-p.x;pt.y=p.y-.0045;normal0.z=-n.x;normal0.y=n.y;
  return;
 }
 float bob=mix(-.047-.032*cos(2.*phase-.71),-.053-.081*cos(2.*phase-2.24),run);
 if((id>=2&&id<=5)||id>=10){
  float stance=mix(.555,.352,run);
  float length1=mix(1.266,2.28,run);
  float extent=stance*length1;
  float progress=max(0.,(stride-stance)/(1.-stance));
  float lift=sin(3.14159265*progress);
  float y=.09;
  float x=.5*extent-stride*length1;
  if(stride>=stance){
   float swing=progress*progress*(3.-2.*progress);
   x=mix(-.5,.5,swing)*extent-length1*(1.-stance)*sin(progress*twopi)/twopi;
   y+=lift*(.108+run*.193)*(.88+.43*cos(progress*3.14159));
  }
  float heel=smoothstep(stance-.18,stance,stride)*(1.-smoothstep(stance,.94,stride));
  y+=(.052+run*.086)*heel;
  vec2 toAnkle=vec2(x,y-(hip.y+bob));
  float l=clamp(length(toAnkle),.2,.8187);
  float a=.438,b=.381;
  float thigh=atan(toAnkle.x,-toAnkle.y)+acos(clamp((l*l+a*a-b*b)/(2.*a*l),-1.,1.));
  float knee=-acos(clamp((l*l-a*a-b*b)/(2.*a*b),-1.,1.));
  if(id>=10){
   float foot=-(.36+.38*run)*heel-.19*lift+.127*(1.-smoothstep(.0,.115,stride));
   hinge(p,n,vec2(0.,.09),foot-thigh-knee);
  }
  if(id>=10 || id%2==1)hinge(p,n,vec2(0.,.471),knee);
  hinge(p,n,hip,thigh);
 }else{
  if(id>=6&&id<=9){
   if(id%2==1)hinge(p,n,vec2(0.,1.046),mix(.311,1.27,run));
   hinge(p,n,vec2(0.,1.327),mix(-.14,-.45,run)-(.348+run*.271)*cos(twopi*stride+.071));
  }
  hinge(p,n,hip,-.044-.165*run+.018*sin(2.*phase));
 }
 pt.z=-p.x;pt.y=p.y+bob;normal0.z=-n.x;normal0.y=n.y;
}
`
