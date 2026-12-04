p="docs/index.html"
s=open(p,encoding="utf-8").read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80])
    s=s.replace(a,b)
rep('"Read the directions aloud. The story is on the screen under Look back. Then read each question, one at a time. If a question needs the story, read the sentence it asks about. If the student struggled to read the story in the last stop, read the whole story aloud first."',
    '"The story is on the screen under Look back. If a question needs the story, read the sentence it asks about. If the student struggled to read the story in the last stop, read the whole story aloud first."')
rep('window.GXreadsText(p,S.grade,call)?"Read the directions aloud. Then read the text on the screen aloud, once, and again if the student asks. Then read each question, one at a time.":""):"");else add("run",young?(window.GXreadsText&&window.GXreadsText(p,S.grade,call)?"Read the directions aloud. Then read the text on the screen aloud, once, and again if the student asks.":""):"");',
    'window.GXreadsText(p,S.grade,call)?"":""):"");else add("run",young?(window.GXreadsText&&window.GXreadsText(p,S.grade,call)?"":""):"");')
open(p,"w",encoding="utf-8").write(s);print("ok")
