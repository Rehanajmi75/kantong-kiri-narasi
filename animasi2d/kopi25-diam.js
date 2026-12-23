// Frame diam untuk menguji karakter manusia lukis (orang25b.js) di trotoar kota. Detik memilih adegan:
// 1 penjual menjelaskan (medium, menatap kamera), 2 bersepeda, 3 menuang air panas, 4 pembeli kantoran menerima kopi.
function buildKota(){seed(808);
  ART.langitK=paint(1080,1000,c=>{c.fillStyle=lg(c,0,0,0,1000,[[0,'#6fb2d6'],[.55,'#a9d3e0'],[1,'#f2dfb8']]);c.fillRect(0,0,1080,1000);
    for(let i=0;i<7;i++){const x=R(1080),y=R(120,520);for(let k=0;k<6;k++)el(c,x+R(-120,120),y+R(-20,20),R(60,140),R(26,50),'rgba(255,255,255,.75)')}},{passes:[[24,1.2,8],[12,1,10]]});
  ART.gedung=paint(2400,1100,c=>{const cols=[['#7f9fb2','#5d7f94'],['#9fb3bd','#7a909c'],['#86a7a8','#5e8183'],['#b2b9bf','#8d959c'],['#8896b4','#65739a']];
    for(let i=0;i<11;i++){const x=i*220+R(-30,30),w=R(170,260),h=R(420,1000),cl=cols[i%5];c.fillStyle=lg(c,x,0,x+w,0,[[0,cl[0]],[1,cl[1]]]);c.fillRect(x,1100-h,w,h);
      c.fillStyle='rgba(230,240,250,.35)';for(let y=1100-h+30;y<1080;y+=34)for(let xx=x+14;xx<x+w-20;xx+=26)c.fillRect(xx,y,14,18)}
    c.fillStyle=lg(c,0,600,0,1100,[[0,'rgba(220,230,235,0)'],[1,'rgba(235,225,205,.75)']]);c.fillRect(0,0,2400,1100)},{passes:[[18,1.2,8],[9,1,10]]});
  ART.ruko=paint(3200,900,c=>{const toko=[['FOTOKOPI','#e8d6a8','#c8302c'],['KELONTONG','#d7e2d0','#2e7d4f'],['APOTEK','#f2efe6','#1d6f9a'],['LAUNDRY','#e7d2c4','#7a3e8c'],['BENGKEL','#d9d3c3','#b86a1d'],['WARTEG','#efe2c2','#2f6f3a'],['KANTOR POS','#e6dcc6','#c87d1e'],['SERVIS HP','#dbe3e8','#3a5a9a']];
    for(let i=0;i<8;i++){const x=i*400,[nm,wall,ac]=toko[i];c.fillStyle=wall;c.fillRect(x,0,400,900);c.fillStyle='rgba(0,0,0,.08)';c.fillRect(x+392,0,8,900);
      for(const wx of[x+40,x+220]){c.fillStyle='#5b7f95';c.fillRect(wx,90,140,150);c.fillStyle='rgba(255,255,255,.35)';c.fillRect(wx+10,100,40,130);c.strokeStyle='#4a3a2a';c.lineWidth=8;c.strokeRect(wx,90,140,150)}
      c.fillStyle=ac;c.fillRect(x+20,300,360,80);c.font='800 52px Baloo';c.fillStyle='#fff8e8';c.textAlign='center';c.fillText(nm,x+200,356);
      for(let k=0;k<9;k++){c.fillStyle=k%2?'#f4efe2':ac;c.beginPath();c.moveTo(x+k*44.4,400);c.lineTo(x+(k+1)*44.4,400);c.lineTo(x+(k+1)*44.4-6,470);c.lineTo(x+k*44.4+6,470);c.fill()}
      c.fillStyle='#6d6a66';c.fillRect(x+40,500,320,400);c.fillStyle='rgba(255,255,255,.12)';for(let y=510;y<700;y+=16)c.fillRect(x+40,y,320,4);c.fillStyle='#3a2e26';c.fillRect(x+40,700,320,200);
      c.fillStyle='rgba(255,220,150,.35)';c.fillRect(x+60,720,280,180)}},{passes:[[16,1.2,8],[8,1,10]]});
  const pv=paint(512,512,c=>{c.fillStyle='#b9b2a6';c.fillRect(0,0,512,512);for(let y=0;y<512;y+=64)for(let x=0;x<512;x+=128){const o=(y/64)%2?64:0;c.fillStyle=['#c9c1b2','#a9a195','#bdb3a2','#c2a68f'][((x+y)/64|0)%4];rr(c,(x+o)%512+3,y+3,122,58,6,c.fillStyle);if((x+o)%512>384)rr(c,(x+o)%512-509,y+3,122,58,6,c.fillStyle)}},{passes:[[10,1.2,10],[5,1,12]]});tile('paving',pv,220);
  ART.pohon=paint(900,1300,c=>{c.fillStyle='#6b4a32';c.beginPath();c.moveTo(430,1300);c.quadraticCurveTo(420,900,450,700);c.lineTo(490,700);c.quadraticCurveTo(500,950,500,1300);c.fill();
    for(let i=0;i<60;i++){const a=R(TAU),r=R(0,330);el(c,450+Math.cos(a)*r*1.2,420+Math.sin(a)*r*.75,R(60,110),R(40,80),['#3f7a3c','#5b9a45','#2f5f33','#79b05a'][i%4])}},{passes:[[18,1.4,14],[9,1,16]]});
  for(const k of['langitK','gedung','ruko','pohon'])mips(k,ART[k],4)}
