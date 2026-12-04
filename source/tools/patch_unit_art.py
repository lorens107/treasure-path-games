import re,sys
sys.path.insert(0,"source/tools")
from unitart import unit_svg
p="docs/index.html"
s=open(p,encoding="utf-8").read()
UN="cubes|paper clips|craft sticks|tiles|buttons|blocks"
starts=[m.start() for m in re.finditer(r'"html": "<div style=\\"display:flex;gap:22px',s)]
rect=re.compile(r'<rect x=\\"(-?\d+)\\" y=\\"40\\" width=\\"(\d+)\\" height=\\"20\\" rx=\\"4\\" fill=\\"(#[0-9a-fA-F]{3,6})\\" stroke=\\"#4a3b32\\" stroke-width=\\"2\\"/>')
out=[];pos=0;n_parts=0;n_units=0;skipped=0
for k,h in enumerate(starts):
    end=starts[k+1] if k+1<len(starts) else len(s)
    seg_end=min(end,h+40000)
    pre=s[max(0,h-5000):h]
    m=re.findall(r'(?:measured with|measure with|Count the) ('+UN+')',pre)
    seg=s[h:seg_end]
    if not rect.search(seg): continue
    if not m: skipped+=1; continue
    unit=m[-1]
    # only touch rects inside this part's html string (stop at the end of the html string)
    cut=seg.find('</div>\\"')
    # html string ends at the first unescaped quote after content: find end of this json string
    j=h+len('"html": "'); 
    while True:
        j=s.find('"',j)
        if s[j-1]!='\\': break
        j+=1
    html=s[h:j]
    def sub(mm):
        global n_units
        x,w,fill=int(mm.group(1)),int(mm.group(2)),mm.group(3)
        art=unit_svg(unit,x,w,fill)
        n_units+=1
        return art.replace('"','\\"')
    new=rect.sub(sub,html)
    if new!=html:
        out.append((h,j,new));n_parts+=1
for h,j,new in reversed(out):
    s=s[:h]+new+s[j:]
open(p,"w",encoding="utf-8").write(s)
print("parts changed",n_parts,"units drawn",n_units,"skipped (no unit found)",skipped)
