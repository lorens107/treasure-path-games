p="docs/index.html"
s=open(p,encoding="utf-8").read()
a='(!COV?subjSet().some(x=>x==="science"||x==="social")?"Checks every "+subjWords()+" standard in this game. These are not on the essential list, which at this school is reading and math.":'
assert s.count(a)==1
b='(!COV?subjSet().some(x=>x==="science"||x==="social")?(subjSet().some(x=>x!=="science"&&x!=="social")?"Checks the essential reading, writing and math standards for the grade, plus science and social studies standards. The science and social studies standards are not on the essential list, which at this school is reading and math.":"Checks every "+subjWords()+" standard in this game. These are not on the essential list, which at this school is reading and math."):'
s=s.replace(a,b);open(p,"w",encoding="utf-8").write(s);print("ok")
