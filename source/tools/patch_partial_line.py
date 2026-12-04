p="docs/index.html"
s=open(p,encoding="utf-8").read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80])
    s=s.replace(a,b)
rep('marks:r?r.marks:void 0}))','marks:r?r.marks:void 0,pn:r?r.pn:void 0}))')
rep('''const ip=itemParts(i.qs,i.key),lab=k=>ip?ip.arr[k]:clipQ(i.qs[k],k),R=[],W=[];mk.forEach((x,k)=>{if(x==="1")R.push(lab(k));else if(x==="0")W.push(lab(k))});det=` (${R.length?"right: "+R.join("; "):""}${R.length&&W.length?". ":""}${W.length?"missed: "+W.join("; "):""})`''',
'''const ip=itemParts(i.qs,i.key),lab=k=>ip?ip.arr[k]:clipQ(i.qs[k],k),R=[],W=[],P=[];mk.forEach((x,k)=>{if(x==="1")R.push(lab(k));else if(x==="p"){const w=i.pn&&i.pn[k]?String(i.pn[k]).trim().replace(/\\.$/,""):"";P.push(lab(k)+(w?" ("+w+")":""))}else if(x==="0")W.push(lab(k))});det=" ("+[R.length?"right: "+R.join("; "):"",P.length?"partly right: "+P.join("; "):"",W.length?"missed: "+W.join("; "):""].filter(Boolean).join(". ")+")"''')
open(p,"w",encoding="utf-8").write(s);print("ok")
