# Gamification features: mystery picture, movement breaks, strengths certificate.
# Loaded by apply.py (exec) just before patched.html is written.

CSS = r'''
.mys{margin-top:12px;text-align:center}.mys h4{margin:0 0 6px;font-size:15px}
.mys-box{position:relative;width:200px;height:200px;margin:0 auto;border-radius:14px;overflow:hidden;background:#fff;border:3px solid var(--line,#c9b79c)}
.mys-art{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}
.mys-art svg,.mys-art img{width:190px;height:190px}
.mys-grid{position:absolute;inset:0;display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(3,1fr)}
.mys-grid i{background:#e8dcc4;border:1px solid #fff;display:flex;align-items:center;justify-content:center;font:700 18px sans-serif;color:#b59d72;font-style:normal;opacity:1;transition:opacity .9s}
.mys-grid i.off{opacity:0}
.mys-cap{margin:6px 0 0;font-size:13px}
@media (prefers-reduced-motion:reduce){.mys-grid i{transition:none}}
.mv-card{text-align:center}.mv-card .mv-move{font-size:26px;font-weight:800;margin:10px 0}
.mv-card .mv-time{font-size:56px;font-weight:800;margin:6px 0;min-height:68px}
'''

JS = r'''
const MYS_ORD=[5,2,9,0,7,11,3,6,1,10,4,8];
function mysteryOn(){return !older()&&!S.extrasOff&&MAIN.length>0}
function mysP(k){const n=MAIN.length;return n?Math.min(12,Math.floor(12*k/n)):0}
const MYS_FRIENDS={treasure:["crab","turtle","parrot","seahorse","fish","starfish"],polar:["penguin","narwhal","polarBear","seal","whale"],snowy:["ws_penguin","ws_fox","ws_owl","ws_rabbit","ws_deer","ws_polarBear","ws_raccoon","ws_hedgehog"],orchard:["bee","butterfly","squirrel","hedgehog","sheep","raccoon","chick","ladybug","bluebird"],pumpkin:["owl","squirrel","raccoon","rooster","cardinal","hedgehog"],newyear:["fwCat","fwDolphin","fwDino","fwOwl","fwDog","fwWhale","fwPanda","fwTurtle","fwUnicorn"],hearts:["butterflyPink","bee","ladybug","bluebird","rabbit","bear","fox","turtle","snail","sheep"],spring:["butterfly","bee","ladybug","frog","chick","rabbit","bluebird","caterpillar"],summer:["fox","deer","squirrel","raccoon","frog","turtle","lakefish"],celebrate:["p_cupcake","p_pinata","p_gift","p_balloons","p_hat","p_cake"]};
function mysFriend(){const l=MYS_FRIENDS[T.key]||T.stickers||[];if(!l.length)return"star";let h=7;const t=(S.student||"")+"|"+S.lp;for(let i=0;i<t.length;i++)h=(h*31+t.charCodeAt(i))>>>0;return l[h%l.length]}
function mysBox(p,newFrom){let g="";for(let i=0;i<12;i++){const r=MYS_ORD.indexOf(i),on=r<(newFrom==null?p:newFrom);g+=`<i class="${on?"off":""}" data-t="${i}" aria-hidden="true">?</i>`}return `<div class="mys-box" role="img" aria-label="Mystery picture, ${p} of 12 pieces uncovered"><div class="mys-art">${stickerFace(mysFriend(),190)}</div><div class="mys-grid">${g}</div></div>`}
function paintMystery(){let el=$("mystery");const card=$("sceneCard");if(!card)return;if(!el){el=document.createElement("div");el.id="mystery";el.className="mys";card.appendChild(el)}if(!S.started||!mysteryOn()){el.hidden=true;el.innerHTML="";return}el.hidden=false;const p=mysP(doneCount());el.innerHTML=`<h4>Mystery picture</h4>${mysBox(p)}<p class="mys-cap">${p>=12?"You uncovered the whole picture!":p+" of 12 pieces uncovered. Finish stops to see more."}</p>`}
function mysteryStep(c,next){return mysteryOn()&&next&&mysP(c)>mysP(c-1)}
function stepMystery(o,st,next){const c=doneCount(),p=mysP(c),before=mysP(c-1);o.innerHTML=`<div class="card mys" style="text-align:center"><h2>Mystery picture</h2>${mysBox(p,before)}<p class="mys-cap">${p-before===1?"1 new piece uncovered!":(p-before)+" new pieces uncovered!"} ${p} of 12.</p><div class="row center" style="margin-top:12px"><button class="btn primary" id="mysGo">Keep going</button></div></div>`;const go=o.querySelector("#mysGo");setTimeout(()=>{o.querySelectorAll(".mys-grid i").forEach(t=>{const r=MYS_ORD.indexOf(+t.dataset.t);if(r<p)t.classList.add("off")})},60);go.onclick=next;go.focus()}
const MV_POOL={young:["Stretch up tall like a giraffe, then bend down like a turtle.","March in place like a drummer, 10 steps.","Flap your arms like a bird, then glide slowly.","Wiggle like a worm from your head to your toes.","Stomp like an elephant 5 times, then tiptoe like a mouse 5 times.","Reach for the sky, then touch your toes. Do it 3 times.","Waddle like a penguin in place.","Roll your shoulders and shake out your hands."],mid:["Stand up and stretch both arms overhead. Hold for 5 seconds.","March in place for 20 steps.","Roll your shoulders back 5 times, then forward 5 times.","Touch your toes 5 times, slowly.","Do 10 slow arm circles, then switch direction.","Reach left, then right. Repeat 5 times.","Take 5 slow, deep breaths. Raise your arms as you breathe in.","Shake out your hands, then your arms, then your legs."],old:["Stand up and stretch overhead. Hold for 10 seconds.","Roll your neck slowly from side to side, then roll your shoulders.","Take 5 slow, deep breaths.","March in place for 20 seconds.","Stretch your wrists and fingers, then shake them out.","Stand and twist gently left and right, 5 times each way."]};
function mvEnabled(){const v=ui().mv;return v===undefined?!older():!!v}
function mvCount(n,done){const t=Math.floor((n-1)/4)-Math.floor((done||0)/4);return t>0?t:0}
const MV_SECS=40;
function mvSecsLeft(){return mvEnabled()?mvCount(MAIN.length,doneCount())*MV_SECS:0}
function mvPrompt(c){const pool=older()?MV_POOL.old:young2()?MV_POOL.young:MV_POOL.mid;return pool[(Math.max(1,c/4)-1)%pool.length]}
function stepMove(o,st,next){const c=doneCount();let left=30,tm=null;o.innerHTML=`<div class="card mv-card"><h2>Movement break</h2><p class="mv-move">${esc(mvPrompt(c))}</p><p class="sub">You can do it sitting down if you need to.</p><div class="mv-time" id="mvTime" aria-live="off"></div><div class="row center" style="gap:12px;flex-wrap:wrap"><button class="btn ghost" id="mvStart">Start 30 seconds</button><button class="btn primary" id="mvGo">Back to the game</button></div></div>`;const t=o.querySelector("#mvTime"),b=o.querySelector("#mvStart"),g=o.querySelector("#mvGo");const stop=()=>{if(tm){clearInterval(tm);tm=null}};b.onclick=()=>{stop();left=30;t.textContent=left;b.disabled=true;tm=setInterval(()=>{if(!o.isConnected||o.hidden){stop();return}left--;if(left<=0){stop();t.textContent="Nice moving!";b.disabled=false;b.textContent="Do it again"}else t.textContent=left},1000)};g.onclick=()=>{stop();next()};g.focus()}
function certLines(){const ev=evidence(),out=[],seen=new Set;Object.keys(ev).forEach(c=>{const rr=ratingRow(c);if(!(rr.r>=3))return;const it=(ev[c].items||[]).find(i=>i.desc&&i.done);if(!it)return;let d=String(it.desc).replace(/\s+/g," ").trim();if(!d||seen.has(d))return;seen.add(d);d=d.charAt(0).toLowerCase()+d.slice(1);out.push((/^[a-z]+ing\b/.test(d)?"I did well at ":"I did well with ")+d)});return out}
function certDoc(){const lines=certLines(),g=doneCount(),nm=esc(S.student||"");const items=lines.length?lines.map(l=>`<li contenteditable="true">${esc(l)}.</li>`).join(""):`<li contenteditable="true">I finished ${g} ${g===1?"stop":"stops"} on the ${esc(T.name)}.</li>`;return `<!doctype html><html><head><meta charset="utf-8"><title>Strengths certificate</title><style>
body{font:18px/1.5 Georgia,serif;margin:0;padding:24px;background:#fff;color:#2b2118}
.c{max-width:760px;margin:0 auto;border:10px double #b08d57;padding:28px 36px;text-align:center}
h1{margin:0 0 4px;font-size:34px}.sub{margin:0 0 18px;color:#6b5a45;font-size:16px}
.nm{display:inline-block;min-width:260px;border-bottom:2px solid #b08d57;font-size:30px;margin:6px 0 16px;padding:0 8px}
ul{text-align:left;margin:12px auto;max-width:600px;padding-left:24px}li{margin:8px 0}
.note{margin:18px auto 0;max-width:600px;text-align:left;border:1px solid #d8c9a9;border-radius:8px;padding:10px 14px;min-height:60px;white-space:pre-wrap}
.note:empty:before{content:"Click here to add a note for the family.";color:#999;font-style:italic}
.sig{margin-top:26px;text-align:left;max-width:600px;margin-left:auto;margin-right:auto;font-size:15px;color:#6b5a45}
.bar{max-width:760px;margin:0 auto 14px;font:14px sans-serif}.bar button{font:inherit;padding:8px 14px;cursor:pointer}
@media print{.bar{display:none}body{padding:0}.note:empty{display:none}.c{border-width:8px}}
</style></head><body><div class="bar">Click the name, any line, or the note to edit it. Then <button onclick="window.print()">Print</button></div>
<div class="c"><h1>Strengths certificate</h1><p class="sub">${esc(T.name)} · LP ${S.lp} · ${esc(gradeLabel(S.grade))} · ${esc(S.date||new Date().toLocaleDateString())}</p>
<div class="nm" contenteditable="true">${nm}</div><p style="margin:0">Here is what I showed in my learning meeting:</p><ul>${items}</ul><div class="note" contenteditable="true"></div><div class="sig">Teacher: ______________________</div></div></body></html>`}
async function makeCertificate(){if(!certLines().length&&!doneCount()){toast("Finish a stop or rate a standard 3 or 4 first.");return}const doc=certDoc(),name=`${slug(T.name)}-lp${S.lp}-${slug(S.student||"student")}-strengths-certificate.html`;try{const u=URL.createObjectURL(new Blob([doc],{type:"text/html"})),a=document.createElement("a");a.href=u;a.download=name;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),4e3);toast("Saved to your downloads. Open the file, edit the note, and print it.")}catch(e){toast("The download did not work here.")}}
{const cb=$("certBtn");if(cb)cb.onclick=makeCertificate}
'''

