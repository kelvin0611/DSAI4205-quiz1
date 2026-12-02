import re,sys,html,json
part,notes,mapf=sys.argv[1:4]
s=open(part).read()
# parse notes
L=[l.rstrip('\n') for l in open(notes) if l.strip()]
shots={};cur=None
for l in L:
    m=re.match(r'^([A-Za-z0-9]+)\|(\d+)\|(.*)$',l)
    if m: cur=(m[1],m[2]); shots[cur]=[m[3]]
    else: shots[cur].append(l)
def label(k,p):
    return {'L':f'{k} slide {p}','ER':f'Exam Review slide {p}'}.get(re.sub(r'\d','',k)[:2] if k.startswith('L') else k, f'{k} p.{p}')
def block(k,p):
    t=shots[(k,p)]; pts=t[1:]
    assert 2<=len(pts)<=4,(k,p)
    lab = f'{k} slide {p}' if re.match(r'L\d',k) or k=='ER' else {'PP25s1':'2025s1 期考 原題','PP26s2':'2026s2 期考 原題','ASM2':'Assignment 2 原題','RQ':'Exam Revision Questions 原題'}.get(k,k)+f' 第 {p} 頁'
    li=''.join(f'<li>{html.escape(x,quote=False)}</li>' for x in pts)
    return f'<details class="shot"><summary>📷 {lab}：{html.escape(t[0],quote=False)}</summary><figure><img src="img/{k}/p{p}.jpg" loading="lazy" alt="{lab}"><ul>{li}</ul></figure></details>\n'
mp=json.load(open(mapf))
used=set()
# process from bottom to top: compute positions first
ops=[]
for anchor,kind,items in mp:
    i=s.find(anchor); assert i>=0,anchor; assert s.find(anchor,i+1)<0 or kind!='concept',("dup anchor",anchor)
    if kind=='concept':
        st=s.rfind('<div class="concept"',0,i); j=st; depth=0
        for m in re.finditer(r'<div\b|</div>',s[st:]):
            depth+= 1 if m[0]=='<div' else -1
            if depth==0: pos=st+m.start(); break
    elif kind=='after':  # after the end of the line containing anchor
        pos=s.find('\n',i)+1
    elif kind=='before':
        pos=s.rfind('\n',0,i)+1
    b=''
    for k,p in items:
        assert (k,p) not in used,(k,p); used.add((k,p)); b+=block(k,str(p))
    ops.append((pos,b))
for pos,b in sorted(ops,reverse=True):
    s=s[:pos]+b+s[pos:]
open(part,'w').write(s)
print('inserted',len(used),'unused notes:',sorted(set(shots)-used))
