const fs=require('node:fs')
const validator=require('gltf-validator')
const path=process.argv[2]||'build/xinhai.glb'
validator.validateBytes(new Uint8Array(fs.readFileSync(path)),{maxIssues:35000}).then(report=>{
 fs.writeFileSync('build/validation.json', JSON.stringify(report))
 const {numErrors,numWarnings,numInfos,numHints,messages}=report.issues
 console.log({numErrors,numWarnings,numInfos,numHints})
 const types={}
 for(const m of messages)types[m.code]=(types[m.code]||0)+1
 for(const [code,n]of Object.entries(types))console.log(code,n,messages.find(m=>m.code==code).message.slice(0,154))
 if (numErrors>0)process.exitCode=1
})
