"""Tempat = susunan bagian dari benda3d.py + satu cahaya. Tiap fungsi = satu baris di daftar.txt (3d tempat).
Kembali dict: cahaya, kam (titik-titik kamera yang dipakai; bidang yang tak terlihat dari sana dibuang), uk (ukuran tekstur khusus), jangkar (titik penting)."""
from benda3d import *
import cahaya3d as C
def gang_malam():
    """Gang kampung malam: gerobak nasgor di tengah, meja bahan di kiri, halaman rumah kuning di kanan. Titik pakai: gerobak (-0.7,3), meja (-10.6,7.5), halaman kanan (11,7)."""
    c=C.malam_kampung();G_=gerobak(-.72,3.0,-9)
    tanah();tanah(-60,60,17,120,g='jauh')
    rumah(-13.8,17,0,20.4,12,9.2,6,'#a9cdb4','#4f8f86','#b4593f',depan=(('pintu',4.2),('jendela',7.7,1),('jendela',.2,1),('jendela',-5,0)),kanan=(('jendela',-2.5,1),('jendela',2.4,1)))
    rumah(15.7,14,0,20.6,13,9.0,5.6,'#f0cf9a','#b8604a','#9c4a3c',depan=(('jendela',-7.7,1),('pintu',-4.1),('jendela',-.3,1),('jendela',4.5,0)),kiri=(('jendela',2.5,1),('jendela',-2.9,0)))
    rumah(-5.5,44,0,15,12,9.5,7,'#d9a6a0','#7a5a86','#b4593f',depan=(('pintu',4.5),('jendela',.9,1),('jendela',-3.5,1)));rumah(14.2,50,0,19.5,12,9.5,6.5,'#9fb8d6','#55709a','#9c4a3c',depan=(('jendela',-6.6,1),('jendela',-2.2,1)))
    teras(-13.8,15.9,0,20.6);teras(15.7,12.9,0,20.6);pagar_tembok(4.9,33,90)
    for y0,y1,x in((17,29,-3.05),(14,27,4.85)):kotak('rumah',B('rumah','#77718c',.2,.14),(x,(y0+y1)/2,.09),(.9,y1-y0,.2),.05)
    tiang_listrik(-5.4,13.2);tiang_listrik(4.0,38.1,tinggi=16)
    for q in(-1.5,-.75,.75,1.5):kabel((-5.4+q,13.1,15.4),(4.0+q,38,15.2),1.5+.2*q);kabel((-5.4+q,13.1,15.4),(-26,6+q,17.5),1.0);kabel((-5.4+q,13.1,15.4),(26,8+q,18.2),1.6+.15*q)
    kabel((-5.4,13,13.2),(8,14,10.2),1.3);lampu_jalan(4.0,38);lampu_teras(9.8,13.2);lampu_teras(-7.8,16.2);lampu_teras(-15.4,16.2);lampu_teras(17.2,13.2);jemuran(.9,24)
    lampu('POINT',(-3,42.5,7.5),700,'#ffc078',.8);lampu('AREA',(-2.9,23,5.2),160,'#ffc470',2.2,(1,0,-.35));lampu('AREA',(4.9,18,5.2),130,'#ffc470',2.2,(-1,0,-.35))
    bangku_plastik(-5.35,5.6,20);bangku_plastik(-6.9,8.3,-15,'#3f86b8');bangku_plastik(5.4,6.4,35);tabung_gas(-4.9,3.5)
    meja_kayu(-11.4,6.6,0,7.4,2.2,3.0);karung_beras(-13.7,6.5,0,3.01,tinggi=2.1);rak_telur(-11.9,6.3,0,3.01,g='depan');botol_minyak(-10.1,6.5,0,3.01,tinggi=1.9);cobek_bumbu(-8.7,6.3,0,3.01);lampu('POINT',(-11.4,2.5,9.5),420,'#ffc98a',1.2,tokoh=(5,.42))
    pohon_pisang(-17.5,13.2,tinggi=5.4,daun=5.4);pohon_pisang(7.0,10.6,tinggi=4.0,n=8,daun=4.4);pohon_pisang(-1.7,33,tinggi=7.5,daun=6)
    pohon_kelapa(-1.0,62,0,27,.10);pohon_kelapa(6.5,66,0,32,-.09,13);pohon_kelapa(-18.5,40,0,24,.08);pohon_kelapa(18,38,0,22,-.1)
    for x,y,r in((-16,33,4.2),(11,40,4.0),(-6,66,6.5),(14,70,7),(1.5,74,6)):semak_hijau(x,y,besar=r,z=3+r*.2,n=11)
    for x,y,r,j in((-4.4,15.7,.55,0),(-7.9,15.6,.5,1),(-11.8,15.5,.6,0),(-16.5,15.6,.5,1),(6.0,12.6,.5,1),(13.4,12.5,.6,0),(17.6,12.6,.55,1),(4.9,30,.5,0),(4.9,33,.5,1),(4.9,36.5,.5,0),(-3.0,30.5,.7,0)):pot(x,y,z=.3 if y<29 else 0,besar=r,semak_=j)
    rumput_liar((-19,19,-9,13),170,((-5.5,4.4,-9,5.8),(-15.5,-7,-9,8.4),(6.5,16,-9,9.5)));rumput_liar((-19,19,9,15.5),40,((-3,4.6,9,16),),11)
    awan(((9,150,62,9.5,16),(-30,155,48,7.5,12),(30,160,40,8,12),(-8,165,38,6,10)))
    return dict(cahaya=c,kam=[(-4,-24,5),(-3.5,-9,5.5),(1.5,-17,4.4),(5,-9,5),(-14,-9,5),(-9,-9,5),(8,-12,5),(13,-12,5)],uk={'gerobak':4096,'tanah':5120},jangkar=dict(wajan=G_['wajan'],lampu=G_['lampu']))
