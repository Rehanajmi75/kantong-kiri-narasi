import re,glob,json,os,sys
runs=dict(l.split('\t') for l in open('/home/claude/logs/runs.tsv').read().strip().split('\n'))
snap={};info={}
for f in glob.glob('/home/claude/logs/*.log'):
    rid=os.path.basename(f)[:-4]; cur=None; ts=None
    for l in open(f,encoding='utf-8',errors='replace'):
        m=re.match(r'\ufeff?(\S+Z) (.*)',l.rstrip('\n'))
        if not m: continue
        t,s=m.groups()
        a=re.match(r'([\w-]{11})  (.+)$',s)
        if a: cur=a.group(1); info.setdefault(cur,{})['title']=a.group(2); continue
        if cur and 'privacyStatus=' in s:
            info[cur]['p']=s.strip()
            info[cur].setdefault('hist',{})[rid]=re.search(r'privacyStatus=(\w+)',s).group(1)
        b=re.match(r'\s+views=(\S+)  likes=(\S+)  komentar=(\S+)  publishedAt=(.+) WIB',s)
        if b and cur:
            snap.setdefault(cur,[]).append((t[:19],)+b.groups()); cur=None
for v in snap.values(): v.sort()
json.dump({'snap':snap,'info':info},open('/home/claude/work/snap.json','w'),ensure_ascii=False,indent=0)
order=sorted(snap,key=lambda k:snap[k][-1][4])
last=max(v[-1][0] for v in snap.values());print('last',last)
for k in order:
    print(k,info[k]['title'][:70],'|',info[k]['p'][:90],'|',snap[k][-1])
    print('     ',' '.join(f"{x[0][5:16]}={x[1]}/{x[2]}" for x in snap[k]))
