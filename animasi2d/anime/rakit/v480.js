// ===== Short 48 awal cerita Aqua, memakai pustaka =====
const og=(c,g,X,Z,s,p,af)=>{bck(c,X,Z,s);psg(c,g,X,Z,s,p,af)};
const mulut=(t,k=.5)=>k*Math.abs(goy(t,8));
ADEGAN=[
(c,t)=>{KJ.alat.kam();const a=w('lebih'),b=w('bensin');og(c,'jaya74',-30,470,1.05,{t,...POSE.pegangDepan(),...EKSPRESI.sedih,yaw:-.35,by:-.2,look:[-.5,.1],blink:kedip(t+2)});di(c,72,0,170,c=>PUS.pompaBensin(c,{a:'Rp46',ua:50,k:'seliter',n:'BENSIN',sisi:1}),1.12);
  og(c,'hendra74',-225,60,1.14,{t,yaw:.3,by:.15,smile:1.1,brow:.8,talk:mulut(t),look:[.2,0],blink:kedip(t+1),...POSE.angkat(t,1,(c,w)=>{c.save();c.translate(w[0]+4,w[1]+4);PUS.botolKaca(c,250);c.restore()})});og(c,'upi',268,0,1.12,{t,...POSE.kagetTangan(),...EKSPRESI.kaget,yaw:-.6,by:-.4,look:[-.6,-.25],talk:mulut(t),blink:kedip(t)});
  di(c,-150,0,-120,c=>PUS.mejaBotol(c,['AIR','Rp75']),1.04);kar(c,540,405,pop(t,a-.1),-.03,[['LEBIH MAHAL?',108,M_]])},
(c,t)=>{KJ.alat.kam();const b=w('Pertamina');di(c,-230,0,200,c=>PUS.pompaBensin(c,{a:'Rp46',ua:50,k:'seliter',n:'BENSIN',sisi:-1}),1.12);og(c,'hendra74',40,40,1.16,{t,...POSE.telapak(t),yaw:-.1,smile:1,talk:mulut(t),look:[0,0],blink:kedip(t)});kar(c,540,470,pop(t,.1)*(1-ss(t,b-.4,b-.25)),-.03,[['TAHUN 1970-AN',104,M_]]);kar(c,540,470,pop(t,b-.2),.02,[['TIRTO UTOMO',92,H_],['kerja di Pertamina',58,C_]])},
(c,t)=>{KJ.alat.kam();const g=w('gagal'),k=ss(t,g-.1,g+.3);og(c,'hendraR',-190,190,1.14,{t,...POSE.angkatBahu(),...(t>g?EKSPRESI.sedih:EKSPRESI.bingung),yaw:.45,by:.25,look:[.6,.1],talk:mulut(t,.4),blink:kedip(t)},PUS.jas('#c8483a'));
  di(c,-140,0,20,c=>PUS.mejaKerja(c,560,270),1);di(c,42,-368,-10,c=>{PUS.suratResmi(c,['TAMU','AMERIKA']);c.translate(14,94);PUS.capTinta(c,'BATAL',t<g?0:mix(2.2,1.15,ss(t,g,g+.14)))},.84);di(c,265,0,60,c=>PUS.kursiKantor(c),1);kar(c,540,470,pop(t,.2)*(1-ss(t,g-.2,g-.05)),-.03,[['RAPAT PENTING',84,H_]]);kar(c,540,470,pop(t,g-.03),.03,[['RAPAT BATAL',118,M_]])},
(c,t)=>{KJ.alat.kam();const s=w('sakit'),m=w('minum');og(c,'elsa',0,60,1.16,{t,...POSE.angkat(t,1,(c,w)=>{c.save();c.translate(w[0]+4,w[1]+26);PUS.gelasAir(c,96);c.restore()}),sendiL:[[-96,-372],[-30,-318]],depanL:1,poseL:'santai',cerminL:1,...EKSPRESI.sedih,yaw:.2,nod:.35,lean:10+goy(t,3)*3,look:[.5,.2],tilt:.1,blink:kedip(t)});kar(c,540,470,pop(t,s-.1),-.03,[['SAKIT PERUT',112,M_],[t>m-.1?'habis minum air di sini':'...',52,C_]])}];
ganti('hendra','hendraR',BAJU.jas);
