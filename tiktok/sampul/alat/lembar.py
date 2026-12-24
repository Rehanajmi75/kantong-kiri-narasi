from PIL import Image
import sys
N=['s23-pisang','s24-parkir','s26-maggot','s27-gunting','s06-penjaga-warung','s28-cucisepatu','s29-guru','s11-bakso','s25-kipas','s32-kopikeliling','s09-paralon']
s=Image.new('RGB',(6*320,2*569),'white')
for i,n in enumerate(N): s.paste(Image.open(f'/tmp/v/h/o-{n}.png').resize((316,562),Image.LANCZOS),(i%6*320,i//6*569))
s.save('/tmp/v/h/L.jpg',quality=88)
