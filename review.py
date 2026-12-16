import json
from pathlib import Path
from battle import scenes

html="""<!doctype html><html lang="en"><meta charset="utf-8"><title>The Empty Corner | Review</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
*{box-sizing:border-box}body{margin:0;background:#101214;color:#ede3ce;font:16px system-ui}
header{border-bottom:1px solid #735e45;padding:14px 3vw;display:flex;align-items:center;gap:24px}
h1{font:26px Georgia;margin:0}small,time,a{color:#ebc081}main{padding:2vw 3vw;display:grid;grid-template-columns:minmax(0,1fr) 330px;gap:2vw}
video{width:100%;background:#000}aside{height:82vh;overflow:auto}button,textarea{background:#1b1c1f;color:inherit;font:inherit;cursor:pointer;border:1px solid #4b4338;padding:9px 14px}
aside button{width:100%;display:flex;gap:12px;text-align:left;border-width:0 0 1px}button:hover,.active{background:#483128}
textarea{width:100%;height:125px;margin:14px 0;cursor:text}nav{display:flex;flex-wrap:wrap;gap:14px;align-items:center}p{color:#c1bbb2}time{font-family:monospace}section{min-width:0}
@media(max-width:850px){main{display:block}aside{height:40vh;margin-top:15px}header{flex-wrap:wrap}}
</style>
<header><h1>The Empty Corner</h1><small>BA COMMANDER &nbsp; / &nbsp; REVIEW CUT 01</small></header>
<main><section><video controls playsinline src="Replay.mp4"></video>
<nav><button id="note">Add time to notes</button><button id="save">Download notes</button><a id="src" target="_blank" rel="noreferrer">Watch source</a></nav>
<textarea placeholder="Pause at a change, click Add time to notes and type your feedback. Download notes before closing." aria-label="Review notes"></textarea>
<p>Routes are estimated from overhead shots. The closing moves from 04:32 were discussed at the table. Score totals include 10 starting points each. The red portrait cards are illustrative crops from the supplied Blood Ravens screenshot.</p>
</section><aside></aside></main>
<script>
const rows=SCENES,video=document.querySelector('video'),notes=document.querySelector('textarea'),list=document.querySelector('aside');
const fmt=t=>[Math.floor(t/60),Math.floor(t%60)].map(n=>String(n).padStart(2,"0")).join(":");
rows.forEach(r=>{const b=document.createElement("button");b.innerHTML="<time>"+fmt(r.sec)+"</time>"+r.heading;b.onclick=()=>{video.currentTime=r.sec;video.play()};list.append(b)});
let last=-1;
function sync(){const i=rows.findLastIndex(r=>r.sec<=video.currentTime);if(i===last)return;
last=i;[...list.children].forEach((b,j)=>b.classList.toggle("active",i===j));const b=list.children[i];if(b.offsetTop-list.offsetTop-list.scrollTop>list.clientHeight-44||b.offsetTop-list.offsetTop<list.scrollTop)list.scrollTop=b.offsetTop-list.offsetTop-70;
const link=document.querySelector("#src");link.href="https://www.youtube.com/watch?v=OsyarzuMzEA&t="+rows[i].stream+"s";link.textContent="Watch source at "+new Date(rows[i].stream*1000).toISOString().slice(11,19)}
video.ontimeupdate=sync;sync();
document.querySelector("#note").onclick=()=>{video.pause();notes.value+=(notes.value?"\\n":"")+fmt(video.currentTime)+"  "+rows[last].heading+" — ";notes.focus();notes.setSelectionRange(notes.value.length,notes.value.length)};
document.querySelector("#save").onclick=()=>{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([notes.value],{type:"text/plain"}));a.download="Replay notes.txt";a.click()};
</script></html>"""
Path("review/Review.html").write_text(html.replace("SCENES",json.dumps(scenes)),encoding="utf8")
