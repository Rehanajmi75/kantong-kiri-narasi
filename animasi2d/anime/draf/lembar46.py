"""Lembar 12 gambar untuk Raihan. python lembar46.py <gambar-dir> <keluar.jpg> [png|jpg]   tanggal dan judul pendek di atas tiap gambar"""
import sys
from PIL import Image,ImageDraw,ImageFont
from sampul46 import T
N=[('46','Jum 1 Jan 12.00','Gaji pasukan oranye'),('47','Jum 1 Jan 18.00','Celengan Majapahit'),('48','Sab 2 Jan 18.00','Aqua lebih mahal dari bensin'),('49','Min 3 Jan 12.00','Jebakan nyamuk'),('50','Min 3 Jan 18.00','Ojek payung'),('51','Sen 4 Jan 12.00','Sepatu Bata'),('52','Sen 4 Jan 18.00','Uang kebun'),('53','Sel 5 Jan 12.00','Tukang cukur'),('54','Rab 6 Jan 12.00','Harga bensin dulu'),('55','Rab 6 Jan 18.00','Bikin tempe'),('56','Kam 7 Jan 12.00','Uang kain Buton'),('57','Kam 7 Jan 18.00','Konter pulsa')]
g,o=sys.argv[1:3];e=sys.argv[3] if len(sys.argv)>3 else 'png';w,h,j,a=600,1067,24,104;K=4
L=Image.new('RGB',(K*(w+j)+j,3*(h+a+j)+j),(250,247,240));d=ImageDraw.Draw(L);F=ImageFont.truetype(T,38);G=ImageFont.truetype(T,30)
for i,(n,t,s) in enumerate(N):
    x=j+i%K*(w+j);y=j+i//K*(h+a+j);d.text((x,y+6),f'{i+1}. {s}',font=F if F.getlength(f'{i+1}. {s}')<=w else ImageFont.truetype(T,33),fill=(40,28,20));d.text((x,y+56),t,font=G,fill=(176,84,40));L.paste(Image.open(f'{g}/{n}.{e}').convert('RGB').resize((w,h),Image.LANCZOS),(x,y+a))
L.save(o,quality=90);print(L.size)
