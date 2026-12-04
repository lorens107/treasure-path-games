import sys
f=sys.argv[1]
s=open(f,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:70],s.count(a))
    s=s.replace(a,b)
# labels
rep('<summary>What you do, the answers, and the counts</summary>','<summary><span class="col-label tch">Teacher only view</span> <span class="small">what you do, the answers, and the counts</span></summary>')
rep('<div class="stop-cols"><div class="stop-main"><div class="stop-grid">','<div class="stop-cols"><div class="stop-main"><div class="col-label stu">Student view</div><div class="stop-grid">')
rep('body.student-screen .stop-cols{display:block}','body.student-screen .stop-cols{display:block}\n.col-label{display:inline-block;font-weight:800;font-size:.85rem;letter-spacing:.05em;text-transform:uppercase;padding:3px 12px;border-radius:999px;margin:0 0 8px}.col-label.stu{background:#dff3e4;color:#1f6b3a;border:2px solid #7cc796}.col-label.tch{background:#fde6cf;color:#8a4b00;border:2px solid #e8a85c;margin:0 6px 0 0}.tp-only{margin:0 0 14px}.tp-only>*{margin-top:0}')
# singular noun in TPMARK prompt
rep('units[0].noun==="sounds"?"sound":"word"','units[0].noun?String(units[0].noun).replace(/s$/,""):"word"')
# hook after parts + mover
rep('if(p.after)try{p.after(v,partCtx(st,p,pi,v))}catch(e){console.error(e)}});if(st.lv&&st.after)try{st.after(v)}catch(e){console.error(e)}renderTool();paintSupUsed();','if(p.after)try{p.after(v,partCtx(st,p,pi,v))}catch(e){console.error(e)}try{tpWords(st,p,pi,v)}catch(e){console.error(e)}});if(st.lv&&st.after)try{st.after(v)}catch(e){console.error(e)}tpOnlyMove(v);renderTool();paintSupUsed();')
rep('function qmInline(v){','''function tpWords(st,p,pi,v){if(!p||p.kind!=="words"||!p.words||!p.words.length||!window.TPMARK)return;const un=String(p.unit||"Word"),ws=p.words.map(x=>esc(String(x)));TPMARK(v,partCtx(st,p,pi,v),[{l:un+"s",t:"",w:ws,noun:un.toLowerCase()+"s"}],p.n===p.words.length?"words":false)}
function tpOnlyMove(v){try{const D=v.querySelector("details.teacher"),g=v.querySelector(".stop-grid"),T=D&&D.querySelector(".teach");if(!D||!g||!T)return;const sel="[data-teacher-only],.tpmark,.no-key,.tbar";const els=[...g.querySelectorAll(sel)].filter(e=>!e.parentElement.closest(sel)&&!e.closest("aside.tool"));if(!els.length)return;let box=D.querySelector(".tp-only");if(!box){box=document.createElement("div");box.className="tp-only";T.before(box)}els.forEach(e=>box.appendChild(e))}catch(e){console.error(e)}}
function qmInline(v){''')
open(f,'w',encoding='utf-8').write(s); print('ok')
