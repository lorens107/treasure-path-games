p="docs/index.html"
s=open(p,encoding="utf-8").read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70])
    s=s.replace(a,b)
# paint
rep('''function qmPaint(b,m){b.dataset.m=m;b.textContent=(+b.dataset.q+1)+(m==="1"?" \\u2713":m==="0"?" \\u2717":"");b.setAttribute("aria-label","Question "+(+b.dataset.q+1)+(m==="1"?", right":m==="0"?", missed":", not marked yet"))}''',
'''function qmPaint(b,m){b.dataset.m=m;b.textContent=(+b.dataset.q+1)+(m==="1"?" \\u2713":m==="p"?" \\u00bd":m==="0"?" \\u2717":"");b.setAttribute("aria-label","Question "+(+b.dataset.q+1)+(m==="1"?", right":m==="p"?", partly right":m==="0"?", missed":", not marked yet"))}
function qmPart(p,k){return !!(p&&p.key&&typeof p.key[k]==="string"&&/Partial:/.test(p.key[k]))}''')
# html
rep('''const m=mk[k]||"";return`<button type="button" class="qm" data-qm data-pi="${r.pi}" data-q="${k}" data-m="${m}" aria-label="Question ${k+1}${m==="1"?", right":m==="0"?", missed":", not marked yet"}">${k+1}${m==="1"?" \\u2713":m==="0"?" \\u2717":""}</button>`''',
'''const m=mk[k]||"";return`<button type="button" class="qm" data-qm data-pi="${r.pi}" data-q="${k}" data-m="${m}" aria-label="Question ${k+1}${m==="1"?", right":m==="p"?", partly right":m==="0"?", missed":", not marked yet"}">${k+1}${m==="1"?" \\u2713":m==="p"?" \\u00bd":m==="0"?" \\u2717":""}</button>`''')
# click
rep('const c=pp.marks[q];pp.marks[q]=c===""?"1":c==="1"?"0":"";qmPaint(b,pp.marks[q]);const ans=pp.marks.filter(x=>x!=="").length,ok=pp.marks.filter(x=>x==="1").length;',
    'const c=pp.marks[q],hp=qmPart(st.parts[pi],q);pp.marks[q]=c===""?"1":c==="1"?(hp?"p":"0"):c==="p"?"0":"";qmPaint(b,pp.marks[q]);const ans=pp.marks.filter(x=>x!=="").length,ok=pp.marks.filter(x=>x==="1").length;')
# gradebook line
rep('const rt=[],ms=[];pp.marks.forEach((x,k)=>{if(x==="1")rt.push(k+1);else if(x==="0")ms.push(k+1)});if(rt.length)t+=`Right: question ${rt.join(", ")}. `;',
    'const rt=[],ms=[],pt=[];pp.marks.forEach((x,k)=>{if(x==="1")rt.push(k+1);else if(x==="p")pt.push(k+1);else if(x==="0")ms.push(k+1)});if(rt.length)t+=`Right: question ${rt.join(", ")}. `;if(pt.length)t+=`Partly right: question ${pt.join(", ")}. `;')
# hint texts
rep('Tap each question: once for right, twice for missed.','Tap each question: once for right, twice for missed. Where the key lists a partial answer: twice for partly right, three times for missed.')
rep('Tap the number beside a question: once for right, twice for missed.','Tap the number beside a question: once for right, twice for missed. Where the key lists a partial answer: twice for partly right, three times for missed.')
# css
rep('.qm[data-m="0"]{background:#f8d9d4;border-color:#b3392b}','.qm[data-m="0"]{background:#f8d9d4;border-color:#b3392b}.qm[data-m="p"]{background:#fdeec8;border-color:#b7791f}')
open(p,"w",encoding="utf-8").write(s)
print("ok")
