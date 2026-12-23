import * as T from 'three'
// Linearise perspective depth at each tap. Use the closer depth difference to
// reconstruct the two tangents either side of a discontinuity.
const frag=`
precision highp float;
uniform sampler2D image;
uniform highp sampler2D zbuffer;
uniform vec4 lens;
uniform vec2 pixel;
uniform float night, gold;
uniform float transition;
in vec2 tex;
out vec4 colour;
float depthAt(vec2 uv) {
 float d=textureLod(zbuffer,uv,0.).x;
 return (lens.z*lens.w)/(lens.w-d*(lens.w-lens.z));
}
vec3 viewAt(vec2 uv) {
 return vec3((2.*uv-1.)*lens.xy,-1.)*depthAt(uv);
}
float random(vec2 p){return fract(52.982*fract(dot(p,vec2(.06711056,.00583715))));}
float contact(vec3 p) {
 if(-p.z>475.)return 0.;
 vec3 a=p-viewAt(tex-vec2(pixel.x,0.)),b=viewAt(tex+vec2(pixel.x,0.))-p;
 vec3 c=p-viewAt(tex-vec2(0.,pixel.y)),d=viewAt(tex+vec2(0.,pixel.y))-p;
 vec3 normal=cross(abs(a.z)<abs(b.z)?a:b,abs(c.z)<abs(d.z)?c:d);
 normal/=max(1e-9,length(normal));
 float unit=-2.*lens.y*p.z*pixel.y;
 float range=clamp(.55-.009*p.z,.55,2.55);
 float width=clamp(range/unit,3.5,50.);
 float kernel=max(3.*unit,min(range,width*unit*1.7));
 float sum=0.;
 float spin=random(gl_FragCoord.xy);
 vec2 dir=vec2(cos(6.28318*spin),sin(6.28318*spin));
 mat2 golden=mat2(-.737369,.67549,-.67549,-.737369);
 for(int i=0;i<AO_TAPS;++i){
  float f=(float(i)+.66)/float(AO_TAPS);
  vec2 offset=round(dir*(1.+(width-1.)*f*f));
  vec3 v=viewAt(tex+pixel*offset)-p;
  float dist=length(v);
  float cosA=dot(v,normal)/max(.0002,dist);
  float falloff=1.-smoothstep(.15*kernel,1.41*kernel,dist);
  sum+=max(cosA-.085,0.)*falloff;
  dir=golden*dir;
 }
 float shadow=min(.33,sum*(1.97/float(AO_TAPS)));
 return shadow*(1.-smoothstep(169.,445.,-p.z));
}
float intensity(vec3 c){return dot(c,vec3(.221,.703,.076));}
void main(){
 vec3 c=textureLod(image,tex,0.).rgb;
 vec3 p=viewAt(tex);
 float shadow=contact(p);
 vec3 fine=textureLod(image,tex,1.11).rgb;
 vec3 soft=textureLod(image,tex,3.28).rgb;
 vec3 wide=textureLod(image,tex,5.24).rgb;
 float sunlit=smoothstep(.54,.94,intensity(soft));
 c+=clamp((c-fine)*.135,-.021,.021);
 c*=1.-shadow*(.94-.30*intensity(c));
 // Diffusion is intentionally restrained; retain whites on the track and signs.
 c=mix(c,soft,.021+sunlit*.041+gold*.024);
 c+=min(vec3(.033),max(vec3(0.),.51*soft+.49*wide-.663)*(.071+.061*gold));
 c+=night*max(vec3(0.),.73*soft+.27*wide-vec3(.266,.343,.42))*vec3(.23,.143,.095);
 float l=intensity(c);
 c=mix(vec3(l),c,1.016-.019*gold+.011*night);
 c=mix(c,c*c*(3.-2.*c),.068);
 c+=vec3(-.003,.003,.012)*(1.-l)*(1.-night);
 vec2 r=tex*2.-1.;float vignette=dot(r,r);
 c*=1.-.043*vignette*vignette/(1.+.523*vignette);
 c+=(random(gl_FragCoord.yx)-.5)*.0029;
 colour=vec4(clamp(c,0.,1.)*transition,1.);
}`
const vert=`
out vec2 tex;
void main(){tex=position.xy*.5+.5;gl_Position=vec4(position.xy,0.,1.);}`
export class Finish{
 constructor(w,h,opts){
  const depthTexture=new T.DepthTexture(w,h,T.UnsignedIntType)
  this.frame=new T.WebGLRenderTarget(w,h,{samples:opts.samples??4,generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter,depthBuffer:true,depthTexture,resolveDepthBuffer:true})
  const u=this.u={image:{value:this.frame.texture},zbuffer:{value:depthTexture},lens:{value:new T.Vector4()},pixel:{value:new T.Vector2(1/w,1/h)},night:{value:0},gold:{value:0},transition:{value:1}}
  const m=new T.ShaderMaterial({uniforms:u,defines:{AO_TAPS:opts.taps||12},vertexShader:vert,fragmentShader:frag,glslVersion:T.GLSL3,depthTest:false,depthWrite:false})
  const geo=new T.BufferGeometry();geo.setAttribute('position',new T.Float32BufferAttribute([-1,-1,0,3,-1,0,-1,3,0],3))
  this.triangle=new T.Mesh(geo,m);this.triangle.frustumCulled=false
  this.camera=new T.OrthographicCamera(-1,1,1,-1,0,1)
 }
 resize(w,h){this.frame.setSize(w,h);this.u.pixel.value.set(1/w,1/h)}
 draw(r,camera,theme,mix){
  const u=this.u,p=camera.projectionMatrix.elements
  u.lens.value.set(1/p[0],1/p[5],camera.near,camera.far)
  u.night.value=theme===2?1:0;u.gold.value=theme===1?1:0;u.transition.value=mix
  r.setRenderTarget(null);r.render(this.triangle,this.camera)
 }
}
