const LW=1920,LH=1080,LT={},GB={};
const per=(c,g,x,y,s,p={})=>{c.save();c.translate(x,y);c.scale(s,s);orang(c,g,{t:1,smile:.9,...p});c.restore()};
const pk=(c,n,x,y,s)=>c.drawImage(GB[n],x-500*s,y-560*s,1000*s,1000*s);
const terang=()=>{CAHAYA.x=-.8;CAHAYA.y=-.6;CAHAYA.rim='#ffe9b4';LUKIS=0};
function koinL(c,x,y,r,rot=0,s='Rp'){c.save();c.translate(x,y);c.rotate(rot);el(c,0,0,r,r,lg(c,-r,-r,r,r,[[0,'#ffe36a'],[.5,'#f7b82a'],[1,'#d9861a']]),'#2b1a16',r*.08);el(c,0,0,r*.76,r*.76,'#ffcf45','#b86a12',r*.05);c.font=`800 ${r*.85}px Baloo`;c.textAlign='center';c.fillStyle='#8a4a0c';c.fillText(s,0,r*.3);c.beginPath();c.arc(0,0,r*.88,Math.PI*1.08,Math.PI*1.42);P(c,null,'rgba(255,255,255,.85)',r*.07);c.restore()}
function siang(c,x0=0,x1=LW){c.drawImage(langit([[0,'#2fa7a8'],[.35,'#6fd0cb'],[.62,'#c4eee2'],[1,'#fdf3cf']],0,5),0,-260,LW,1400);
  c.drawImage(awan(760,560,gumpal(380,430,640,430,22,17),AW_SIANG),-60,190,760,520);c.drawImage(awan(760,560,gumpal(380,430,640,430,20,23),AW_SIANG),980,170,820,540)}
function kiosBaris(c,y,h,x0,n,w,sk){const D=[['#f1dcae',['#4f9a8c','#fbf0d6']],['#cfe0cf',['#d2553f','#fbf0d6']],['#ecd0a8',['#e2a53a','#fbf0d6']]],I=['#d95a3c','#e8b23c','#6fa64a','#f0e2c0','#b8563a'];for(let i=0;i<n;i++){const d=D[i%3];kiosL(c,x0+i*sk,y,w,h,{d:d[0],dk:['#fff6de','#c9ac84'],i:I,t:d[1],g:GT})}}
// 1. ramai di kampung: Pak Kantong dan warga
function kampung(c){siang(c);pohonL(c,1660,960,.86,HIJAU,31);c.fillStyle='#4f8a4a';c.fillRect(0,800,LW,300);seed(15);rimbun(c,[...Array(60)].map((_,i)=>[i*34,810-R(90),R(40,70)]),HIJAU,10,.7);kiosBaris(c,868,400,-60,7,300,330);c.fillStyle='#e2cfa9';c.fillRect(0,868,LW,212);c.fillStyle='rgba(120,80,60,.22)';c.fillRect(0,868,LW,12)}
const by=(c,x,y,r)=>{c.save();c.translate(x,y);c.scale(1,.16);c.fillStyle=rg(c,0,0,4,r,[[0,'rgba(60,40,50,.42)'],[.6,'rgba(60,40,50,.3)'],[1,'rgba(60,40,50,0)']]);c.fillRect(-r,-r,2*r,2*r);c.restore()};
LT.kampung=c=>{terang();kampung(c);const S=1.16,Y=1000;for(const x of[505,660,860,1056,1212])by(c,x,x==860?900:Y,x==860?190:130);
  per(c,'jaya',505,Y,S,{yaw:.35,talk:.4,sendiL:[[-104,-364],[-132,-462]],depanL:1,poseL:'buka',cerminL:1});per(c,'mira',1212,Y,S*1.03,{yaw:-.35,sendiR:[[104,-364],[134,-462]],depanR:1,poseR:'buka',cerminR:-1});
  per(c,'ratna',660,Y+6,S*1.02,{yaw:.25,talk:.2});per(c,'wati',1056,Y+4,S*.97,{yaw:-.3});
  pk(c,'tegak',860,606,.7)};
