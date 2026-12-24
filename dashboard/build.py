import json,re,datetime as D,statistics as S,csv,math
d=json.load(open('/home/claude/work/snap.json'));snap,info=d['snap'],d['info']
M={ # id: nama, genre, gaya, pola judul
'jIAJ6ZtVKPI':('Air galon isi ulang','Uang dan bisnis','Grafis 2D','Ternyata segini'),
'Hulh7Kts5Pg':('Nol di rupiah','Sejarah uang','Grafis 2D','Pertanyaan'),
'MWTKahgVY3A':('Rp1.000 jadi Rp1','Sejarah uang','Grafis 2D','Pertanyaan'),
'S_a-xkfAHv4':('Gaji penjaga warung Madura','Uang dan bisnis','Grafis 2D','Ternyata segini'),
'GpGW_gr3rCU':('Modal bakso','Uang dan bisnis','Anime 90-an','Angka usaha'),
'Kn-imFliBpk':('Sayur di paralon','Bikin sendiri','Grafis 2D','Cara bikin'),
'xg1PSroPF1U':('Es teh jumbo','Uang dan bisnis','Anime 90-an','Angka usaha'),
'2Y1usbYp_nk':('Sanering vs redenominasi','Sejarah uang','Grafis 2D','Lainnya'),
'auyZ_ljxFos':('Sayur cepat panen','Bikin sendiri','Grafis 2D','Ternyata segini'),
'H-w0oYzXZGc':('Gaji naik tetap bokek','Uang dan bisnis','Grafis 2D','Pertanyaan'),
'erUC75ntWK4':('Kompos keranjang','Bikin sendiri','3D Pak Kantong','Cara bikin'),
'8Z-ZbVAq3sE':('Uang merah vs putih','Sejarah uang','Anime 90-an','Lainnya'),
'7mWGpHJtbkw':('Untung warmindo','Uang dan bisnis','Anime 90-an','Ternyata segini'),
'VcrnHNzOeBk':('Modal laundry','Uang dan bisnis','Anime 90-an','Pertanyaan'),
'BYykpB1TmMQ':('Warung Madura (panjang)','Uang dan bisnis','?','Pertanyaan'),
'kMOXLO-8dSk':('Kolam terpal lele','Bikin sendiri','3D Pak Kantong','Cara bikin'),
'UubCVOS9x-I':('Krismon 1998','Sejarah uang','Grafis 2D','Lainnya'),
'759X1wGI17o':('Kopi susu setahun','Uang dan bisnis','Anime 90-an','Angka usaha'),
'P_0SWKApRl0':('Omzet warung Madura (cuplikan)','Uang dan bisnis','?','Pertanyaan'),
'v2nuJ9r2l8k':('Omzet gorengan','Uang dan bisnis','Anime 90-an','Angka usaha'),
'_AlnPN2DvtA':('Penghasilan ojol','Uang dan bisnis','Anime 90-an','Ternyata segini'),
'TDhFXr3w_8k':('Koin kelapa sawit','Sejarah uang','Anime 90-an','Pertanyaan'),
'whwBxFZjqTE':('Rahasia gerobak gorengan','Rahasia di balik benda sehari-hari','Lukis 2.5D','Lainnya'),
'skCXQgsA3k0':('Kurir paket','Uang dan bisnis','Anime 90-an','Pertanyaan')}
def loc(s):return D.datetime.strptime(s,'%Y-%m-%d %H:%M')
def wib(z):return D.datetime.fromisoformat(z)+D.timedelta(hours=7)
rows=[]
for k,(n,g,st,h) in M.items():
    s=snap[k];pub=loc(s[-1][4])
    m=re.match(r'PT(?:(\d+)M)?(?:(\d+)S)?',info[k]['p'].split('durasi=')[1]);dur=int(m[1] or 0)*60+int(m[2] or 0)
    ser=[((wib(t)-pub).total_seconds()/3600,int(v),int(l)) for t,v,l,c,p in s if wib(t)>=pub]
    rows.append(dict(id=k,nama=n,judul=info[k]['title'].replace(' #shorts',''),genre=g,gaya=st,pola=h,tayang=pub.strftime('%Y-%m-%d %H:%M'),detik=dur,views=ser[-1][1],likes=ser[-1][2],komentar=int(s[-1][3]),umur=round(ser[-1][0],1),ser=ser))
rows.sort(key=lambda r:r['tayang'])
if __name__=='__main__':
    sh=[r for r in rows if r['detik']<200]
    print(len(rows),len(sh),sum(r['views'] for r in rows),sum(r['likes'] for r in rows),sum(r['komentar'] for r in rows))
    for r in rows: print(r['tayang'],r['nama'],r['detik'],r['views'],r['likes'],r['komentar'],r['umur'],[(round(a,1),v) for a,v,l in r['ser']][:7])
    set_=[r for r in sh if r['umur']>=40]
    print('growth after 40h',[(r['nama'],next(v for a,v,l in r['ser'] if a>=40),r['views']) for r in set_ if r['ser'][0][0]<200])
    push=[r for r in sh if r['views']>=200]
    for key in('genre','gaya','pola'):
        for val in sorted({r[key] for r in sh}):
            a=[r for r in sh if r[key]==val];p=[r for r in a if r in push];ps=[r for r in p if r['umur']>=40]
            print(key,val,'n',len(a),'push',len(p),'matang',len(ps),'med',S.median([r['views'] for r in ps]) if ps else None,'like/1000 all pushed',round(1000*sum(r['likes'] for r in p)/max(1,sum(r['views'] for r in p)),1),'matang',round(1000*sum(r['likes'] for r in ps)/max(1,sum(r['views'] for r in ps)),1),[round(1000*r['likes']/r['views'],1) for r in ps])
    def rk(x):
        o=sorted(x);return [o.index(i)+(o.count(i)-1)/2 for i in x]
    ps=[r for r in push if r['umur']>=40]
    def sp(a,b):
        a,b=rk(a),rk(b);ma,mb=S.mean(a),S.mean(b);return sum((x-ma)*(y-mb) for x,y in zip(a,b))/math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))
    print('n',len(ps),'dur~views',sp([r['detik'] for r in ps],[r['views'] for r in ps]),'date~views',sp([r['umur'] for r in ps],[r['views'] for r in ps]),'range',min(r['views'] for r in ps),max(r['views'] for r in ps))
