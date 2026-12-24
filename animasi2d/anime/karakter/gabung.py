"""python gabung.py <latar.png> <kelompok.png> <keluar.jpg>   latar lukisan siang + kelompok tokoh (resep sama dengan draf/satukan.py)"""
import re,os,sys
h=os.path.dirname(os.path.abspath(__file__));s=open(h+'/../draf/satukan.py').read()
lat,kel,out=sys.argv[1:4];sys.argv=['satukan.py','jahit1',lat,out]
s=s.replace("cv2.imread(f'/tmp/kerja/kel/{n}.png',-1)","cv2.imread(KEL,-1)")
exec(compile(s,h+'/../draf/satukan.py','exec'),{'__file__':h+'/../draf/satukan.py','__name__':'__main__','KEL':kel})
