import os,sys;os.environ['ASLI']='1'
from susun import *
A=Adegan('T')
for l in A.L:
    if l['jenis']=='grup':l['bayang']=[];l['uap']=[-900,-900]
A.cam=(10,.05,-108);A.daun=[];o=A(2.0,cv2.imread('sampul-grup.png',-1));cv2.imwrite('sampul-latar.png',o)
R='/home/claude/kantong-kiri-narasi/';sys.path.insert(0,R+'scripts');import sampul_reel as s
s.FONT=R+'tools3d/fonts/InterDisplay-Black.otf';s.buat_sampul('sampul-latar.png',sys.argv[1],'','sampul.png')