init25=async function(){await init0g();WT=[{a:0,b:1,w:[]}];buildWorld();const s0=ART.sky;MIP.sky25=[s0];mips('sky25',s0,3);buildG();buildKota();buildOrang();CAPG=[];return 1};
function latarKota(c,t){c.drawImage(MIP.langitK[0],0,0,W,CAM.hz+40);
  quad3(c,MIP.gedung[0],-5200,6000,5200,6000,0,-2400,48);
  plane(c,'paving',0,0,4000);
  quad3(c,MIP.ruko[0],-2400,900,2400,900,0,-1350,64);
  // tepi trotoar dan bayangan kaki toko
  {const a=P3(-2400,0,880),b=P3(2400,0,880);c.save();c.globalAlpha=.25;c.fillStyle='#3a2e26';c.fillRect(0,a[1]-4,W,10*a[2]);c.restore()}
  for(const[x,z]of[[-900,700],[1300,760]])spr(c,'pohon',x,0,z,1.45,.5,1)}
function gelasKopi(c,h,s=1){c.save();c.translate(h[0],h[1]);c.scale(s,s);poly(c,[[-22,-6],[22,-6],[17,-62],[-17,-62]],'rgba(240,246,250,.92)',INK,3);el(c,0,-58,16,5,'#6b3e22');for(let i=0;i<3;i++){c.globalAlpha=.35;pth(c,`M${-8+i*8} -70 q8 -16 0 -32`,null,'#fffaf0',4)}c.restore()}
function termosTangan(c,h){c.save();c.translate(h[0],h[1]);c.rotate(-.9);rr(c,-26,-100,52,110,10,'#c8302c',INK,4);rr(c,-18,-114,36,18,5,'#efe4c8',INK,3);rr(c,-26,-60,52,10,3,'#f3d24a');
  c.globalAlpha=.75;pth(c,'M24 -108 Q60 -120 70 -60',null,'rgba(210,150,80,.9)',7);c.restore()}
