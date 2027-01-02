NAMA='short-73-nasgor-keliling'
# latar 3D: satu tempat (tiga-d/tempat3d.py) untuk semua adegan. Kolom kedua ADEGAN hanya menentukan suara sekitar
TIGAD='gang_malam';UAP=[-2.685,3.058,4.96]
ADEGAN=[(f,'malam',0,0,0,0,0,0) for f in ('Nasi goreng','Ini cerita','Modalnya sekitar','Buat beras','Dulu, waktu','Itu udah','Tapi tahun','Nyari empat','Terus kalau','Ingat, ini','Jadi kalau','Jawab di')]
# kamera awal dan akhir tiap adegan: x y z, titik lantai yang dituju x y, tele, tinggi cakrawala
KAM=[[(-3.5,-22.4,4.95,-.55,3,2400,1010),(1.1,-17.8,4.45,.07,3,2400,1010)],
[(-4.4,-9.2,5.4,-.9,4,2400,1180),(-2.7,-8.5,5.4,-.5,4,2400,1180)],
[(3.0,-10.4,5.4,-.7,4,2400,1190),(1.5,-9.4,5.4,-.9,4,2400,1190)],
[(-14.6,-6.6,5.0,-13.4,6.5,2400,1080),(-8.1,-6.6,5.0,-8.8,6.5,2400,1080)],
[(4.6,-24.0,5.4,.35,2.5,2400,1120),(2.2,-22.0,5.2,.35,2.5,2400,1120)],
[(-1.6,-9.6,5.5,-.3,4,2400,1180),(-.5,-7.9,5.5,-.2,4,2400,1180)],
[(-5.2,-24,5.6,-1.0,3,2400,1130),(-3.2,-21.5,5.3,-.7,3,2400,1130)],
[(1.6,-10.2,5.4,-.5,4,2400,1180),(.4,-8.8,5.4,-.35,4,2400,1180)],
[(8.6,-12.5,5.0,11.0,6.5,2400,1040),(11.2,-11.2,4.8,11.3,6.5,2400,1040)],
[(-9.2,-14.6,5.4,-4.9,0,2400,1080),(-7.6,-13.4,5.3,-4.7,0,2400,1080)],
[(4.2,-21.0,5.2,.3,3,2400,1110),(1.0,-18.8,4.9,.3,3,2400,1110)],
[(1.7,-19.6,4.9,.35,3,2400,1110),(.7,-18.6,4.9,.35,3,2400,1110)]]
S_=(-.2,4.75)
ORANG=[{'nasgor':S_,'upi':(2.86,.4)},{'nasgor':S_},{'nasgor':S_},{'upi':(-6.8,6.3)},{'nasgor':S_,'mira':(4.5,2.3),'ratna':(2.9,.5),'dodo':(-3.7,-.3)},{'nasgor':S_},{'nasgor':S_},{'nasgor':S_},{'wati':(12.5,6.8)},{'upi':(-5.0,-1.4)},{'nasgor':S_,'upi':(3.0,.3)},{'nasgor':S_,'upi':(2.86,.4)}]
MS=['masak','nasgor'];API=['masak']
GERAK=[[MS],[MS],[MS],[],[MS],[API],[API],[API],[['ayam',9.3,4.7,65,1.05],['ayam',11.5,3.0,-50,1.0],['bebek',9.5,7.9,40,1.05],['bebek',13.4,4.3,-65,1.0]],[API],[MS],[API]]
GANTI={'lima belas ribu':'Rp15 ribu','empat ratus ribu':'Rp400 ribu','empat liter':'4 liter','dua kilo':'2 kilo','satu setengah liter':'1,5 liter','satu koma dua juta':'Rp1,2 juta','delapan liter':'8 liter','dua ribu dua puluh tiga':'2023','lima puluh ribu':'Rp50 ribu'}
KUNCI={'nasi','goreng','berapa','bang','dodi','modalnya','beras','telur','minyak','bumbu','ramai','bersih','beda','susah','berat','tetangga','bebek','ayam','satu','pedagang','wajan','tim','rp15','rp400','ribu','rp12','juta','2023','rp50','8','liter'}
TEMPO=104
MURUNG={6,7}
SFX=[(0,'sepiring','desis',2.2),(0,'berapa','naik'),(1,'Bang','pop'),(1,'Sunter','pop'),(2,'Modalnya','geser'),(2,'empat','koin'),(3,'beras','pop'),(3,'telur','pop'),(3,'minyak','pop'),(3,'bumbu','pop'),(4,'Dulu','naik'),(4,'satu koma','hujankoin',1.2),(5,'bersih','bel'),(5,'Berasnya','geser'),(5,'delapan','thud'),(6,'dua ribu','thud'),(6,'beda','turun'),(7,'empat','pop'),(7,'susah','turun'),(7,'lima puluh','koin'),(7,'berat','thud'),(8,'habis','pop'),(8,'tetangga','pop'),(8,'bebek','pop'),(9,'satu','bel'),(9,'Tempat','geser'),(10,'bunyi','kaleng'),(10,'wajan','kaleng'),(10,'tim A','pop'),(10,'tim B','pop'),(11,'Jawab','pop')]
