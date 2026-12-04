import sys
f=sys.argv[1]
s=open(f,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:70],s.count(a))
    s=s.replace(a,b)
rep('<div class="stop-grid">${stopBody(st)}<aside class="tool"','<div class="stop-cols"><div class="stop-main"><div class="stop-grid">${stopBody(st)}<aside class="tool"')
rep('<details class="teacher" ${opt.openNotes===false?"":"open"}>','</div><details class="teacher" ${opt.openNotes===false?"":"open"}>')
rep('  </details>`;v.querySelectorAll("[data-f]")','  </details></div>`;v.querySelectorAll("[data-f]")')
rep('function openStop(id,opt){','''function qmInline(v){try{const T=v.querySelector("details.teacher .teach");if(!T)return;const G=v.querySelector("details.teacher .tn-grid");if(G)T.before(G);const many=T.querySelector(":scope > ol");let moved=0;v.querySelectorAll(".qmarks").forEach(box=>{const bs=[...box.querySelectorAll("[data-qm]")];if(!bs.length)return;const pi=+bs[0].dataset.pi;const host=many?many.children[pi]:T;const lis=host?[...host.querySelectorAll(".teach-ans > ol > li")]:[];if(lis.length!==bs.length)return;bs.forEach((b,k)=>lis[k].prepend(b,document.createTextNode(" ")));box.hidden=true;box.setAttribute("data-moved","1");moved++});if(moved&&!T.querySelector(".qm-hint")){const p=document.createElement("p");p.className="small qm-hint";p.textContent="Tap the number beside a question: once for right, twice for missed.";T.prepend(p)}}catch(e){console.error(e)}}
function openStop(id,opt){''')
rep('v.querySelectorAll("[data-qm]").forEach(b=>b.onclick=','qmInline(v);v.querySelectorAll("[data-qm]").forEach(b=>b.onclick=')
rep('body.student-screen .stop-head{margin-bottom:10px}','''.stop-cols{display:flex;flex-direction:column;gap:16px}.stop-cols>details.teacher{order:-1;margin:0}.stop-cols .qm{margin:0 8px 0 0;min-width:3em;vertical-align:baseline}
@media(min-width:1100px){.stop-cols{display:grid;grid-template-columns:minmax(0,1fr) minmax(400px,480px);align-items:start}.stop-cols>details.teacher{order:0;position:sticky;top:8px;max-height:calc(100vh - 16px);overflow:auto}}
body.student-screen .stop-cols{display:block}
body.student-screen .stop-head{margin-bottom:10px}''')
open(f,'w',encoding='utf-8').write(s)
print('ok')
