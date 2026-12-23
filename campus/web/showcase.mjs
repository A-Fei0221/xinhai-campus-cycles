// Inspect the existing uniforms on the plaza. Save references instead of
// modifying production actors so their motion and clothing survive the visit.
export function showUniforms(groups, yaw, reverse) {
 const order=['紫色翻领短袖','紫身灰袖 · 短发','浅灰肩风衣','紫身灰袖 · 马尾']
 const saved=groups.map(group=>[group,group.visible,group.count,group.userData.actors])
 for(const [mesh,,,actors] of saved){
  const j=order.indexOf(mesh.name)
  mesh.visible=j!==-1
  if(j===-1)continue
  const motion=[2,(reverse?1:-1)*(j-1.5)*.809+7.48,88.61,yaw+(j-1.5)*.091,0,0,.175,j*.65]
  mesh.count=1
  mesh.userData.actors=[{...actors[0],extras:{...actors[0].extras,motion},
   translation:[0,.084,0],scale:j===3?[.954,.954,.954]:[1,1,1]}]
 }
 return ()=>{
  for(const [mesh,wasVisible,count,actors] of saved){
   mesh.visible=wasVisible;mesh.count=count;mesh.userData.actors=actors
  }
 }
}
