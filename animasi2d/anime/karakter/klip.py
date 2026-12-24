"""python klip.py <latar.png> <dir kelompok> <dir keluar> <mulai> <langkah>   gabungkan klip uji gerak"""
import os,sys,glob
h=os.path.dirname(os.path.abspath(__file__));s=open(h+'/../draf/satukan.py').read()
lat,kel,out,a,b=sys.argv[1:6];sys.argv=['satukan.py','jahit1',lat,'x'];s=s[:s.index("o=A(1.2")]
G={'__file__':h+'/../draf/satukan.py','__name__':'__main__'};exec(compile(s,'satukan','exec'),G);A,cv2=G['A'],G['cv2'];cv2.setNumThreads(1);os.makedirs(out,exist_ok=True)
for f in sorted(glob.glob(kel+'/*.png'))[int(a)::int(b)]:
    n=os.path.basename(f)[:-4];cv2.imwrite(f'{out}/{n}.jpg',A(int(n)/30,cv2.imread(f,-1)),[cv2.IMWRITE_JPEG_QUALITY,94])