def _esc(x): return x

must('img{max-width:100%}[hidden]:not([hidden=until-found i]){display:none!important}</style></head><body>',
     'img{max-width:100%}[hidden]:not([hidden=until-found i]){display:none!important}'+CSS.replace('\n','')+'</style></head><body>')
# setup checkbox
must('Sticker picks, bonus spins and path choices. Turn them off for a shorter, plainer sitting.</p>\n          </div>',
     'Sticker picks, bonus spins, path choices and the mystery picture. Turn them off for a shorter, plainer sitting.</p>\n          </div>\n          <div class="check-item">\n            <label><input type="checkbox" id="suMv"> Movement breaks</label>\n            <p class="check-note">A short movement card after every fourth stop, with an optional 30 second timer. On by default for TK to 5th grade. Adds about 40 seconds per break to the time estimate.</p>\n          </div>')
must('$("suExtras").checked=!S.extrasOff;','$("suExtras").checked=!S.extrasOff;$("suMv").checked=mvEnabled();')
must('$("suExtras").onchange=e=>{S.extrasOff=!e.target.checked;save()};','$("suExtras").onchange=e=>{S.extrasOff=!e.target.checked;save()};$("suMv").onchange=e=>{ui().mv=e.target.checked;save();setupInfo()};')
# time estimates
must('const secs=buildRoute(),main=MAIN.length,lv=LV.length;','const secs=buildRoute()+(mvEnabled()?mvCount(MAIN.length,0)*MV_SECS:0),main=MAIN.length,lv=LV.length;{const mc=$("suMv");if(mc)mc.checked=mvEnabled()}')
must('const secs=left.reduce((a,r)=>a+(r.parts||[]).reduce((b,p)=>b+(p.dur||60),0),0);','const secs=left.reduce((a,r)=>a+(r.parts||[]).reduce((b,p)=>b+(p.dur||60),0),0)+mvSecsLeft();')
# collect + runSteps
must('if(!first){go(next);return}if(older()){go(next);return}if(S.extrasOff){S.stickers.push(unusedStickers(1)[0]);save();go(next);return}const steps=["prize"],c=doneCount();if(!st.lv){if(c%3===0)steps.push("spin");if(next&&c%4===2)steps.push("path")}runSteps(steps,st,()=>go(next))}',
     'if(!first){go(next);return}const c0=doneCount(),mv=!st.lv&&!!next&&c0%4===0&&mvEnabled();if(older()||S.extrasOff){if(S.extrasOff&&!older()){S.stickers.push(unusedStickers(1)[0]);save()}if(mv)runSteps(["move"],st,()=>go(next));else go(next);return}const steps=["prize"],c=c0;if(!st.lv){if(mysteryStep(c,next))steps.push("mystery");if(c%3===0)steps.push("spin");if(next&&c%4===2)steps.push("path");if(mv)steps.push("move")}runSteps(steps,st,()=>go(next))}')
