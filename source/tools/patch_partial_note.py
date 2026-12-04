p="docs/index.html"
s=open(p,encoding="utf-8").read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80])
    s=s.replace(a,b)
helper='''const qmPN=b=>{try{const pi=+b.dataset.pi,q=+b.dataset.q,pp=note(id).p[pi],host=b.closest("li")||b.parentElement;let w=host.querySelector(`.qm-pn[data-q="${q}"]`);if(((pp.marks||[])[q])!=="p"){if(w)w.remove();if(pp.pn)delete pp.pn[q];return}if(w)return;pp.pn=pp.pn||{};if(pp.pn[q]==null){const key=st.parts[pi].key&&st.parts[pi].key[q];let t="";if(typeof key==="string"&&key.indexOf("Partial:")>=0){t=key.split("Partial:")[1].trim().split(/\\.\\s/)[0].replace(/\\s*\\([^()]*\\)\\s*$/,"").replace(/\\.$/,"").replace(/,? (?:and )?(?:is|are) approaching$/,"")}pp.pn[q]=t}w=document.createElement("div");w.className="qm-pn";w.setAttribute("data-q",q);const inp=document.createElement("input");inp.type="text";inp.value=pp.pn[q];inp.placeholder="What was partly right?";inp.setAttribute("aria-label","What was partly right on question "+(q+1));inp.oninput=()=>{note(id).p[pi].pn[q]=inp.value;save()};w.appendChild(inp);host.appendChild(w);save()}catch(e){console.error(e)}};'''
# define helper after qmInline(v) and restore for existing marks
rep('qmInline(v);v.querySelectorAll("[data-qm]").forEach(b=>b.onclick=()=>{',
    'qmInline(v);'+helper+'v.querySelectorAll("[data-qm]").forEach(b=>qmPN(b));v.querySelectorAll("[data-qm]").forEach(b=>b.onclick=()=>{')
# call on tap
rep('pp.marks[q]=c===""?"1":c==="1"?(hp?"p":"0"):c==="p"?"0":"";qmPaint(b,pp.marks[q]);',
    'pp.marks[q]=c===""?"1":c==="1"?(hp?"p":"0"):c==="p"?"0":"";qmPaint(b,pp.marks[q]);qmPN(b);')
# reset path when count boxes are typed
rep('if(pp.marks){delete pp.marks;v.querySelectorAll(`[data-qm][data-pi="${el.dataset.pi}"]`).forEach(b=>qmPaint(b,""))}',
    'if(pp.marks){delete pp.marks;v.querySelectorAll(`[data-qm][data-pi="${el.dataset.pi}"]`).forEach(b=>{qmPaint(b,"");qmPN(b)})}')
# gradebook
rep('if(pt.length)t+=`Partly right: question ${pt.join(", ")}. `;',
    'if(pt.length)t+=`Partly right: ${pt.map(k=>"question "+k+((pp.pn&&pp.pn[k-1])?" ("+String(pp.pn[k-1]).trim().replace(/\\.$/,"")+")":"")).join("; ")}. `;')
# css
rep('.qm[data-m="p"]{background:#fdeec8;border-color:#b7791f}','.qm[data-m="p"]{background:#fdeec8;border-color:#b7791f}.qm-pn{margin:4px 0 6px 0}.qm-pn input{width:100%;box-sizing:border-box;font:inherit;font-size:.95rem;padding:4px 8px;border:2px solid #b7791f;border-radius:8px;background:var(--bg);color:var(--ink)}')
open(p,"w",encoding="utf-8").write(s);print("ok")
