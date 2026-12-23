/* Frame-accurate offline rendering of the same Three.js scene as the tour.
   node test/film.cjs --proof --width=1920 --samples=2 */
const core=require('./shots.cjs')
const fs=require('node:fs')
const {spawn}=require('node:child_process')
const {once}=require('node:events')
const args=process.argv.slice(2)
const flag=(s,fallback)=>args.find(a=>a.startsWith('--'+s+'='))?.split('=')[1]??fallback
const width=+flag('width',3840),height=Math.round(width*9/16),fps=+flag('fps',30)
const walk=args.includes('--walk'),proof=args.includes('--proof'),samples=+flag('samples',3)
const out=flag('out',proof?'build/preview.mp4':'build/xinhai.mp4')
const ffpath=flag('ffmpeg','ffmpeg')
const quality=+flag('quality',.963)
const begin=+flag('begin',0)
const count=+flag('count',0)
const detail=+flag('detail',16)
const snap=args.includes('--stills')
const escape=s=>s.replace(/[=;#\\]/g,v=>'\\'+v)
const pad=x=>('00'+x).slice(-2)
core(async p=>{
 const {walkMarks,walkParams,routeTime}=await import('../web/bell.mjs')
 const {chapters,params,duration}=walk?{chapters:walkMarks.map(m=>({...m,landmark:m.name})),params:walkParams,duration:routeTime}:await import('../web/timeline.mjs')
 const prefix=walk?'build/walk-':'build/'

 const proofTimes=chapters.flatMap((s,j)=>j===0?[.71,2.814,6.502]:j===chapters.length-1?[s.start+.134,duration-3.541,duration-1.456]:[s.start+.437*(s.end-s.start)])
 let total=proof?proofTimes.length:(count||Math.round((duration-begin)*fps))
 const seconds=total/fps
 console.log('Output',out,width,height,fps,samples,quality,total,'frames')
 let markers=';FFMETADATA1\ntitle=江苏省新海高级中学 · 苍梧路58号\ncomment=Three.js 校园漫游 · 参照公开影像与校园视频制作的艺术复原\n'
 const time=t=>pad(Math.floor(t/3600))+':'+pad(Math.floor(t/60)%60)+':'+pad(Math.floor(t)%60)+','+String(Math.round(t*1000)%1000).padStart(3,'0')
 let captions=''
 for(let s of chapters){
  markers+='[CHAPTER]\nTIMEBASE=1/1000\nSTART='+Math.round(1000*s.start)+'\nEND='+Math.round(1000*s.end)+'\ntitle='+escape(s.landmark)+'\n'
  captions+=s.index+1+'\n'+time(s.start+.21)+' --> '+time(s.end-.25)+'\n'+s.landmark+'\n\n'
 }
 const full=!proof&&!count&&begin===0
 if(walk)markers=markers.replace('苍梧路58号','教学楼 · 下课以后')
 if(full){
  fs.writeFileSync(prefix+'location.srt',captions)
  fs.writeFileSync(prefix+'chapter.txt',markers)
 }
 const cfg=['-y','-loglevel','error','-hide_banner','-f','image2pipe','-framerate',String(fps),'-vcodec','mjpeg','-i','pipe:0']
 if(!proof)cfg.push('-ss',String(begin),'-i',walk?'build/walk-score.wav':'build/score.wav')
 if(full)cfg.push('-f','ffmetadata','-i',prefix+'chapter.txt','-f','srt','-i',prefix+'location.srt')
 cfg.push('-map','0:v:0')
 if(!proof)cfg.push('-map','1:a:0')
 if(full)cfg.push('-map','3:s:0','-map_metadata','2','-map_chapters','2','-c:s','mov_text','-metadata:s:s:0','language=zho','-metadata:s:s:0','title=地点','-disposition:s:0','0')
 cfg.push('-c:v','libx264','-threads','6','-pix_fmt','yuv420p','-profile:v','high','-preset',flag('preset','fast'),'-crf',flag('crf','16.7'),'-vf','scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,setsar=1','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g',String(2*fps),'-keyint_min',String(fps/2))
 if(!proof)cfg.push('-af','volume=-0.8dB','-c:a','aac','-b:a','224k','-ar','48000','-metadata:s:a:0','title=放学以后')
 cfg.push('-t',String(seconds),'-movflags','+faststart',out)
 const ff=spawn(ffpath,cfg,{stdio:['pipe','ignore','inherit']})
 let pipeError
 ff.stdin.on('error',e=>pipeError=e)
 const closing=once(ff,'close')
 try{
 await p.evaluate(({width,height,walk})=>{
  const input=document.querySelector('canvas')
  const c=document.createElement('canvas');c.width=width;c.height=height
  const ctx=c.getContext('2d',{alpha:false})
  function smooth(x){
   x=Math.min(1,Math.max(0,x));return x*x*(3-2*x)
  }
  function title(t){
   const a=smooth((t-.54)/.96)*smooth((6.93-t)/1.18)
   if(a<.001)return
   ctx.save()
   ctx.scale(width/1920,width/1920)
   ctx.globalAlpha=a
   let gradient=ctx.createRadialGradient(287,950,18,271,978,1024)
   gradient.addColorStop(0,'rgba(8,16,28,.63)')
   gradient.addColorStop(.48,'rgba(8,16,28,.29)')
   gradient.addColorStop(1,'rgba(8,16,28,0)')
   ctx.fillStyle=gradient;ctx.fillRect(0,0,1920,1080)
   ctx.translate(119,962+(1-a)*15)
   ctx.fillStyle='#fffef9'
   ctx.shadowColor='rgba(0,0,0,.26)';ctx.shadowBlur=8
   ctx.font='bold 74px "Xingkai SC","STKaiti","Kaiti SC",serif';ctx.letterSpacing='3.6px'
   ctx.fillText(walk?'下课以后':'江苏省新海高级中学',-5,-56)
   ctx.font='400 23px "PingFang SC","Noto Sans CJK SC",sans-serif';ctx.letterSpacing='5.4px'
   ctx.fillStyle='#faf1df';ctx.fillText(walk?'江苏省新海高级中学   ·   教学楼':'连云港   ·   苍梧路 58 号',1,0)
   ctx.restore()
  }
  window.capture=({frames,time,dur,quality,proof})=>{
   for(let j=0;j<frames.length;j++){
    window.render(...frames[j])
    ctx.globalAlpha=1/(j+1);ctx.drawImage(input,0,0)
   }
   ctx.globalAlpha=1;title(time)
   const a=1-smooth(time/.92)*smooth((dur-time)/1.84)
   if(a>.0001){
    ctx.globalAlpha=a;ctx.fillStyle='#04060a';ctx.fillRect(0,0,width,height);ctx.globalAlpha=1
   }
   return c.toDataURL('image/jpeg',quality).slice(23)
  }
 },{width,height,walk})
 const t0=Date.now()
 for(let i=0;i<total;i++){
  if(pipeError||ff.exitCode!=null)throw pipeError||new Error('ffmpeg exited early')
  const t=proof?proofTimes[i]:begin+i/fps
  const seg=chapters.find(c=>c.end>t)||chapters.at(-1)
  const frames=[]
  for(let m=0;m<samples;m++){
   const tt=t+((m+.5)/samples-.5)*.567/fps
   frames.push(params(Math.min(seg.end-.00001,Math.max(seg.start,tt))))
  }
  const data=Buffer.from(await p.evaluate(o=>window.capture(o),{frames,time:t,dur:duration,quality,proof}),'base64')
  if(data.length<1800||data[0]!==255||data[1]!==216)throw Error('Empty frame '+i)
  if(snap||proof)fs.writeFileSync('test/'+(proof?'proof':'film')+i+'.jpg',data)
  if(!ff.stdin.write(data))await once(ff.stdin,'drain')
  if(i%60===0||i===total-1||proof){
   const elapsed=(Date.now()-t0)/1e3
   if(full)fs.writeFileSync(prefix+'render-status.json',JSON.stringify({frame:i+1,total,seconds:t,shot:seg.landmark,elapsed:Math.round(elapsed),average:(i+1)/elapsed}))
   console.log(i+1,'/',total,'t',t.toFixed(2),seg.landmark,'wall',Math.round(elapsed),'s',((i+1)/elapsed).toFixed(2),'fps')
  }
 }
 ff.stdin.end()
 const [status]=await closing
 if(status)throw Error('encoder status '+status)
 console.log('Saved',out,fs.statSync(out).size)
 }finally{if(ff.exitCode==null)ff.kill('SIGTERM')}
},{width,height,far:+flag('far',4096),near:+flag('near',3072),taps:detail,samples:4}).catch(e=>{console.error(e);process.exitCode=1})
