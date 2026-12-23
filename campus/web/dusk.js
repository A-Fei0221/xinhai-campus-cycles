import * as T from 'three'
// Bake a horizontal irradiance field from the actual light fixture coordinates.
// The two channels separate warm pathway lights from cool stadium floodlights.
export function dusk(scene,lights,uniforms){
 const N=1536,mask=new Uint8Array(N*N*4)
 const centers=[],levels=[]
 for(const [x,y,z,r,p,g,t]of lights){
  const u=(x+256)*N/512,v=(y+72)*N/512,px=N*r/512
  for(let j=Math.max(0,Math.floor(v-px));j<=Math.min(N-1,v+px);j++){
   for(let i=Math.max(0,Math.floor(u-px));i<=Math.min(N-1,u+px);i++){
    const dist=((u-i-.5)**2+(v-j-.5)**2)/(px*px)
    if(dist>=1.)continue
    const amount=(1-dist)**2/(1.+dist*2.37)
    const k=(j*N+i)*4+t
    mask[k]=Math.min(255,mask[k]+Math.round(amount*129*p))
    mask[(j*N+i)*4+2]=Math.max(mask[(j*N+i)*4+2],Math.floor(255*Math.min(z/11,1)))
   }
  }
  if(g>0){centers.push(x,z,-y);levels.push(g,t)}
 }
 let tex=new T.DataTexture(mask,N,N,T.RGBAFormat)
 tex.magFilter=T.LinearFilter;tex.minFilter=T.LinearMipmapLinearFilter;tex.generateMipmaps=true;tex.needsUpdate=true
 uniforms.bakedLights.value=tex
 const geo=new T.BufferGeometry()
 geo.setAttribute('position',new T.Float32BufferAttribute(centers,3))
 geo.setAttribute('level',new T.Float32BufferAttribute(levels,2))
 const material=new T.ShaderMaterial({
  transparent:true,depthTest:true,depthWrite:false,blending:T.AdditiveBlending,
  vertexShader:`attribute vec2 level;
uniform float height;
varying vec3 hue;
void main(){
 vec4 p=modelViewMatrix*vec4(position,1.);
 p.xyz-=normalize(p.xyz)*.68;
 gl_Position=projectionMatrix*p;
 float w=2.18*height*projectionMatrix[1][1]*level.x/max(1.,-p.z);
 gl_PointSize=clamp(w,7.,223.);
 hue=mix(vec3(1.,.642,.324),vec3(.63,.79,1.),level.y)*min(1.,w/9.)*.71;
}`,
  fragmentShader:`varying vec3 hue;
void main(){
 float r=length(gl_PointCoord-.5)*2.;
 float k=max(0.,1.-r);
 gl_FragColor=vec4(hue,k*k/(1.+50.*r*r)+.121*k*k);
}`,
  uniforms:{height:{value:1080}}
 })
 const lamps=new T.Points(geo,material)
 lamps.name='暮色 · 灯晕';lamps.layers.set(2);lamps.frustumCulled=false;lamps.renderOrder=100
 scene.add(lamps)
 return lamps
}