def gang_siang():
    """Gang yang sama waktu siang, tanpa gerobak: tempat umum untuk cerita kampung."""
    c=C.siang_kampung();tanah(warna='#cdbfa6');tanah(-60,60,17,120,warna='#cdbfa6',g='jauh')
    rumah(-13.8,17,0,20.4,12,9.2,6,'#a9cdb4','#4f8f86','#c4623f',depan=(('pintu',4.2),('jendela',7.7,2),('jendela',.2,2)),kanan=(('jendela',-2.5,2),));rumah(15.7,14,0,20.6,13,9.0,5.6,'#f0cf9a','#b8604a','#b0503c',depan=(('jendela',-7.7,2),('pintu',-4.1),('jendela',-.3,2)),kiri=(('jendela',2.5,2),))
    rumah(-5.5,44,0,15,12,9.5,7,'#d9a6a0','#7a5a86','#c4623f',depan=(('pintu',4.5),('jendela',.9,2)));rumah(14.2,50,0,19.5,12,9.5,6.5,'#9fb8d6','#55709a','#b0503c',depan=(('jendela',-6.6,2),))
    teras(-13.8,15.9,0,20.6);teras(15.7,12.9,0,20.6);pagar_tembok(4.9,33,90);tiang_listrik(-5.4,13.2);lampu_teras(9.8,13.2,nyl=0);jemuran(.9,24)
    for q in(-1.5,-.75,.75,1.5):kabel((-5.4+q,13.1,15.4),(-26,6+q,17.5),1.0);kabel((-5.4+q,13.1,15.4),(26,8+q,18.2),1.6+.15*q)
    bangku_plastik(-6.9,8.3,-15,'#3f86b8');pohon_pisang(7.0,10.6,tinggi=4.0,n=8,daun=4.4);pohon_pisang(-17.5,13.2,tinggi=5.4);pohon_kelapa(-1.0,62);pohon_kelapa(6.5,66,0,32,-.09,13)
    for x,y,r in((-16,33,4.2),(11,40,4.0),(-6,66,6.5),(14,70,7)):semak_hijau(x,y,besar=r,z=3+r*.2,n=11)
    for x,y,j in((-4.4,15.7,0),(-7.9,15.6,1),(6.0,12.6,1),(13.4,12.5,0)):pot(x,y,z=.3,besar=.55,semak_=j)
    rumput_liar((-19,19,-9,15),120,((-6,6,-9,9),));awan(((9,150,62,9.5,16),(-34,155,52,7.5,12),(34,160,44,8,12)),warna='#ffffff')
    return dict(cahaya=c,kam=[(-4,-24,5),(4,-24,5),(0,-12,5)],uk={},jangkar={})