// 2. toska seperti foto profil, benda-benda dari videonya sebagai stiker
const BEND={koin:c=>koinL(c,0,0,62,-.12),nota:c=>nota(c,0,0,190,-.14,50),nota1:c=>nota(c,0,0,190,.12,100),mangkuk:c=>{c.translate(0,42);mangkuk(c,1)},mesin:c=>{c.translate(0,58);mesin(c,0)},kaleng:c=>{c.translate(0,54);c.scale(.62,.62);kalengBiskuit(c)},jagung:c=>{c.translate(0,46);jagung(c,.95,0,.35,1)},jins:c=>{c.scale(.8,.8);c.translate(0,-88);jins(c)},kemeja:c=>{c.translate(0,-58);kemeja(c,'#f2694f','#c9432f','#5a1f1c')},tanya:c=>koinL(c,0,0,58,.12,'?')};
function stk(c,n,x,y,s,ro=0){const g=cv(460,460),z=g.getContext('2d');z.translate(230,230);z.rotate(ro);z.scale(s,s);BEND[n](z);const o=cv(460,460),q=o.getContext('2d');for(let i=0;i<40;i++)q.drawImage(g,9*Math.cos(i/40*TAU),9*Math.sin(i/40*TAU));q.globalCompositeOperation='source-in';q.fillStyle='#fffaf0';q.fillRect(0,0,460,460);const b=cv(460,460),w=b.getContext('2d');w.drawImage(o,0,0);w.globalCompositeOperation='source-in';w.fillStyle='rgba(10,70,66,.35)';w.fillRect(0,0,460,460);c.drawImage(b,x-223,y-216);c.drawImage(o,x-230,y-230);c.drawImage(g,x-230,y-230)}
LT.benda=c=>{terang();c.fillStyle=rg(c,860,480,60,1250,[[0,'#7fe0d2'],[1,'#1fa79c']]);c.fillRect(0,0,LW,LH);c.fillStyle='rgba(255,255,255,.15)';for(let i=0;i<18;i++){const t=i/18*TAU+.1,w=TAU/72;c.beginPath();c.moveTo(860,480);c.lineTo(860+2400*Math.cos(t-w),480+2400*Math.sin(t-w));c.lineTo(860+2400*Math.cos(t+w),480+2400*Math.sin(t+w));c.fill()}
  // dua baris di bagian yang tampil; bagian belakang nama dibiarkan polos
  [['nota1','kaleng','koin','mesin','jagung','kemeja','nota'],['tanya','jins','nota','mangkuk','tanya','kaleng','koin','mesin']].forEach((U,r)=>U.forEach((n,i)=>stk(c,n,r?-40+i*285:130+i*285-(0),r?600:350,1.2,((i*7+r*5)%5-2)*.05)));
  ['mangkuk','nota','jagung','koin','jins','kaleng','tanya','kemeja'].forEach((n,i)=>stk(c,n,-20+i*285,95,1.2,((i*3)%5-2)*.05))};
// 3. siang ke malam: cerita uang di kiri, cerita malam di kanan
function malam(c){c.fillStyle=lg(c,0,0,0,930,[[0,'#17201f'],[.45,'#2c3a38'],[.8,'#5a5a50'],[1,'#8a7a5e']]);c.fillRect(0,0,LW,930);seed(2);kuas(c,0,0,LW,900,['#3a4a46','#141c1b','#4a4c44'],260,340,46,-.04,.14);seed(8);for(let i=0;i<90;i++)el(c,900+R(1020),R(560),R(1,2.8),R(1,2.8),'#f6ecc8');
  c.fillStyle=rg(c,1440,330,60,420,[[0,'rgba(255,232,170,.55)'],[1,'rgba(255,232,170,0)']]);c.fillRect(900,0,1020,900);el(c,1440,330,92,92,'#f8e6b4');el(c,1410,306,17,14,'#e6cf96');el(c,1470,360,24,19,'#e6cf96');el(c,1456,290,10,8,'#e6cf96');
  const G=['#0f1a18','#182623','#22332e','#30443a'];kelapa(c,1840,960,1.15,5,G);kelapa(c,1230,950,.86,9,G);seed(12);rimbun(c,[...Array(50)].map((_,i)=>[880+i*24,900-R(110),R(40,80)]),G,11,.7);
  // rumah kayu tua, satu jendela menyala
  c.fillStyle='#2a221d';c.fillRect(1430,620,330,330);for(let i=0;i<11;i++){c.fillStyle=i%2?'#332a23':'#241d19';c.fillRect(1430+i*30,620,28,330)}B_(c,[[1470,480],[1720,480],[1810,632],[1380,632]],'#1d1714');for(let i=0;i<4;i++){c.fillStyle='rgba(120,100,76,.22)';c.fillRect(1400+i*12-30,512+i*32,390-i*4+20,4)}c.fillStyle=rg(c,1530,740,10,190,[[0,'rgba(255,190,90,.6)'],[1,'rgba(255,190,90,0)']]);c.fillRect(1330,560,420,380);c.fillStyle='#ffc65c';c.fillRect(1494,696,76,92);c.fillStyle='#241a14';c.fillRect(1529,696,6,92);c.fillRect(1494,738,76,6);c.fillStyle='#17110e';c.fillRect(1630,700,80,250);
  c.fillStyle=lg(c,0,930,0,LH,[[0,'#6b6350'],[1,'#3c3a30']]);c.fillRect(0,868,LW,212);seed(6);for(let i=0;i<9;i++){const x=1000+R(900),y=830+R(80);c.save();c.translate(x,y);c.scale(1,.16);c.fillStyle=rg(c,0,0,10,300,[[0,'rgba(226,222,196,.34)'],[1,'rgba(226,222,196,0)']]);c.fillRect(-300,-300,600,600);c.restore()}}
LT.malam=c=>{terang();kampung(c);const g=cv(LW,LH),z=g.getContext('2d');malam(z);z.globalCompositeOperation='destination-in';z.fillStyle=lg(z,850,0,1210,60,[[0,'rgba(0,0,0,0)'],[1,'#000']]);z.fillRect(0,0,LW,LH);c.drawImage(g,0,0);
  for(const x of[505,664,1086])by(c,x,x>1000?966:1000,130);by(c,880,900,190);
  per(c,'jaya',505,1000,1.16,{yaw:.45,talk:.4,sendiL:[[-104,-364],[-132,-462]],depanL:1,poseL:'buka',cerminL:1});per(c,'ratna',664,1006,1.18,{yaw:.3,talk:.2});
  per(c,'nia',1086,966,1.3,{yaw:.6,by:.5,brow:1,smile:.1,talk:.4,look:[.6,-.1]});
  pk(c,'senter',880,606,.7)};
