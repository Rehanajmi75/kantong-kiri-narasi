// ===== Short Kantong Kiri: untung starling kopi keliling, gaya 2.5D, tanpa Pak Kantong (naskah D03, disetujui 23 Des) =====
// Dimuat sesudah gorengan25.js, orang25.js (sepeda), orang25b.js (manusia lukis) dan kopi25-diam.js (latar kota, gelas, termos).
// Waktu tiap kata dari Whisper di waktu_kopi_full.json. Satu kalimat = satu adegan, aksi besar tiap 2-4 detik.
let KDUR=56;
init25=async function(){await init0g();WT=await(await fetch('waktu_kopi_full.json')).json();KDUR=WT[WT.length-1].b+1.3;buildWorld();const s0=ART.sky;MIP.sky25=[s0];mips('sky25',s0,3);
  buildG();buildKota();buildOrang();KEY.clear();for(const w of['tiga','juta','starling','untung','ramai','listrik','separuh','malam','lima','belas','hari'])KEY.add(w);buildCaps();return 1};
const NS=()=>WT.length;
// waktu kata; kalau Whisper menulisnya lain, pakai posisi relatif di kalimat
function WK(i,w,fr=.5,k=0){i=Math.min(i,WT.length-1);let n=0;for(const x of WT[i].w){if((x[3]||x[0]).toLowerCase().replace(/[^a-z0-9]/g,'').startsWith(w)){if(n==k)return x[1];n++}}return mix(WT[i].a,WT[i].b,fr)}
const SA_=i=>i<=0?0:WT[Math.min(i,WT.length-1)].a-.12;
const blinkK=(t,o=0)=>{for(let b=.7+o;b<80;b+=2.9+((b*5)%1.1)){const x=Math.abs(t-b);if(x<.08)return 1-x/.08}return 0};
// pil teks (label dunia) dan angka besar
function pil(c,txt,x,y,t,a,b,col='#d8403a',sz=60,fg='#fffaf0'){if(t<a||t>b)return;const p=back(t,a,a+.35,2.2),al=lin(t,a,a+.08)*(1-lin(t,b-.2,b));c.save();c.globalAlpha=al;c.translate(x,y);c.scale(p,p);c.font=`800 ${sz}px Baloo`;c.textAlign='center';c.textBaseline='middle';
  const w=c.measureText(txt).width+56,h=sz*1.35;rr(c,-w/2,-h/2+6,w,h,h/2,'rgba(30,14,10,.28)');rr(c,-w/2,-h/2,w,h,h/2,col,INK,6);c.fillStyle=fg;c.fillText(txt,0,4);c.restore()}
