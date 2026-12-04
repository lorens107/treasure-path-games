p="docs/index.html"
s=open(p,encoding="utf-8").read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80])
    s=s.replace(a,b)
rep('class="tk" data-pi="${pi}" data-i="${i}" data-auto="0"${on?" checked":""}>','class="tk" data-pi="${pi}" data-i="${i}" data-auto="${auto?1:0}"${on?" checked":""}>')
rep('${key.map((k,i)=>tickLi(st,k,pi,i,true,live)).join("")}</ul>`}return h}','${key.map((k,i)=>tickLi(st,k,pi,i,lab==="Say and look for",live)).join("")}</ul>`}return h}')
rep('marks:r?r.marks:void 0,pn:r?r.pn:void 0}))','marks:r?r.marks:void 0,pn:r?r.pn:void 0,tk:n&&n.tk&&Array.isArray(n.tk[pi])?n.tk[pi]:void 0}))')
rep('}else{const il=itemList(i.qs,i.key,tr);if(il)det=` (${il.label}: ${il.text})`}',
    '}else if(Array.isArray(i.tk)&&i.key&&i.key.length&&!(i.qs&&i.qs.length)){const kl=t=>{t=String(t);const m=t.match(/\\(([^()]*)\\)\\s*$/);if(m){const a=m[1].split(/,\\s*/);if(a.length>1&&/^[A-Z0-9.\\-]+$/.test(a[0]))return a.slice(1).join(", ")}return t.length>60?t.slice(0,57).trim()+"...":t};const met=[],no=[];i.key.forEach((k,x)=>(i.tk.indexOf(x)>=0?met:no).push(kl(k)));det=" ("+[met.length?"met: "+met.join("; "):"",no.length?"not yet: "+no.join("; "):""].filter(Boolean).join(". ")+")"}else{const il=itemList(i.qs,i.key,tr);if(il)det=` (${il.label}: ${il.text})`}')
open(p,"w",encoding="utf-8").write(s);print("ok")