frame=function(t){const c=cx;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.filter='none';CAM.f=1300;OX=0;
  const sc=Math.max(1,Math.min(4,Math.round(t)));const bl=0;
  if(sc==1){orbit(-60,0,600,.02);CAM.y=-380;CAM.hz=760;CAM.focus=600;CAM.ap=7;latarKota(c,t);
    bayang(c,-330,140,300);sepeda(c,-330,140,1,t,{crank:0,ayun:.05,standar:1});
    bayang(c,40,0,110);orang2(c,'penjual',40,0,{view:'depan',talk:.55,smile:.8,brow:.6,look:[0,0],yaw:-.05,handA:[-200,-330],poseA:'tunjuk',handB:[122,-240],poseB:'buka'},t)}
  else if(sc==2){orbit(40,0,880,.05);CAM.y=-400;CAM.hz=860;CAM.focus=880;CAM.ap=7;latarKota(c,t);const th=-t*6.5;
    bayang(c,0,0,300);orang2(c,'penjual',0,10,{mode:'sepeda',f:-1,crank:th,talk:0,smile:.8,brow:.4,look:[-.4,0]},t,'belakang');sepeda(c,0,0,-1,t,{crank:th,ayun:.14,lari:1,roll:t*3});orang2(c,'penjual',0,10,{mode:'sepeda',f:-1,crank:th,talk:0,smile:.8,brow:.4,look:[-.4,0]},t,'depan')}
  else if(sc==3){orbit(80,0,700,.04);CAM.y=-390;CAM.hz=760;CAM.focus=700;CAM.ap=7;latarKota(c,t);
    bayang(c,-420,200,300);sepeda(c,-420,200,1,t,{crank:0,ayun:.05,standar:1});
    bayang(c,330,-20,110);orang2(c,'kantor',300,-20,{view:'depan',talk:0,smile:.9,brow:.5,look:[-.7,.1],yaw:-.25,handA:[-136,-246],poseA:'buka',handB:[140,-240]},t);
    bayang(c,-90,40,110);orang2(c,'penjual',-90,40,{view:'depan',talk:.2,smile:.9,brow:.5,look:[.4,.6],yaw:.2,tilt:.06,handA:[-40,-330],poseA:'genggam',handB:[120,-290],poseB:'genggam',
      pegang:(cc,o)=>{const sh=[o.sh[0]-102,o.sh[1]+44],sh2=[o.sh[0]+102,o.sh[1]+44],[,h1]=ik(sh,[-40,-330],104,98,-1),[,h2]=ik(sh2,[120,-290],104,98,1);termosTangan(cc,h1);gelasKopi(cc,[h2[0]+6,h2[1]+20])}},t)}
  else{orbit(60,0,680,-.03);CAM.y=-390;CAM.hz=760;CAM.focus=680;CAM.ap=7;latarKota(c,t);
    bayang(c,-260,60,110);orang2(c,'penjual',-250,80,{view:'depan',talk:.1,smile:1,brow:.7,look:[.6,0],yaw:.25,handA:[-136,-246],handB:[130,-330],poseB:'buka'},t);
    bayang(c,200,-40,110);orang2(c,'kantor',170,-40,{view:'depan',talk:.6,smile:1,brow:.8,look:[0,0],yaw:-.1,handA:[-70,-300],poseA:'genggam',handB:[140,-240],
      pegang:(cc,o)=>{const sh=[o.sh[0]-102,o.sh[1]+44],[,h1]=ik(sh,[-70,-300],104,98,-1);gelasKopi(cc,[h1[0]+4,h1[1]+18])}},t);
    orang2(c,'ojol',700,620,{mode:'jalan',f:-1,phase:t*9,talk:0,smile:.6,look:[-.4,0]},t)}
  const b=bloom.getContext('2d');b.globalCompositeOperation='copy';b.filter='blur(7px) contrast(1.3) brightness(.86)';b.drawImage(C,0,0,270,480);b.filter='none';
  c.save();c.globalCompositeOperation='screen';c.globalAlpha=.18;c.drawImage(bloom,0,0,W,H);c.restore();c.drawImage(vig,0,0,W,H);
  c.save();c.globalCompositeOperation='overlay';c.globalAlpha=.13;const g=(t*12)|0;c.drawImage(grain[g%3],-((g*97)%200),-((g*61)%200));c.restore()};