function angka(c,txt,x,y,t,a,b,sz=130,col='#f6c945'){if(t<a||t>b)return;const p=back(t,a,a+.4,2.6),al=lin(t,a,a+.08)*(1-lin(t,b-.2,b));c.save();c.globalAlpha=al;c.translate(x,y);c.scale(p,p);c.rotate(-.03);
  c.font=`800 ${sz}px Baloo`;c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';c.lineWidth=sz*.2;c.strokeStyle=INK;c.strokeText(txt,0,8);c.fillStyle='rgba(30,14,10,.3)';c.fillText(txt,6,14);c.strokeText(txt,0,0);c.fillStyle=col;c.fillText(txt,0,0);c.restore()}
function coret(c,x,y,w,t,a){if(t<a)return;const k=ss(t,a,a+.3);c.save();c.strokeStyle='#c8302c';c.lineWidth=14;c.lineCap='round';c.beginPath();c.moveTo(x-w/2,y+16);c.lineTo(x-w/2+w*k,y-16);c.stroke();c.restore()}
function panah(c,x,y,t,a,turun=1){if(t<a)return;const k=back(t,a,a+.4,2),d=turun?1:-1;c.save();c.translate(x,y+d*30*ss(t,a,a+.6));c.scale(k,k);c.fillStyle=turun?'#d8403a':'#3fa25a';c.strokeStyle=INK;c.lineWidth=6;
  c.beginPath();c.moveTo(-34,-70*d);c.lineTo(34,-70*d);c.lineTo(34,0);c.lineTo(70,0);c.lineTo(0,70*d);c.lineTo(-70,0);c.lineTo(-34,0);c.closePath();c.fill();c.stroke();c.restore()}
function uangTangan(c,h,n=4){c.save();c.translate(h[0],h[1]);for(let i=0;i<n;i++){c.save();c.rotate(-.5+i*.22);rr(c,-14,-96,60,96,6,['#4c8fc9','#d8574a','#4c8fc9','#e2a23c','#d8574a'][i%5],INK,3);c.fillStyle='rgba(255,255,255,.5)';c.fillRect(-4,-80,40,8);c.restore()}c.restore()}
// kamera dengan dorongan halus di awal adegan (pengganti potongan kasar)
function kam(x,z,d,ang,y,hz,u){d*=1.12;const k=1+.06*(1-ss(u,0,.45));orbit(x,z,d*k,ang+Math.sin(u*.35)*.006);CAM.y=y;CAM.hz=hz+190;CAM.focus=d;CAM.ap=7}
function malam(c,d){if(d<=0)return;c.save();c.fillStyle=`rgba(14,18,44,${.62*d})`;c.fillRect(0,0,W,H);c.globalCompositeOperation='lighter';c.fillStyle=rg(c,700,1000,40,900,[[0,`rgba(255,210,140,${.22*d})`],[1,'rgba(255,200,120,0)']]);c.fillRect(0,0,W,H);c.restore()}
const ph=(G)=>({});
// penjual tampak depan di samping sepeda terparkir (sepeda di kiri layar)
function penjualDepan(c,t,m,p,X=40,Z=0,bike=true){if(bike){bayang(c,-330,140,300);sepeda(c,-330,140,1,t,{crank:0,ayun:.05,standar:1})}
  bayang(c,X,Z,110);orang2(c,'penjual',X,Z,Object.assign({view:'depan',talk:m*.9,smile:.8,brow:.5,blink:blinkK(t),look:[0,0],yaw:-.05,handA:[-136,-246],handB:[140,-240]},p),t)}
function kayuh(c,t,key,bx,Z,f,sp,o={}){const th=-t*6.5*sp*f*-1;const p=Object.assign({mode:'sepeda',f,crank:th,talk:0,smile:.8,brow:.4,blink:blinkK(t,Z*.01),look:[f*.3,0]},o.p||{});bayang(c,bx,Z,300);
  orang2(c,key,bx,Z+10,p,t,'belakang');sepeda(c,bx,Z,f,t,Object.assign({crank:th,ayun:.12+sp*.04,lari:sp,roll:-bx/118},o.s||{}));orang2(c,key,bx,Z+10,p,t,'depan')}
frame=function(t){const c=cx;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.filter='none';CAM.f=1300;OX=0;
  const m=env(t);let i=0;for(let k=0;k<NS();k++)if(t>=SA_(k))i=k;const u=t-SA_(i);const ov=[];// ov: lapisan teks digambar paling akhir
  const L=(fn)=>ov.push(fn);
  if(i==0){// HOOK: tiga juta rupiah. Penjual di samping sepeda starling, angka besar di bawah
    kam(-60,0,620,.02,-380,760,u);latarKota(c,t);penjualDepan(c,t,m,{poseA:'tunjuk',handA:[-210,-320],smile:.9,brow:.7},40,0);
    L(()=>{angka(c,'Rp3 JUTA',540,1460,t,.05,SA_(1)+.6,150)})}
  else if(i==1){// modal sepeda kopi keliling alias starling: kamera bergeser ke sepeda, renteng bergoyang
    kam(mix(-60,-260,ss(u,0,2.4)),0,mix(640,760,ss(u,0,2.4)),.06,-400,780,u);latarKota(c,t);
    penjualDepan(c,t,m,{poseA:'buka',handA:[-190,-300],look:[-.4,.3],yaw:-.2,smile:.9},40,0);
    const ts=WK(1,'starling',.75);L(()=>{pil(c,'MODAL SEPEDA',360,1330,t,SA_(1)+.1,ts,'#3a6fa8');angka(c,'STARLING',420,1330,t,ts,KDUR,120,'#f6c945')})}
  else if(i==2){// awal jualan dapat 500-600 ribu sehari: bersepeda di trotoar kota
    const bx=-u*260;kam(bx+40,0,900,.05,-410,860,u);latarKota(c,t);kayuh(c,t,'penjual',bx,0,-1,1);
    const tl=WK(2,'lima',.6);L(()=>{pil(c,'AWAL JUALAN',540,1480,t,SA_(2)+.1,tl,'#3a6fa8');angka(c,'Rp500-600 RB',540,1480,t,tl,KDUR,118);pil(c,'SEHARI',540,1640,t,WK(2,'sehari',.9),KDUR,'#2e7d4f',56)})}
  else if(i==3){// itu uang masuk, belum untung
    kam(-40,0,600,.02,-380,760,u);latarKota(c,t);const tb=WK(3,'belum',.6);
    penjualDepan(c,t,m,{poseB:'tunjuk',handB:[140,-400],poseA:'buka',brow:t>tb?.2:.6,smile:t>tb?.1:.7,tilt:t>tb?Math.sin(t*7)*.04:0},40,0,false);
    L(()=>{pil(c,'UANG MASUK',540,1330,t,SA_(3)+.05,KDUR,'#2e7d4f',64);pil(c,'BELUM UNTUNG',540,1500,t,tb,KDUR,'#d8403a',64)})}
  else if(i==4){// belanja harian: kopi, gelas, es, air panas = 300 ribu
    kam(-80,0,640,.03,-390,770,u);latarKota(c,t);
    penjualDepan(c,t,m,{poseA:'genggam',handA:[-60,-330],poseB:'buka',look:[-.3,.4],brow:.6,
      pegang:(cc,o)=>{const sh=[o.sh[0]-102,o.sh[1]+44],[,h1]=ik(sh,[-60,-330],104,98,-1);termosTangan(cc,h1)}},60,0);
    const it=[['KOPI',WK(4,'kopi',.2),'#7a3e1d'],['GELAS',WK(4,'gelas',.35),'#3a6fa8'],['ES',WK(4,'es',.5),'#3a8fc0'],['AIR PANAS',WK(4,'air',.62),'#c8302c']];
    L(()=>{it.forEach(([n,a,cl],k)=>pil(c,n,[300,780,300,780][k],[1300,1300,1450,1450][k],t,a,KDUR,cl,54));angka(c,'-Rp300 RB',540,1640,t,WK(4,'tiga',.85),KDUR,110,'#ff8a7a')})}
  else if(i==5){// sisa 200-300 ribu: penjual menghitung uang
    kam(-40,0,580,.02,-380,760,u);latarKota(c,t);
    penjualDepan(c,t,m,{poseA:'genggam',handA:[-50,-300],poseB:'buka',handB:[110,-250],look:[.1,.5],smile:.9,brow:.6,
      pegang:(cc,o)=>{const sh=[o.sh[0]-102,o.sh[1]+44],[,h1]=ik(sh,[-50,-300],104,98,-1);uangTangan(cc,h1,3+((t*3)|0)%3)}},40,0,false);
    L(()=>{pil(c,'SISA',540,1330,t,SA_(5)+.1,KDUR,'#2e7d4f',60);angka(c,'Rp200-300 RB',540,1480,t,WK(5,'dua',.55),KDUR,112)})}
  else if(i==6){// waktu ramai: antre pembeli, penjual menuang kopi
    kam(80,0,760,.04,-390,770,u);latarKota(c,t);bayang(c,-430,240,300);sepeda(c,-430,240,1,t,{crank:0,ayun:.05,standar:1});
    const kk=ss(u,.2,1.2);bayang(c,mix(900,330,kk),-20,110);orang2(c,'kantor',mix(900,330,kk),-20,{mode:kk<1?'jalan':undefined,f:-1,phase:t*9,view:kk<1?'samping':'depan',talk:0,smile:.9,brow:.5,blink:blinkK(t,1),look:[-.7,.1],yaw:-.25,poseA:'buka',handA:[-136,-246],handB:[140,-240]},t);
    bayang(c,560,-140,110);orang2(c,'ojol',560,-140,{view:'depan',talk:0,smile:.7,brow:.4,blink:blinkK(t,2),look:[-.6,0],yaw:-.3,handA:[-136,-246],handB:[140,-240]},t);
    bayang(c,-90,40,110);orang2(c,'penjual',-90,40,{view:'depan',talk:m*.5,smile:1,brow:.6,blink:blinkK(t),look:[.5,.5],yaw:.2,tilt:.05,handA:[-40,-330],poseA:'genggam',handB:[120,-290],poseB:'genggam',
      pegang:(cc,o)=>{const sh=[o.sh[0]-102,o.sh[1]+44],sh2=[o.sh[0]+102,o.sh[1]+44],[,h1]=ik(sh,[-40,-330],104,98,-1),[,h2]=ik(sh2,[120,-290],104,98,1);termosTangan(cc,h1);gelasKopi(cc,[h2[0]+6,h2[1]+20])}},t);
    L(()=>{pil(c,'WAKTU RAMAI',540,1420,t,SA_(6)+.1,KDUR,'#e07a1f',60);angka(c,'Rp1-1,5 JUTA',540,1580,t,WK(6,'satu',.6),KDUR,116)})}
  else if(i==7){// saingan baru: kopi susu sepeda listrik lewat, penjual menoleh kaget
    kam(0,0,760,.04,-400,800,u);latarKota(c,t);bayang(c,-430,240,300);sepeda(c,-430,240,1,t,{crank:0,ayun:.05,standar:1});
    const ex=mix(1300,250,ss(u,0,2.2));
    penjualDepan(c,t,m,{yaw:.35,look:[.8,0],brow:1,smile:-.2,talk:.6,tilt:.04,poseA:'buka',handA:[-140,-330],poseB:'buka',handB:[150,-330]},-160,-40,false);
    kayuh(c,t,'barista',ex,220,-1,ss(u,0,2.2)<1?1:.2,{s:{listrik:1}});
    L(()=>{pil(c,'SAINGAN BARU',540,1340,t,SA_(7)+.1,KDUR,'#d8403a',60);pil(c,'SEPEDA LISTRIK',540,1500,t,WK(7,'listrik',.85),KDUR,'#2e7d4f',64)})}
  else if(i==8){// pendapatan turun separuh
    kam(-40,0,560,.02,-380,760,u);latarKota(c,t);
    penjualDepan(c,t,m,{smile:-.6,brow:.05,look:[.1,.6],nod:2,tilt:-.05,poseA:'buka',poseB:'buka'},40,0,false);
    const ts=WK(8,'separuh',.8);L(()=>{pil(c,'PENDAPATAN',540,1330,t,SA_(8)+.1,KDUR,'#7a3e8c',58);angka(c,'TURUN 50%',500,1490,t,WK(8,'turun',.5),KDUR,118,'#ff8a7a');panah(c,890,1480,t,ts,1)})}
  else if(i==9){// keliling pagi sampai malam
    const bx=-u*300;kam(bx+30,0,920,.05,-410,860,u);latarKota(c,t);kayuh(c,t,'penjual',bx,0,-1,1);const tm=WK(9,'malam',.9),tp=WK(9,'pagi',.75);
    malam(c,ss(t,tp+.2,tm+.3));
    L(()=>{pil(c,'RENTENG KOPI',300,1360,t,WK(9,'renteng',.2),KDUR,'#7a3e1d',52);pil(c,'TERMOS',780,1360,t,WK(9,'termos',.35),KDUR,'#c8302c',52);pil(c,'ES BATU',540,1500,t,WK(9,'es',.5),KDUR,'#3a8fc0',52);
      pil(c,t<tm?'PAGI':'MALAM',540,1660,t,tp,KDUR,t<tm?'#e0a31f':'#2d3a7a',60)})}
  else if(i==10){// balik modal: 200 ribu x 15 hari = 3 juta
    kam(-60,0,600,.02,-380,760,u);latarKota(c,t);penjualDepan(c,t,m,{smile:1,brow:.8,poseA:'tunjuk',handA:[-210,-320],poseB:'buka'},40,0);
    const t15=WK(10,'lima',.7),d=Math.max(1,Math.min(15,Math.round(1+14*ss(t,t15-.2,t15+1.4))));
    L(()=>{pil(c,'Rp200 RB x',540,1300,t,SA_(10)+.1,KDUR,'#2e7d4f',60);angka(c,d+' HARI',540,1460,t,t15-.2,KDUR,128);pil(c,'BALIK MODAL Rp3 JUTA',540,1640,t,t15+1.3,KDUR,'#3a6fa8',54)})}
  else if(i==11){// tim A starling atau tim B sepeda listrik: dua sisi
    kam(0,0,980,.04,-400,820,u);latarKota(c,t);
    bayang(c,-500,60,300);sepeda(c,-500,60,1,t,{crank:0,ayun:.06,standar:1});bayang(c,-230,0,110);orang2(c,'penjual',-230,0,{view:'depan',talk:0,smile:.9,brow:.6,blink:blinkK(t),look:[.1,0],yaw:-.1,poseB:'buka',handB:[150,-330]},t);
    bayang(c,560,60,300);sepeda(c,560,60,-1,t,{crank:0,ayun:.06,standar:1,listrik:1});bayang(c,290,0,110);orang2(c,'barista',290,0,{view:'depan',talk:0,smile:.9,brow:.6,blink:blinkK(t,1),look:[-.1,0],yaw:.1,poseA:'buka',handA:[-150,-330]},t);
    const tb=WK(11,'b',.55);L(()=>{pil(c,'A  KOPI SACHET',290,1480,t,WK(11,'a',.15),KDUR,'#c8302c',48);pil(c,'B  KOPI SUSU',800,1620,t,tb,KDUR,'#2e7d4f',48)})}
  else{// jawab di komen, follow
    kam(-40,0,600,.02,-380,760,u);latarKota(c,t);penjualDepan(c,t,m,{smile:1,brow:.8,poseB:'buka',handB:[150,-420+Math.sin(t*9)*40],poseA:'buka'},40,0);
    L(()=>{pil(c,'JAWAB DI KOMEN',540,1450,t,SA_(Math.min(12,NS()-1))+.05,KDUR,'#e07a1f',60)})}
  // latar depan, cahaya, label, caption
  const b=bloom.getContext('2d');b.globalCompositeOperation='copy';b.filter='blur(7px) contrast(1.3) brightness(.86)';b.drawImage(C,0,0,270,480);b.filter='none';
  c.save();c.globalCompositeOperation='screen';c.globalAlpha=.18;c.drawImage(bloom,0,0,W,H);c.restore();c.drawImage(vig,0,0,W,H);
  for(const fn of ov)fn();capG(c,t);
  if(t<.12){c.fillStyle=`rgba(0,0,0,${1-t/.12})`;c.fillRect(0,0,W,H)}
  if(t>KDUR-.35){c.fillStyle=`rgba(0,0,0,${lin(t,KDUR-.35,KDUR)})`;c.fillRect(0,0,W,H)}
  c.save();c.globalCompositeOperation='overlay';c.globalAlpha=.13;const g=(t*12)|0;c.drawImage(grain[g%3],-((g*97)%200),-((g*61)%200));c.restore()};
