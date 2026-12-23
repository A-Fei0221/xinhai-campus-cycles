import {skin} from './life.js'
export const vertex=`
attribute vec3 pigment;
attribute vec4 props;
varying vec3 wp;
varying vec3 wn;
varying vec2 vTex;
varying vec3 vColor;
flat out vec4 par;
uniform float time;
${skin}
void main(){
  vec4 p=vec4(position,1.0);
  vec3 n=normal;
  vColor=pigment;
  #ifdef USE_INSTANCING
   #ifdef USE_INSTANCING_COLOR
    if(props.z>0. && props.y!=1. && props.y!=11.)pose(p,n,int(props.z),instanceColor.x,instanceColor.y);
   #endif
   p=instanceMatrix*p;
   mat3 mat=mat3(instanceMatrix);
   n=mat*(n/vec3(dot(mat[0],mat[0]),dot(mat[1],mat[1]),dot(mat[2],mat[2])));
   #ifdef USE_INSTANCING_COLOR
    if (props.y==4.0) vColor*=instanceColor;
   #endif
  #endif
  p=modelMatrix*p;
  wn=normalize(mat3(modelMatrix)*n);
  if(props.y==6.0){
   float w=uv.x;float a=9.7*w-time*3.4-1.35*uv.y;
   p.z+=w*(.27*sin(a)+.13*cos(1.89*a));p.y+=w*.16*sin(a*.9);
   wn=normalize(wn+vec3(.38*cos(a)*w,.08*sin(a),0.0));
  }
  if(props.y==4.0){
   float w=sin(time*1.15+p.x*.83+p.z*.39);
   p.x+=.034*(.3+uv.y)*w; p.z+=.031*(.5+uv.y)*cos(time+p.z*1.1);
  }
  par=props;
  vTex=uv;
  wp=p.xyz;
  gl_Position=projectionMatrix*viewMatrix*p;
}`;
export const depthFrag=`
precision highp sampler2DArray;
uniform sampler2DArray tiles;
varying vec2 vTex;
flat in vec4 par;
out vec4 outColor;
void main(){
 if(par.y==11.)discard;
 if(par.w>.5 && texture(tiles,vec3(vTex,par.x)).a<.4)discard;
 outColor=vec4(1.);
}`;
export const skyLib=`
uniform vec3 sun;
uniform float time;
uniform vec3 beam;
uniform vec3 zenith;
uniform vec3 haze;
uniform float night;
uniform float golden;
uniform float skyU;
uniform float skyGain;
uniform sampler2D env;
vec3 skyRadiance(vec3 d,float blur){
 vec2 uv=vec2((atan(d.x,-d.z)-atan(sun.x,-sun.z))*.159154943+skyU+time*.00012,clamp(1.-asin(clamp(d.y,-1.,1.))*.63662,.001,.998));
 vec3 a=textureLod(env,uv,blur).rgb;
 vec3 c=(exp2(7.*a)-1.)/6.;
 c*=skyGain;
 float sd=max(0.,dot(d,sun));
 c=mix(c,c*vec3(1.25,.81,.62),golden*.37);
 c*=mix(vec3(1.),vec3(.42,.57,1.),night);
 c+=beam*(pow(sd,355.)*.18+1.85*pow(sd,3700.)+19.*smoothstep(.99993,.99997,sd));
 return mix(haze,c,smoothstep(-.053,.135,d.y));
}
vec3 film(vec3 c){
 c*=1.06;
 c=max(c,vec3(0.));
 c=(c*(2.24*c+.12))/(c*(2.04*c+.72)+.246);
 c=mix(vec3(dot(c,vec3(.23,.68,.09))),c,1.014);
 return pow(max(c,vec3(0.)),vec3(.454545));
}
`;
export const skyVert=`
out vec3 rayDir;
void main(){
 rayDir=position;
 gl_Position=(projectionMatrix*viewMatrix*modelMatrix*vec4(position,1.)).xyww;
}`;
export const skyFrag=skyLib+`
in vec3 rayDir;
out vec4 outColor;
void main(){
 vec3 d=normalize(rayDir);
 vec3 c=skyRadiance(d,0.);
 if(night>.5){
  float dark=1.-smoothstep(15.,81.,length(cameraPosition.xz-vec2(clamp(cameraPosition.x,-80.,80.),-332.)));
  float grad=smoothstep(.045,.353,d.y);
  c=mix(c,mix(vec3(.018,.028,.061),vec3(.00052,.00079,.0027),grad)+.0008*c,dark);
 }
 outColor=vec4(film(c),1.);
}
`;
export const fragment=skyLib+`
precision highp sampler2DArray;
precision highp sampler2DShadow;
uniform sampler2DArray tiles;
#ifdef STUDY
uniform sampler2D sheet;
uniform vec4 tile;
#endif
uniform sampler2DShadow shadeMap;
uniform sampler2DShadow nearMap;
uniform mat4 actorPV;
uniform highp sampler2DShadow actorMap;
uniform int showPeople;
uniform mat4 shadePV;
uniform mat4 nearPV;
uniform vec2 texels;
uniform float fogScale;
uniform mat4 reflectionPV;
uniform sampler2D reflection;
uniform sampler2D bakedLights;
uniform int reflectMode;
varying vec3 wp;
varying vec3 wn;
varying vec2 vTex;
varying vec3 vColor;
flat in vec4 par;
out vec4 outColor;
float hash12(vec2 p){vec3 p3=fract(vec3(p.xyx)*.1031);p3+=dot(p3,p3.yzx+33.33);return fract((p3.x+p3.y)*p3.z);}
float noise2(vec2 p){
 vec2 i=floor(p),t=fract(p); t=t*t*(3.-2.*t);
 return mix(mix(hash12(i),hash12(i+vec2(1,0)),t.x),mix(hash12(i+vec2(0,1)),hash12(i+1.),t.x),t.y);
}
float pcf(sampler2DShadow sm,vec3 p,float px){
 vec2 t=vec2(px*.675,px*.296);
 return .25*(texture(sm,vec3(p.xy+t,p.z))+texture(sm,vec3(p.xy-t,p.z))+
 texture(sm,vec3(p.xy+vec2(-t.y,t.x),p.z))+texture(sm,vec3(p.xy+vec2(t.y,-t.x),p.z)));
}
float shadow(vec3 n){
 float sl=1.-max(0.,dot(n,sun));
 vec3 p=(shadePV*vec4(wp+n*(.09+.124*sl),1.)).xyz*.5+.5;
 vec3 l=(nearPV*vec4(wp+n*(.024+.055*sl),1.)).xyz*.5+.5;
 p.z-=.000076;l.z-=.000029;
 float weight=smoothstep(.0,.095,min(min(l.x,l.y),1.-max(l.x,l.y)));
 if(weight>.999)return pcf(nearMap,l,texels.y);
 float s=(max(p.x,p.y)>1.||min(p.x,p.y)<0.)?1.:pcf(shadeMap,p,texels.x);
 return weight>.001?mix(s,pcf(nearMap,l,texels.y),weight):s;
}
void main(){
 if(reflectMode==1 && (wp.y<.137 || par.y==3.))discard;
 vec3 n=normalize(wn);
 vec3 toEye=cameraPosition-wp;
 float dst=length(toEye);
 vec3 V=toEye/max(dst,.0001);
 int k=int(par.y+.5);
 #ifdef STUDY
 vec4 tex=texture(sheet,tile.xy+vTex*tile.zw);
 #else
 vec4 tex=texture(tiles,vec3(vTex,par.x));
 #endif
 if(par.w>.5 && tex.a<.37)discard;
 vec3 albedo=pow(max(vColor*tex.rgb,vec3(0.)),vec3(2.2));
 if(!gl_FrontFacing && k!=4)n=-n;
 vec3 r=reflect(-V,n);
 float ndv=max(dot(n,V),0.);
 float ndl=dot(n,sun);
 float occ=1.;
 if(k==7){
  float grassMask=.4*noise2(wp.xz*.43)+.6*noise2(wp.xz*.099);
  albedo*=mix(vec3(.61,.67,.71),vec3(1.245,1.21,1.09),grassMask);
 }else if(k==0){
  float age=noise2(wp.xz*.74+vec2(.07,.14)*wp.y);
  albedo*=.90+.116*age;
  occ*=.838+.162*smoothstep(0.,1.27,wp.y);
 }
 float visible=(k!=8 && dst<730.)?shadow(n):1.;
 if(showPeople==1 && dst<216. && night<.5){
  vec3 a=(actorPV*vec4(wp+n*.053,1.)).xyz*.5+.5;
  a.z-=.000057;
  float w=smoothstep(.001,.051,min(min(a.x,a.y),1.-max(a.x,a.y)));
  if(w>.0)visible=min(visible,mix(1.,pcf(actorMap,a,1./1536.),w));
 }
 float skyvis=mix(.42,1.,clamp(n.y*.49+.51,0.,1.));
 vec3 indirect=zenith*skyvis+vec3(.148,.117,.087)*max(.0,.76-n.y)*(1.-.96*night);
 float direct=max(ndl,0.);
 if(k==4 || k==6){
  direct=.22+.66*max(ndl,0.)+.29*max(-ndl,0.);
  indirect=zenith*(.694+.31*n.y);
 }
 vec3 radiance=albedo*(indirect*occ+beam*direct*visible);
 if(k==4){
  radiance+=albedo*beam*vec3(1.45,1.16,.72)*pow(max(0.,dot(sun,-V)),4.)*.457*(.28+.72*visible);
 }
 if(k==1){
  float f=.064+.435*pow(1.-ndv,3.);
  vec3 reflectSky=skyRadiance(r,2.9);
  reflectSky=mix(reflectSky,indirect*.089,smoothstep(-.039,.087,-r.y));
  float stripe=smoothstep(.44,.94,noise2(wp.xz*.067+wp.y*.028));
  radiance=mix(radiance,reflectSky*vec3(.75,.87,.965),f*(.75+.54*stripe));
  radiance+=beam*visible*pow(max(dot(sun,r),0.),526.)*.52;
  if(night>.0) {
   float ident=par.z/255.;
   vec3 glass=mix(vec3(1.,.61,.246),vec3(.74,.873,1.),.26*smoothstep(.71,.998,ident));
   radiance+=night*glass*smoothstep(.415,.44,ident)*(.391+ident*.892)*tex.r;
  }
 }
 if(k==5){
  radiance+=beam*visible*.52*pow(max(0.,dot(sun,r)),118.);
  radiance+=skyRadiance(r,5.)*(.048+.112*pow(1.-ndv,3.))*albedo;
 }
 if(k==19&&night>.5&&wp.y>3.45&&abs(wp.x)>30.&&abs(wp.x)<76.&&wp.z< -234.){
  radiance+=albedo*vec3(.671,.64,.82)*(.802+.271*n.y);
 }
 if(k==18){
  float micro=noise2(wp.xy*384.);
  float sheen=pow(1.-ndv,3.);
  vec3 highlight=vec3(1.08,.802,.457)*pow(max(0.,dot(r,normalize(vec3(.64,.32,.85)))),14.);
  float stripes=.82+.178*cos(wp.y*3.714+wp.x*1.765+r.x*2.33);
  radiance+=albedo*(vec3(.205,.156,.096)*stripes+(.066+night*.254)*vec3(1.,.722,.482));
  radiance+=albedo*skyRadiance(r,3.54)*(.328+.24*sheen);
  radiance+=highlight*albedo*(.213+.075*micro)*(1.+golden);
  radiance+=beam*visible*pow(max(0.,dot(sun,r)),63.)*1.4;
  float age=.38*noise2(wp.xy*vec2(34.,1.74))+.24*noise2(wp.xy*vec2(9.,12.44))+.38*micro;
  radiance*=(.811+.351*age)*(.881+.12*cos(2.43*wp.y-1.38*wp.x));
  radiance+=vec3(.082,.067,.062)*smoothstep(.23,.652,age)*(.619+.333*golden);
 }
 if(k==8){
  radiance*=.85;
  if(night>.0){
   vec2 cell=floor(vTex*vec2(8.,6.));
   float id=hash12(cell);
   float isWindow=1.-smoothstep(.533,.756,tex.r);
   float temperature=hash12(cell*2.89-vec2(0.,35.));
   float mask=1.-smoothstep(.739,1.517,max(length(dFdx(vTex*vec2(8.,6.))),length(dFdy(vTex*vec2(8.,6.)))));
   radiance+=mix(vec3(.394,.209,.101),vec3(.146,.179,.267),temperature)*
     smoothstep(.725,.779,id)*isWindow*night*(.72+.28*mask)*(.39+.58*temperature);
  }
 }
 if(night>.0 && k!=8){
  vec2 coord=(vec2(wp.x,-wp.z)+vec2(256.,72.))/512.;
  if(min(coord.x,coord.y)>0. && max(coord.x,coord.y)<1.){
   vec3 irradiance=texture(bakedLights,coord).rgb;
   float fade=1.-smoothstep(irradiance.b*8.+.8,irradiance.b*11.+7.,wp.y);
   vec3 warm=irradiance.r*vec3(2.89,1.531,.624)*fade;
   vec3 cool=irradiance.g*vec3(1.033,1.38,1.71);
   radiance+=albedo*(warm+cool)*(.64+.36*abs(n.y));
   if(k==10)radiance+=albedo*.36;
   if(abs(wp.x)<83.&&abs(wp.x)>26.&&wp.z< -314.&&wp.z> -359.&&wp.y<4.9){
    float l=abs(wp.z+336.25);
    float w=1.-smoothstep(0.,8.6,abs(l-8.481));
    radiance+=albedo*w*vec3(.161,.141,.148);
   }
  }
  if(wp.x< -115. && wp.x> -211. && wp.z< -230. && wp.z> -412. && wp.y<2.1){
   float flood=smoothstep(0.,17.,min(abs(wp.z+230.),abs(wp.z+412.)));
   radiance+=albedo*flood*vec3(.244,.278,.362);
  }
 }
 // Light behind the glass is drawn by the actual walls, ceilings and lamps.
 if(k==12)radiance+=albedo*(.116+golden*.18+night*.91);
 if(k==13)radiance+=vec3(.94,.992,1.)*(.181+golden*.93+night*3.674);
 if(k==14)radiance+=albedo*(.08+golden*.12+night*.716);
 if(k==15)radiance+=albedo*(.19+golden*.47+night*1.264);
 // Soft reflected light, including floor reflections of overhead lamps.
 if(k==16||k==17) {
  float yd=-wp.z-(-wp.z>296.?336.25:257.5);
  int fl=int(floor((wp.y-3.534)/4.104));
  float dep=abs(yd)-9.89;
  bool on=fl==0||fl==1||fl==3;
  if(yd>0. && wp.x>0.) on=(-wp.z<295.)?(fl==1||fl==2):(fl==0||fl==2);
  float light=on||abs(wp.x)>75.4||fl<0?.79:.046;
  float glassNear=smoothstep(7.,11.58,dep)+1.-smoothstep(.5,3.44,dep);
  vec3 ambient=vec3(.195,.187,.18)+vec3(.045,.083,.128)*glassNear;
  radiance+=albedo*mix(ambient,vec3(.972,1.,1.069)*light,night)*(.827+.169*n.y);
  if(k==17&&n.y>.45&&dst<25.){
   vec3 spot=wp+(3.299/max(.1,r.y))*r;
   vec2 c=vec2(mod(spot.x+4.62-52.38*sign(wp.x),9.24)-4.62,abs(-spot.z-(-wp.z>296.?336.25:257.5))-9.89);
   float pane=exp(-abs(c.y-11.41)*.98);
   vec2 delta=abs(mod(c-vec2(.0,7.253)+vec2(1.276,1.127),vec2(2.555,2.255))-vec2(1.276,1.127));
   delta.x=max(0.,delta.x-.521);
   float stripe=exp(-dot(delta,delta)*5.5)*smoothstep(4.,5.,c.y)*(1.-smoothstep(9.86,10.8,c.y));
   radiance+=vec3(1.,1.,1.04)*(.035+.16*pow(1.-ndv,2.))*(stripe*(.549+light*night)+pane*(1.-.84*night));
  }
 }
 if(night>.5 && abs(wp.x)>25.&&abs(wp.x)<90.&&wp.z< -231.&&wp.z> -361.){
   if((k==14||k==12||k==16)&&wp.y>3.6){
    float floorNo=floor((wp.y-3.56)/4.104);
    float isCourtyard=step(314.,-wp.z)*step(-wp.z,358.)*step(31.9,abs(wp.x))*step(abs(wp.x),75.6);
    float coolZone=step(314.,-wp.z)*step(-wp.z,327.)*isCourtyard*step(floorNo,1.);
    float viewWeight=1.-smoothstep(6.9,11.81,abs(cameraPosition.z+336.25));
    float dapple=.82+.312*noise2(vec2(wp.x*.227,floorNo*9.18));
    if(k==12||k==14||k==16)
     radiance*=vec3(.437,.656,.858)*coolZone*viewWeight*dapple+vec3(1.);
    if(k==16&&floorNo==2.&&isCourtyard>.5&&wp.z>-327.)radiance*=.418;
    if(floorNo==3.)radiance*=vec3(1.018,.847,.671);
    if(k==14||k==12)radiance+=albedo*vec3(.39,.458,.591)*isCourtyard;
   }
   if(k==16&&wp.y<6.&&wp.y>3.58&&abs(wp.x)<30.09)radiance*=.159;
  }
 #ifdef STUDY
 // The central projection is self-lit. Reflected light illuminates chalk.
 if(vTex.y<.4091) radiance=mix(radiance,albedo*vec3(.89,.94,1.04),.68);
 else radiance+=.107*albedo;
 #endif
 float alpha=1.;
 if(k==11){
   float glassAlpha=par.z/255.;
   float fresnel=.045+.788*pow(1.-ndv,3.41);
   vec3 skyR=skyRadiance(r,1.66)*(1.-.859*night);
   skyR=mix(skyR,indirect*.24,smoothstep(.001,.29,-r.y));
   radiance=mix(albedo*indirect,skyR*vec3(.68,.78,.857),.381+.511*fresnel);
   radiance+=beam*visible*pow(max(0.,dot(sun,r)),622.)*.626;
   alpha=min(.94,glassAlpha*(1.32-.421*night)+fresnel*.76);
   if(night>.5&&wp.z< -314.&&wp.z> -329.&&abs(wp.x)>31.&&abs(wp.x)<75.7){
    float fl=floor((wp.y-3.56)/4.104);
    float inside=1.-smoothstep(6.9,11.81,abs(cameraPosition.z+336.25));
    if(fl==0.||fl==1.){
     vec3 bounced=vec3(.215,.292,.401)*(.827+.31*noise2(wp.xy*.634));
     radiance+=bounced*inside;
     alpha*=1.-.227*inside;
    }
    if(fl==2.)radiance*=.496;
   }
 }
 if(night>.5&&wp.x>75.45&&wp.x<87.4&&wp.z< -325.&&wp.z> -347.&&cameraPosition.x<60.){
  float ambient=1.-smoothstep(1.,18.,abs(cameraPosition.z+336.25));
  float fl=floor((wp.y-3.57)/4.104);
  radiance*=1.-(fl==2.?.918:fl<0.&&k==1?.992:.762)*ambient;
 }
 if(k==10)radiance=mix(radiance,albedo*(.96-night*.64),.52);
 if(k==2)radiance+=vec3(1.,.78,.46)*(.115+3.*night);
 if(k==9)radiance+=albedo*.65;
 if(k==3){
  vec2 u=wp.xz;
  vec2 fine=vec2(noise2(u*vec2(3.56,8.41)+time*.47),noise2(u*vec2(6.3,13.)+vec2(0.,-.68*time)))-.5;
  vec2 mid=vec2(noise2(u*vec2(1.02,2.79)-.254*time),noise2(u*vec2(1.7,3.01)+vec2(.31*time,.0)))-.5;
  vec2 ripple=(fine*.47+mid)*(1.-smoothstep(9.,181.,dst));
  vec3 wn2=normalize(vec3(ripple.x*.125,1.,ripple.y*.138));
  vec3 ref=skyRadiance(reflect(-V,wn2),3.);
  if(reflectMode==2 && wp.x>75. && wp.z< -100.){
   vec4 rp=reflectionPV*vec4(wp,1.);
   vec2 coord=rp.xy/rp.w*.5+.5+ripple*vec2(.018,.041);
   vec3 col=textureLod(reflection,clamp(coord,vec2(.002),vec2(.998)),.33).rgb;
   vec3 lin=pow(col,vec3(2.2));
   ref=lin/(1.53-1.105*lin);
  }
  float fresnel=.165+.491*pow(1.-max(0.,dot(wn2,V)),3.2);
  vec3 bed=vec3(.023,.083,.061)*(.92+.68*noise2(u*.247))*(zenith*.831+vec3(.338,.412,.244)*visible*(1.-night));
  if(wp.x>104.&&wp.x<142.&&wp.z< -135.&&wp.z> -211.){
   bed=vec3(.117,.15,.046)*(.94+.47*noise2(u*.251))*(zenith*.73+vec3(.39,.39,.21)*visible*(1.-night));
   ref*=vec3(1.095,1.,.852);
  }
  radiance=mix(bed,ref*vec3(.741,.947,.861),fresnel)+pow(max(0.,dot(sun,reflect(-V,wn2))),1340.)*beam*visible*1.71;
 }
 float horiz=length(toEye.xz);
 float farHills=max(0.,length(wp.xz+vec2(0.,201.))-315.);
 float fog=1.-exp(-fogScale*(.000064*dst+.000138*horiz+.000000138*horiz*horiz+farHills*.00074+farHills*farHills*.00000076));
 vec3 air=haze+beam*pow(max(0.,dot(-V,sun)),8.)*.172;
 radiance=mix(radiance,air,min(1.,fog));
 outColor=vec4(film(radiance),alpha);
}`;
