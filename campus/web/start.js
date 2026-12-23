// Runs in the Pages version only. Embed the manifest in the HTML so a stale
// HTML response can never combine a new script with an old scene by accident.
window.ready=(async function(){
 const {files,app}=/*manifest*/
 const status=document.getElementById('loading'), progress=document.getElementById('progress')
 const parts=window.xhParts=[]
 let n=0,done=0
 const load=(url,attempt=0)=>new Promise((yes,no)=>{
  const script=document.createElement('script')
  script.src=url+(attempt?'&retry='+attempt:'')
  script.onload=()=>{script.remove();yes()}
  script.onerror=()=>{script.remove();if(attempt<2)setTimeout(()=>load(url,attempt+1).then(yes,no),500*(attempt+1));else no(Error('校园资源暂时未加载完成，请重试。'))}
  document.head.append(script)
 })
 const work=async()=>{
  while(n<files.length){
   const i=n++
   await load(files[i][0])
   if(!parts[i])throw Error('校园资源缺少数据，请刷新页面。')
   progress.style.width=(++done/files.length*68)+'%'
   status.textContent='正在载入校园　'+done+' / '+files.length
  }
 }
 try{
  await Promise.all(Array.from({length:4},work))
  const join=name=>parts.filter((_,i)=>files[i][1]===name).join('')
  const data=window.CAMPUS_DATA=JSON.parse(join('tour'))
  data['xinhai.glb']=join('scene')
  parts.length=0
  await load(app)
  return await window.xhMain
 }catch(e){
  status.textContent=e.message
  const b=document.getElementById('retry')
  b.hidden=false;b.onclick=()=>location.reload()
  return false
 }
})()
