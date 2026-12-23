import {showUniforms} from './showcase.mjs'
window.presentKit=showUniforms
import {anchor} from './timeline.mjs'
import {vector} from './engine.js'
import {Viewer} from './engine.js';
const o=new URLSearchParams(location.search),a=window.app=new Viewer(document.getElementById('view'),{test:true,post:o.get("post")!=="0",samples:Number(o.get("samples")??4),taps:parseInt(o.get("taps")),width:parseInt(o.get('w')),height:parseInt(o.get('h')),farSize:parseInt(o.get('far')),nearSize:parseInt(o.get('near'))});
window.ready=a.start(p=>console.log('init',p)).then(()=>{
 window.render=(p,t,f,i=0,time=2.1,roll=0,shot=-1,fade=1)=>{a.anchor=shot>=0?vector(anchor(shot)):null;a.fade=fade;a.view(p,t,f,roll);a.light(i);a.draw(time);return a.count};
 return render([0,61,6.86],[0,161,11.51],37)
});
