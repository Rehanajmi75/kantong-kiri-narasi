import sys,json;sys.path.insert(0,'/home/claude/work')
from build import rows
gt=sys.argv[1]
out=[];snapr=[]
for r in rows:
    r=dict(r)
    if r['gaya']=='?': r['gaya']=gt
    r['jenis']='Short' if r['detik']<200 else 'Panjang'
    r['keadaan']=('Panjang' if r['jenis']=='Panjang' else 'Tidak jalan' if r['umur']>=24 and r['views']<150 else 'Masih bergerak' if r['umur']<40 else 'Selesai')
    r['like_per_1000']=round(1000*r['likes']/r['views'],1) if r['views']>=200 else None
    if r['id']=='erUC75ntWK4': pass
    for a,v,l in r['ser']: snapr.append(dict(id=r['id'],nama=r['nama'],jam=round(a,2),views=v,likes=l))
    del r['ser'];out.append(r)
json.dump(out,open('/home/claude/work/video.json','w'),ensure_ascii=False,indent=1)
json.dump(snapr,open('/home/claude/work/pembacaan.json','w'),ensure_ascii=False)
from collections import Counter
print(Counter(r['keadaan'] for r in out),len(snapr))
