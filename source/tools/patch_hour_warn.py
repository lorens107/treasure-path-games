p="docs/index.html"
s=open(p,encoding="utf-8").read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80])
    s=s.replace(a,b)
rep('$("pickCount").textContent=line;$("pickCount").classList.remove("warn");$("pickCount").classList.toggle("has-time",!!n)}',
    'const _lo=mins(secs*PACE_FAST),_hi=mins(secs*PACE_SLOW);if(n&&_lo>60)line+=` That is more than an hour even at a fast pace (${_lo} minutes). Untick some standards to fit your meeting.`;else if(n&&_hi>60)line+=" At a slower pace this could run past an hour.";$("pickCount").textContent=line;$("pickCount").classList.toggle("warn",!!(n&&_lo>60));$("pickCount").classList.toggle("has-time",!!n)}')
open(p,"w",encoding="utf-8").write(s);print("ok")
