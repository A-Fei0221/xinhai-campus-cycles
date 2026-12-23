// Build an original printed school album from our own animated WebGL scene.
// No external footage, student portraits or screenshots are packaged.
const core=require('./shots.cjs'),fs=require('fs')
core(async p=>{
 const {chapters,params}=await import('../web/timeline.mjs')
 const themes=[[18,.89],[19,.48],[18,.07],[17,.19],[7,.99],[8,.83],[9,.66],[13,.22],[16,.13],[11,.92],[2,.55],[3,.4],[14,.52],[20,.66],[5,.37],[4,.37],[6,.4],[17,.9],[1,.27],[22,.83]]
 const frames=themes.map(([i,t])=>{let j=chapters.filter(c=>!['南门外','普爱','题名','课桌之间','解题','门厅前','球场一角','书声','车道旁'].includes(c.name))[i-1];return params(j.start+j.duration*t)})
 const files=await p.evaluate(shots=>{
  const canvas=(w,h)=>{const e=document.createElement('canvas');e.width=w;e.height=h;return e.getContext('2d')}
  const imgs=[]
  for(const a of shots){
   render(...a)
   let thumb=canvas(480,270)
   thumb.drawImage(app.r.domElement,0,0,480,270)
   imgs.push(thumb.canvas)
  }
  function print(wide){
   let w=wide?1620:1194,h=782
   let c=canvas(w,h)
   c.fillStyle='#f7f7f9';c.fillRect(0,0,w,h)
   c.fillStyle='#542071';c.fillRect(0,0,w*.36,58);c.fillRect(0,71,w,2)
   c.fillRect(0,h-26,w,26);c.fillRect(0,h-41,w,4)
   c.fillStyle='#f9f2ff';c.font=(wide?25:20)+'px "STSong",serif';c.textAlign='center'
   c.fillText('实现高质量发展    办好品质新海',w*.182,40)
   c.textAlign='left';c.fillStyle='#271d48';c.font='bold 31px "PingFang SC",sans-serif';c.fillText('不畏艰辛    担当在行',76,132)
   c.fillStyle='#62327f';c.fillRect(47,111,16,16)
   c.textAlign='right';c.font='bold 25px "STKaiti",serif';c.fillText('江苏省新海高级中学    ·    新海园',w-42,45)
   const photo=(n,x,y,a,b,t=0,r=14)=>{
    c.save();c.translate(x+a/2,y+b/2);c.rotate(t);c.beginPath()
    if(r<0)c.ellipse(0,0,a/2,b/2,0,0,Math.PI*2)
    else c.roundRect(-a/2,-b/2,a,b,r)
    c.closePath();c.fillStyle='white';c.shadowColor='#23244966';c.shadowBlur=10;c.shadowOffsetY=6;c.fill()
    c.shadowColor='transparent';c.clip()
    const scale=Math.max(a/480,b/270)
    c.drawImage(imgs[n],-240*scale,-135*scale,480*scale,270*scale)
    c.strokeStyle='#fffeff';c.lineWidth=6;c.stroke()
    c.restore()
   }
   let L=(w-88)/5
   for(let j=0;j<2;j++)for(let k=0;k<4;k++){
    let a=k>1?k+1:k
    photo(4*j+k,53+L*a,171+139*j,L-16,125,Math.sin(k*1.5+j*.77)*.039,18)
   }
   for(let j=0;j<2;j++)for(let k=0;k<6;k++)
    photo(8+6*j+k,52+(w-88)/6*k,461+130*j,(w-88)/6-15,121,.018*Math.cos(k*3.6+j*.8),14)
   photo(17,w/2-133,161,171,171,0,-1);photo(10,w/2-46,264,179,179,0,-1)
   return c.canvas.toDataURL('image/jpeg',.962).slice(23)
  }
  return [print(true),print(false)]
 },frames)
 for(const [i,name]of ['yard-album','notice'].entries())fs.writeFileSync('assets/'+name+'.jpg',Buffer.from(files[i],'base64'))
 console.log('Designed two campus activity displays from 20 original views.')
},{width:800,height:450}).catch(e=>{console.error(e);process.exitCode=1})
