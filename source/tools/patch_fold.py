p="docs/index.html"
s=open(p,encoding="utf-8").read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80])
    s=s.replace(a,b)
rep('const G=v.querySelector("details.teacher .tn-grid");if(G)T.before(G);',
    'const G=v.querySelector("details.teacher .tn-grid");if(G){T.before(G);tnFold(G,v)}')
fn=r'''function tnFold(G,v){try{const rows=[...G.children].filter(r=>r.classList.contains("tn-row")&&r.querySelector('input[data-f="right"]'));if(rows.length<5||G.parentElement.classList.contains("tn-fold"))return;const d=document.createElement("details");d.className="tn-fold";const sm=document.createElement("summary");d.appendChild(sm);G.before(d);[...G.children].filter(r=>rows.indexOf(r)<0).forEach(r=>d.before(r));d.appendChild(G);const upd=()=>{const n=rows.filter(r=>r.querySelector('input[data-f="right"]').value!=="").length;sm.textContent="Counts: "+n+" of "+rows.length+" parts scored. Open to type or fix a count."};upd();d.open=!v.querySelector("[data-qm]");const root=G.closest("details.teacher")||v;["input","click","change"].forEach(ev=>root.addEventListener(ev,()=>setTimeout(upd,0)))}catch(e){console.error(e)}}
'''
rep('function qmInline(v){',fn+'function qmInline(v){')
rep('.qm-pn{margin:4px 0 6px 0}','.tn-fold{margin:0 0 10px;border:2px solid var(--line);border-radius:10px;padding:6px 10px}.tn-fold>summary{cursor:pointer;font-weight:700}.tn-fold[open]>summary{margin-bottom:8px}.qm-pn{margin:4px 0 6px 0}')
open(p,"w",encoding="utf-8").write(s);print("ok")
