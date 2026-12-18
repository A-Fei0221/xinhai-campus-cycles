#version 330
uniform sampler2D viewDepth;
uniform sampler2D color0,color1,color2,z0,z1,z2;
uniform mat4 m0,m1,m2,back;
uniform float moment,startFrame;
uniform vec3 eye;
uniform vec2 px;
out vec4 frag;
vec3 deform(vec3 p,float frame){
 float u=p.x/4.3;float t=(frame+startFrame)/24.;
 p.y+=u*(.32*sin(8.*u-4.1*t)+.17*sin(p.z*2.+11.*u-6.3*t));
 p.z+=.13*u*cos(7.*u-4.1*t);
 return p;
}
vec4 project0(sampler2D colorTex,sampler2D depthTex,mat4 m,vec4 world,float frame,bool moving,out vec3 backup,out float margin){
 vec4 pos=m*(moving?vec4(deform(world.xyz,frame),1.):world);
 vec3 q=pos.xyz/pos.w*.5+.5;
 vec2 st=q.xy;
 vec2 edge=min(st,1.-st);
 margin=smoothstep(-.0002,.003,min(edge.x,edge.y));
 vec3 rgb=texture(colorTex,st).rgb;
 backup=rgb;
 float error=(q.z-texture(depthTex,st).r)*pos.w/.36;
 float confidence=pos.w>1900.?step(.9999997,texture(depthTex,st).r):1.-smoothstep(.0013,.0075,abs(error));
 if(confidence<.4&&margin>0.&&pos.w<1900.){
  float best=abs(error);vec2 hit=st;
  for(int j=0;j<4;j++){
   vec2 at=st+px*(j==0?vec2(1,0):j==1?vec2(-1,0):j==2?vec2(0,1):vec2(0,-1));
   float e=abs((q.z-texture(depthTex,at).r)*pos.w/.36);
   if(e<best){best=e;hit=at;}
  }
  float secondary=.86*(1.-smoothstep(.001,.007,best));
  if(secondary>confidence){confidence=secondary;rgb=texture(colorTex,hit).rgb;}
 }
 float weight=margin*(.0000008+confidence);
 return vec4(rgb*weight,weight);
}
void main(){
 vec2 uv=gl_FragCoord.xy*px;
 float d=texture(viewDepth,uv).r;
 vec4 p=back*vec4(uv*2.-1.,2.*d-1.,1.);
 p/=p.w;
 if(d>=1.)p=vec4(normalize(p.xyz-eye)*3000.+eye,1.);
 bool moving=p.x>=-.025&&p.x<4.38&&abs(p.y-92.)<1.66&&p.z>17.67&&p.z<22.04;
 if(moving){
  p.z-=.13*(p.x/4.3)*cos(7.*(p.x/4.3)-4.1*(moment+startFrame)/24.);
  p.y-=deform(p.xyz,moment).y-p.y;
 }
 float u=moment<90.?moment/90.:1.+(moment-90.)/89.;
 vec3 weights=pow(max(vec3(0.),1.-abs(vec3(0.,1.,2.)-u)),vec3(1.37));
 weights+=.001;
 vec3 ca,cb,cc;float ea,eb,ec;
 vec4 a=project0(color0,z0,m0,p,0.,moving,ca,ea);
 vec4 b=project0(color1,z1,m1,p,90.,moving,cb,eb);
 vec4 c=project0(color2,z2,m2,p,179.,moving,cc,ec);
 vec4 sum=a*weights.x+b*weights.y+c*weights.z;
 vec3 col=sum.w<1e-8?(ca*weights.x+cb*weights.y+cc*weights.z)/(weights.x+weights.y+weights.z):sum.rgb/max(sum.w,1e-9);
 // gentle photographic contrast and falloff
 col=col*1.044-.018;
 col*=1.026-.167*dot(uv-.5,uv-.5);
 frag=vec4(col,1.);
}



