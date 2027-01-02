// ===== Short 65 kembalian permen (30 sampai 40 detik). Minimarket, buku undang-undang, dan layar bayar rekaan sendiri, bukan tiruan toko atau aplikasi asli =====
const og=(c,g,X,Z,s,p,af)=>{bck(c,X,Z,s);psg(c,g,X,Z,s,p,af)};
const mulut=(t,k=.5)=>k*Math.abs(goy(t,8));const L65='#4a2f20';const km=()=>{KJ.alat.kam();CAHAYA.rim='#fff2dc'};
ganti('mira','kasir',{baju:'#3f8f86',bajuB:'#2c6a64',garisB:'#173a38',kerah:'polo',kerahF:'#f0c84a',panjang:0});
ganti('elsa','pegBI',{baju:'#3f6f9a',bajuB:'#2c5074',garisB:'#16283c'});
ganti('hendra','pakHukum',{baju:'#fbf6ea',bajuB:'#cfc8d0',garisB:'#4b4458',kerah:'kemeja',celana:'#3b3f55',celanaB:'#2a2d40',garisL:'#14161f',sepatu:'#2e2830'});
const tanya65=(c,x,y,u,r=0)=>{if(u<2)return;c.save();c.translate(x,y);c.rotate(r);huruf(c,'?',0,0,u,'#ffd65a',L65,u*.14);c.restore()};
// kasir di belakang meja: telapak terbuka berisi isi(c)
const meja65=(c,X=-150,Z=130,o)=>di(c,X,0,Z,c=>PUS.mejaKasir(c,o),1);
const strukTgn={depanL:1,poseL:'jepit',cerminL:1,bawahL:(c,q)=>{c.save();c.translate(q[0]-40,q[1]+66);c.rotate(-.06);PUS.strukKecil(c);c.restore()}};
ADEGAN=[
(c,t)=>{km();const a=w('permen'),b=w('ditolak'),n=goy(t,2)*5;
  og(c,'kasir',-190,260,1.26,{t,yaw:.35,by:.2,smile:1,brow:.6,talk:0,look:[.45,.05],blink:kedip(t),sendiR:[[98,-384],[158,-408+n]],depanR:1,poseR:'buka',cerminR:-1,putarR:-.25,...POSE.santai(-1)});
  meja65(c);{const q=ss(t,a-.35,a);di(c,10,-514+n*1.2,250,c=>{c.scale(Math.max(.01,q),Math.max(.01,q));PUS.permenTiga(c)},1)}
  og(c,'upi',262,10,1.15,{t,yaw:-.55,by:-.35,lebar:.7,alisNaik:t>a?1:.4,brow:.3,smile:t>a?-.4:.6,talk:mulut(t,.8),look:[-.6,.05],tilt:-.09+goy(t,1.5)*.02,blink:kedip(t+1),sendiL:[[-106,-366],[-98,-442+goy(t,3)*4]],...strukTgn,...POSE.santai(1)});
  tanya65(c,590,690,160*pop(t,b-.1),-.08+goy(t,3)*.05);
  kar(c,540,400,pop(t,-.15)*(1-ss(t,b-.45,b-.3)),-.02,[['KEMBALIAN',66,C_],['JADI PERMEN',116,H_]],{w:820});kar(c,540,400,pop(t,b-.28),.02,[['BOLEH DITOLAK?',104,M_]],{w:860})},
(c,t)=>{km();const a=w('Bank'),b=w('berhak');
  og(c,'pegBI',-215,150,1.2,{t,yaw:.3,by:.15,smile:.9,brow:.7,look:[.45,0],talk:mulut(t,.3),blink:kedip(t),...POSE.telapak(t,1),...POSE.santai(-1)});
  og(c,'upi',255,40,1.14,{t,yaw:-.45,by:-.25,...(t>b?{smile:1.1,brow:.9}:{alisNaik:.8,lebar:.6,smile:.3}),look:[-.5,0],talk:0,blink:kedip(t+1),sendiL:[[-104,-370],[-112,-448+goy(t,3)*5]],depanL:1,poseL:'buka',cerminL:1,bawahL:(c,q)=>{c.save();c.translate(q[0]-2,q[1]-34);c.scale(.8,.8);PUS.permenTiga(c);c.restore()},...POSE.santai(1)});
  kar(c,540,400,pop(t,-.1)*(1-ss(t,a-.25,a-.1)),-.02,[['BOLEH!',170,H_]],{w:640});kar(c,540,400,pop(t,a-.1),.02,[['KATA BANK INDONESIA',62,C_],[t>b-.12?'BERHAK NOLAK':'...',112,H_]],{w:860})},
(c,t)=>{km();const a=w('Undang-Undang'),b=w('wajib'),d=w('rupiah');
  og(c,'pakHukum',265,110,1.16,{t,...POSE.tunjukBenda(t,-1),...POSE.santai(1),yaw:-.35,by:-.15,smile:.5,brow:.8,look:[-.5,0],talk:0,blink:kedip(t)});
  c.save();c.translate(345,1110+goy(t,1.6)*6);c.rotate(-.04);{const s=Math.max(.01,pop(t,a-.3))*1.12;c.scale(s,s)}PUS.bukuUU(c);c.restore();
  if(t>d-.1){for(const[i,x,n,r]of[[0,300,50,-.14],[1,500,20,.1],[2,690,10,-.06]]){const q=pop(t,d-.08+i*.1);if(q>.01){c.save();c.translate(x,1560+i%2*36);c.scale(q,q);nota(c,0,0,250,r,n);c.restore()}}}
  kar(c,540,400,pop(t,-.05),-.02,[[t>b-.15?'BAYAR DI SINI WAJIB':'UNDANG-UNDANG',62,C_],[t>b-.15?(t>d-.12?'PAKAI RUPIAH':'...'):'MATA UANG',112,t>b-.15?H_:M_]],{w:860})},
(c,t)=>{km();const a=w('kurungan'),b=w('setahun'),d=w('dua'),e=w('denda');
  og(c,'pakHukum',-10,200,1.1,{t,yaw:0,by:0,smile:-.2,brow:.4,look:[t>e?.4:-.4,.1],talk:0,blink:kedip(t),...POSE.bukaDua(t)});
  PUS.kalenderSobek(c,250,1260+goy(t,2)*6,'TAHUN','1',1.45*Math.max(.01,pop(t,a-.1)),-.04);
  {const q=Math.max(.01,pop(t,e));c.save();c.translate(805,1340+goy(t,2,1)*6);c.scale(q*1.5,q*1.5);for(let i=0;i<6;i++)nota(c,(i%2)*6-3,70-i*20,200,-.03+i%3*.02,100);c.restore()}
  kar(c,540,400,pop(t,-.05),.02,[['ANCAMANNYA',62,C_],[t>e-.15?'DENDA':'KURUNGAN',120,M_]],{w:780});
  kar(c,265,1600,pop(t,b-.15),-.03,[['PALING LAMA',40,C_],['1 TAHUN',74,M_]],{w:400});kar(c,810,1600,pop(t,d-.15),.03,[['PALING BANYAK',40,C_],['Rp200 JUTA',74,M_]],{w:440})},
(c,t)=>{km();const a=w('permen'),b=w('nggak');
  og(c,'ratna',-215,140,1.18,{t,yaw:.3,by:.15,nod:.2,smile:1,brow:.7,look:[.45,.3],talk:0,blink:kedip(t),sendiR:[[106,-372],[150,-392+goy(t,2)*5]],depanR:1,poseR:'buka',cerminR:-1,putarR:-.25,atasR:(c,q)=>{c.save();c.translate(q[0]+22,q[1]-26);c.scale(.9,.9);PUS.permenTiga(c);c.restore()},...POSE.santai(-1)});
  og(c,'dodo',230,20,1.12,{t,yaw:-.3,by:-.15,smile:1.2,brow:1,look:[-.4,-.25],talk:mulut(t,.4),blink:kedip(t+1),...POSE.sorak(t)});
  kar(c,540,400,pop(t,-.05),-.02,[['KALAU KAMU MAU',66,C_],[t>b-.15?'NGGAK MASALAH':'...',104,H_]],{w:860})},
(c,t)=>{km();const a=w('baik-baik'),b=w('kasirnya');
  og(c,'kasir',190,260,1.26,{t,yaw:-.35,by:-.2,smile:.8,brow:.6,look:[-.45,.05],talk:0,blink:kedip(t),...POSE.santai(-1),...POSE.santai(1)});meja65(c,150,130);
  og(c,'upi',-262,10,1.15,{t,yaw:.45,by:.25,smile:1,brow:.8,look:[.5,0],talk:0,blink:kedip(t+1),...POSE.telapak(t,1),...POSE.santai(-1)});
  kar(c,540,400,pop(t,-.05),.02,[['BILANGNYA',66,C_],[t>a-.15?'BAIK-BAIK AJA':'...',108,H_]],{w:840})},
(c,t)=>{km();const a=w('uangnya'),b=w('ya');
  og(c,'kasir',-190,260,1.26,{t,yaw:.35,by:.2,smile:t>a?1:.6,brow:t>a?.9:.6,nod:t>a?.25+goy(t,7)*.12:0,look:[.45,.05],talk:0,blink:kedip(t),...(t>a?{sendiR:[[98,-384],[158,-408]],depanR:1,poseR:'buka',cerminR:-1,putarR:-.25}:POSE.santai(1)),...POSE.santai(-1)});meja65(c);
  {const q=pop(t,a+.1);if(q>.01)di(c,2,-512,250,c=>{c.scale(q,q);KJ.alat.koin(c,0,-22,34)},1)}
  og(c,'upi',262,10,1.15,{t,yaw:-.5,by:-.3,smile:.9,brow:.8,look:[-.55,.05],talk:mulut(t,.9),blink:kedip(t+1),sendiL:[[-104,-366],[-128,-430+goy(t,3)*5]],depanL:1,poseL:'buka',cerminL:1,...POSE.santai(1)});
  PUS.balonUcap(c,540,500,['Mbak, saya minta','uangnya aja, ya.'],790,800,pop(t,.0),72)},
(c,t)=>{km();const a=w('habis'),b=w('genapin');
  og(c,'kasir',235,210,1.2,{t,yaw:-.25,by:-.1,smile:t>b?.8:-.3,sedih:t>b?0:.5,brow:.7,look:[-.45,.35],talk:0,blink:kedip(t),...(t>b?{...POSE.telapak(t,-1),...POSE.santai(1)}:POSE.angkatBahu())});
  meja65(c,-160,130,{toples:0,mesin:0});{const q=Math.max(.01,pop(t,-.1)*(1-ss(t,b-.3,b-.12)));c.save();c.translate(345,1040);c.scale(q*1.12,q*1.12);PUS.laciReceh(c,0);c.restore()}
  if(t>b-.15){const q=pop(t,b-.12);c.save();c.translate(345,1120+goy(t,1.6)*5);c.scale(q,q);PUS.struk(c,'BELANJA',[['Belanja','Rp9.500'],['Permen','Rp500'],['Total','Rp10.000']],0);c.restore()}
  kar(c,540,400,pop(t,-.05)*(1-ss(t,b-.3,b-.15)),-.02,[['KALAU RECEHNYA',66,C_],[t>a-.15?'HABIS?':'...',124,M_]],{w:780});kar(c,540,400,pop(t,b-.12),.02,[['GENAPIN',112,H_],['BELANJANYA',76,C_]],{w:780})},
(c,t)=>{km();const b=w('QRIS');
  og(c,'upi',-235,90,1.18,{t,yaw:.35,by:.15,smile:1,brow:.8,look:[.5,0],talk:0,blink:kedip(t),sendiR:[[110,-376],[150,-430+goy(t,3)*5]],depanR:1,poseR:'genggam',cerminR:-1,bawahR:(c,q)=>{c.save();c.translate(q[0]+8,q[1]-44);c.rotate(.12);PUS.ponsel(c,c=>{el(c,0,-6,24,24,'#5f9a5a');goresan(c,[[-11,-6],[-3,4],[12,-15]],6,'#fffdf8',1);rr(c,-24,34,48,12,4,'#2f7f78')});c.restore()},...POSE.santai(-1)});
  {const q=Math.max(.01,pop(t,-.05));c.save();c.translate(765,1110+goy(t,1.6)*5);c.scale(q,q);c.fillStyle='rgba(40,24,40,.3)';c.fillRect(-186,-236,400,520);rr(c,-200,-250,400,500,18,'#3f8f86','#173a38',6);huruf(c,'BAYAR',0,-168,76,'#fffaf0','#173a38',9);c.save();c.translate(0,26);PUS.polaBayar(c,270);c.restore();rr(c,-34,250,68,250,6,'#dfe6ea','#3a4a48',5);rr(c,-110,486,220,34,10,'#8f9aa2','#3a4a48',5);c.restore()}
  kar(c,540,400,pop(t,-.05),-.02,[['ATAU BAYAR PAKAI',62,C_],[t>b-.15?'QRIS':'...',136,H_]],{w:760})},
(c,t)=>{km();const a=w('tim A'),b=w('tim B');
  og(c,'dodo',-272,190,1.14,{t,yaw:.2,smile:1.2,brow:.8,look:[.1,0],talk:0,blink:kedip(t),...POSE.santai(-1),sendiR:[[100,-366],[60,-318+goy(t,3)*4]],depanR:1,poseR:'buka',cerminR:-1,atasR:(c,q)=>{c.save();c.translate(q[0]-2,q[1]-28);c.scale(.85,.85);PUS.permenTiga(c);c.restore()}});
  og(c,'rio',268,190,1.1,{t,yaw:-.2,by:-.1,smile:1.1,look:[-.1,0],talk:0,blink:kedip(t+1),...POSE.santai(-1),sendiR:[[104,-358],[34,-318+goy(t,3)*4]],depanR:1,poseR:'genggam',cerminR:-1,bawahR:(c,q)=>{c.save();c.translate(q[0]-4,q[1]-6);c.scale(.8,.8);PUS.kipasUang(c,t,2,3);c.restore()}});
  og(c,'upi',0,-10,1.14,{t,sendiL:[[-88,-350],[-104,-300+goy(t,3)*6]],depanL:1,poseL:'buka',cerminL:1,sendiR:[[88,-350],[104,-300-goy(t,3)*6]],depanR:1,poseR:'buka',cerminR:-1,...EKSPRESI.penasaran,lean:0,maju:0,nod:0,smile:.8,look:[t<b?-.3:.3,0],talk:mulut(t,.9),blink:kedip(t+2)});
  kar(c,540,400,pop(t,-.1)*(1-ss(t,a-.2,a-.08)),-.02,[['KAMU TIM APA?',100,C_]],{w:800});lencana(c,240,395,pop(t,a),'A','#c8483a');lencana(c,840,395,pop(t,b),'B','#2f7f78');kar(c,250,555,pop(t,a+.2),-.02,[['TERIMA PERMEN',50,M_]]);kar(c,830,555,pop(t,b+.2),.02,[['MINTA UANG',58,H_]])}];