must('({prize:stepPrize,spin:stepSpin,path:stepPath})[s](o,st,nextStep)','({prize:stepPrize,spin:stepSpin,path:stepPath,mystery:stepMystery,move:stepMove})[s](o,st,nextStep)')
must('toast("The sticker pick is on the Student screen.")','toast("The next step is on the Student screen.")')
# map card
must('drawScene($("scene"));$("sceneTitle").textContent=T.sceneTitle;','drawScene($("scene"));paintMystery();$("sceneTitle").textContent=T.sceneTitle;')
# celebrate: full picture
must('<svg class="chest" viewBox="${T.goalBox}" role="img" aria-label="${T.goal}">${T.goalOpen(g)}</svg>','<svg class="chest" viewBox="${T.goalBox}" role="img" aria-label="${T.goal}">${T.goalOpen(g)}</svg>${mysteryOn()?`<div class="mys"><h4>Mystery picture</h4>${mysBox(12)}<p class="mys-cap">You uncovered the whole picture!</p></div>`:""}')
# certificate button
must('<button class="btn primary" id="saveRec">Save for this student</button>','<button class="btn primary" id="saveRec">Save for this student</button><button class="btn ghost" id="certBtn" title="Lists only what the student did well (rated 3 or 4), in plain words, with no ratings or numbers">Strengths certificate for the family</button>')
must('let toastT=null;function toast(msg){',JS+'let toastT=null;function toast(msg){')
# Science only: the "All essential standards" choice reads "All science standards" (it already runs every science standard for the grade)
must('let infoSeq=0;','function paintCheckLabel(){const o=$("suCheck")&&$("suCheck").querySelector(\'option[value="essential"]\');if(o)o.textContent=S.subj==="science"?"All science standards":S.subj==="social"?"All social studies standards":"All essential standards"}let infoSeq=0;')
must('$("suCheck").value=S.check||mode;','$("suCheck").value=S.check||mode;paintCheckLabel();')
must('$("suSubj").onchange=e=>{S.subj=e.target.value;save();setupInfo()}','$("suSubj").onchange=e=>{S.subj=e.target.value;save();paintCheckLabel();setupInfo()}')
must('Checking every essential standard for the grade. That is a long sitting, so check the time before you start.','Checking every ${S.subj==="science"?"science":S.subj==="social"?"social studies":"essential"} standard for the grade. That is a long sitting, so check the time before you start.')
