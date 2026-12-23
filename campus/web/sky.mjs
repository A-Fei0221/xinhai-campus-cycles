import {RGBELoader} from 'three/addons/loaders/RGBELoader.js';
import {FloatType} from 'three'
import {readFileSync,writeFileSync} from 'node:fs'
import {execFileSync} from 'node:child_process'
const data=[]
for(const [i,sky] of ['kloofendal_48d_partly_cloudy_puresky','kloppenheim_06_puresky','qwantani_dusk_1_puresky'].entries()){
 const ab=readFileSync('refs/'+sky+'.hdr')
 const {data:d,width:w,height:h}=new RGBELoader().setDataType(FloatType).parse(ab.buffer.slice(ab.byteOffset,ab.byteOffset+ab.byteLength));
 let stats=[],k=0,pk=0; const H=h/2
 for(let j=0;j<w*H;j++){let lum=(d[j*4]*.23+d[j*4+1]*.7+d[j*4+2]*.07)
 if(lum>pk){pk=lum;k=j}
 if(j%127==0)stats.push(lum)}
 stats.sort((a,b)=>a-b); const percentile=(q)=>stats[Math.round((stats.length-1)*q)]
 console.log(sky,w,h,'max',pk,'u',k%w/w,'sun',90*(1-Math.floor(k/w)/H),'stats',[0,.1,.5,.9,.95,.99,1].map(percentile))
 let scale=percentile(.5);let raw=Buffer.alloc(w*H*3)
 for(let j=0;j<w*H;j++)for(let c=0;c<3;c++){
   let v=Math.max(d[j*4+c]/scale,.00001)
   raw[j*3+c]=Math.min(255,Math.round(255*Math.log2(1+v*6)/7.0))
 }
 execFileSync('ffmpeg',['-loglevel','error','-f','rawvideo','-pixel_format','rgb24','-video_size',w+'x'+H,'-i','pipe:0','-frames:v','1','-q:v','1','-pix_fmt','yuvj444p','-y','assets/sky'+i+'.jpg'],{input:raw})
 data.push({key:sky,scale,u:k%w/w,height:90*(1-Math.floor(k/w)/H)})
}
writeFileSync('assets/skies.json',JSON.stringify(data));
