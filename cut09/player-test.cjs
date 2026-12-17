// Test the offline player controller with a small DOM stand-in, without personal notes.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict')
const base=process.argv[2]
const html=fs.readFileSync(base+'/Review.html','utf8')
const data=fs.readFileSync(base+'/review-data.js','utf8')
const controller=html.split('<script>')[1].split('</script>')[0]
const state={},store={}
function element(){
 return {
   paused:true,currentTime:0,style:{},children:[],volume:1,playbackRate:1,muted:false,
   addEventListener(){}, add(o){this.children.push(o)},append(...v){this.children.push(...v)},
   replaceChildren(){this.children=[]}, querySelectorAll(){return [{},{}]},classList:{toggle(){}},
   setAttribute(a,b){this[a]=b},focus(){},setSelectionRange(){},click(){state.download=this.download},
   play(){this.paused=false;return Promise.resolve()}, pause(){this.paused=true}
 }
}
for(const m of html.matchAll(/id="([a-z]+)"/gi))state[m[1]]=element()
const document={getElementById:k=>state[k],createElement:element}
const context={document,Option:function(){},localStorage:{getItem:k=>store[k],setItem:(k,v)=>store[k]=v},
  URL:{createObjectURL:()=>'test',revokeObjectURL(){}},Blob,setTimeout:f=>f()}
vm.runInNewContext(data+'\n'+controller,context)
const c=state
for(const [id,n] of [['scenes',42],['roster',23],['stages',13],['rolls',4],['cues',34]]){
 c[id].onclick();assert.equal(c.list.children.length,n)
 for(const b of c.list.children)b.onclick()
}
for(const [t,src] of [[191,5789],[386,10520],[459,12760],[464,12800],[530,385]]){
 c.player.currentTime=t;c.player.onseeked()
 assert.ok(c.source.href.endsWith('t='+src+'s'))
}
c.player.currentTime=455;c.next.onclick();assert.equal(c.clock.textContent,'07:35:01')
c.prev.onclick();assert.equal(c.clock.textContent,'07:35:00')
c.male.onclick();assert.equal(c.player.muted,true);assert.equal(c.alternate.currentTime,c.player.currentTime)
c.female.onclick();assert.equal(c.player.muted,false)
c.note.onclick();assert.match(c.notes.value,/07:35:00.*03:32:40/)
c.save.onclick();assert.equal(c.download,'Blood-Angels-Necrons-Cut-11-notes.txt')
console.log('Player controller passed simulated navigation, switching, stepping, sources and note export.')
