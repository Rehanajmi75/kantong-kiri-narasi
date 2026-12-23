// ===== Sampel Short Kantong Kiri: untung starling kopi keliling, gaya 2.5D, tanpa Pak Kantong =====
// Dimuat sesudah gorengan25.js (latar, langit, caption) dan orang25.js (manusia bersendi, sepeda).
// Waktu kata dari Whisper di waktu_kopi.json. Hanya potongan tengah naskah D03 (kalimat renteng sampai malam), lalu pembeli datang.
let KDUR=10;
init25=async function(){await init0g();WT=await(await fetch('waktu_kopi.json')).json();KDUR=WT[WT.length-1].b+1.3;buildWorld();const s0=ART.sky;MIP.sky25=[s0];mips('sky25',s0,3);
  seed(12);mips('fgsharp',paint(900,1100,c=>{for(let i=0;i<8;i++)leaf(c,60,1090,R(600,1000),-1.65+i*.19,R(.4,1),R(60,90),['#2f5a35','#457a3c','#264a30','#5b8a45'][i%4],'#a9c066')},{passes:[[18,1.4,14],[8,1,16]]}));
  buildG();KEY.clear();for(const w of['sepeda','renteng','kopi','termos','panas','es','batu','pagi','malam','ramai','juta','setengah'])KEY.add(w);buildCaps();return 1};
const kd=(i,w,k=0)=>WD(i,w,k);
const blinkK=(t,o=0)=>{for(let b=.7+o;b<40;b+=2.9+((b*5)%1.1)){const x=Math.abs(t-b);if(x<.08)return 1-x/.08}return 0};
// teks label yang muncul di dunia (pil merah) dan uang
function pil(c,txt,x,y,t,a,b,col='#d8403a',sz=60){if(t<a||t>b)return;const p=back(t,a,a+.35,2.2),al=lin(t,a,a+.08)*(1-lin(t,b-.2,b));c.save();c.globalAlpha=al;c.translate(x,y);c.scale(p,p);c.font=`800 ${sz}px Baloo`;c.textAlign='center';c.textBaseline='middle';
  const w=c.measureText(txt).width+56,h=sz*1.35;rr(c,-w/2,-h/2+5,w,h,h/2,'rgba(30,14,10,.25)');rr(c,-w/2,-h/2,w,h,h/2,col,INK,6);c.fillStyle='#fffaf0';c.fillText(txt,0,4);c.restore()}
function rupiah(v){return'Rp'+Math.round(v).toString().replace(/\B(?=(\d{3})+(?!\d))/g,'.')}
// keadaan per waktu
function sk(t){const o={};const kel=kd(0,'keliling'),mal=kd(0,'malam');
  o.sore=ss(t,kel,kel+.9)*(1-ss(t,mal-.2,mal+.6));o.night=ss(t,mal-.4,mal+.5);o.lamp=ss(t,mal+.1,mal+.4);return o}
let ROLL=0,LASTT=0;
frame=function(t){const c=cx;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.filter='none';CAM.f=1300;
  const s=sk(t),m=env(t);OX=0;
  const tRenteng=kd(0,'renteng'),tTermos=kd(0,'termos'),tEs=kd(0,'es'),tKel=kd(0,'keliling'),tMal=kd(0,'malam'),tRamai=kd(0,'malam')+.2,tUang=tRamai+1.0,tJuta=1e9;
  // posisi sepeda: datang dari kanan, berhenti, berangkat lagi (lintas waktu), parkir malam
  let bx,speed;const stop=tRenteng-.35;
  if(t<stop){const u=ss(t,0,stop);bx=mix(760,60,u);speed=1-ss(t,stop-.6,stop)}
  else if(t<tKel){bx=60;speed=0}
  else if(t<tRamai-.4){const u=lin(t,tKel,tRamai-.4);bx=60-u*900;speed=1}
  else{bx=-60;speed=0}
  const night=t>=tRamai-.4;if(night&&t<tRamai+.6){bx=mix(420,-60,ss(t,tRamai-.4,tRamai+.6));speed=1-ss(t,tRamai,tRamai+.6)}
  const dt=Math.max(0,t-LASTT);LASTT=t;
  const crank=-(t*6.5)*(speed>0?1:0)-ss(t,0,stop)*14,roll=-bx/118;
  // kamera
  let cx0=bx+20,cz=-40,dist=1150,ang=.1,ey=-560,hz=880;
  if(t>=tRenteng-.4&&t<tTermos-.2){const k=ss(t,tRenteng-.4,tRenteng+.3);cx0=mix(bx+20,bx+90,k);dist=mix(1150,1050,k);ang=mix(.1,.16,k);ey=mix(-560,-700,k)}
  else if(t>=tTermos-.2&&t<tKel){const k=ss(t,tTermos-.2,tTermos+.3);cx0=mix(bx+90,bx+300,k);dist=mix(1050,1000,k);ang=mix(.16,-.04,k);ey=-700}
  else if(t>=tKel&&t<tRamai-.4){cx0=bx-20;dist=1250;ang=.05;ey=-560}
  else if(night){cx0=bx+470;dist=mix(1500,1300,ss(t,tRamai,tRamai+1));ang=.12;ey=-660}
  orbit(cx0,cz,dist,ang+Math.sin(t*.4)*.01);CAM.y=ey;CAM.hz=hz;CAM.focus=dist;CAM.ap=9;
  // latar: langit dan kampung, dengan waktu berjalan pagi -> malam
  skyG(c,t,s.sore,0);bgG(c,t,-200);
  if(t>=tKel&&t<tRamai){// matahari melintas
    const u=lin(t,tKel,tMal),sx=mix(980,80,u),sy=mix(260,700,u)+Math.sin(u*Math.PI)*-160;c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,sx,sy,10,220,[[0,'rgba(255,240,190,.9)'],[.3,'rgba(255,200,120,.35)'],[1,'rgba(255,180,90,0)']]);c.fillRect(0,0,W,H);c.restore()}
  // tiang lampu jalan (malam)
  const LX=120,LZ=380;{const a=P3(LX,0,LZ),b=P3(LX,-980,LZ);poly(c,[[a[0],a[1]],[b[0],b[1]]],null,INK,16*a[2],0);poly(c,[[a[0],a[1]],[b[0],b[1]]],null,'#5b636a',9*a[2],0);
    const h=P3(LX+70,-960,LZ);poly(c,[[b[0],b[1]],[h[0],h[1]]],null,'#5b636a',9*a[2],0);el(c,h[0],h[1]+10*a[2],30*a[2],16*a[2],s.lamp>.5?'#fff3c0':'#cfd5d8',INK,4*a[2])}
  // pembeli (malam): dua orang datang ke gerobak sepeda
  const buyers=[];
  if(night){const a1=tRamai-.3,a2=tRamai;
    buyers.push({G:ORANG_GAYA.pemuda,X:mix(1500,bx+760,ss(t,a1,a1+1.0)),Z:20,walk:t<a1+1.0,f:-1,ph:(t-a1)*9});
    buyers.push({G:ORANG_GAYA.ibu,X:mix(1700,bx+1000,ss(t,a2,a2+1.1)),Z:230,walk:t<a2+1.1,f:-1,ph:(t-a2)*9+1})}
  for(const b of buyers.filter(b=>b.Z>100)){bayang(c,b.X,b.Z);orang(c,b.G,b.X,b.Z,{mode:b.walk?'jalan':'diri',phase:b.ph,f:b.f,talk:0,smile:.8,blink:blinkK(t,b.Z),look:[-.5,0],celanaPanjang:1,lenganPanjang:1},t)}
  // sepeda dan penjual
  const Z0=0,f=-1;bayang(c,bx,Z0,300);
  const seated=!(night&&t>tRamai+.6)&&!(t>=stop&&t<tKel);
  // pose penjual
  const p={mode:'sepeda',crank:-crank*f,f,lean:20,talk:m*.9,smile:.7,blink:blinkK(t),look:[f*.2,0],brow:.3};
  // berhenti: kaki turun ke tanah, satu tangan ke renteng/termos/es
  if(!seated){p.mode='diri';p.f=f;p.lean=8;
    const B=SEPEDA;const toBike=(x,y)=>[x*f-430,y];
    if(t<tTermos-.1){p.handA=toBike(B.bar[0]-10,B.bar[1]+120);p.look=[f*.6,.6];p.brow=.5}
    else if(t<tEs-.1){p.handA=toBike(B.rw[0]+40,B.rw[1]-260);p.look=[-f*.8,.2];p.brow=.6}
    else if(t<tKel){p.handA=toBike(B.rw[0]+170,B.rw[1]-230);p.look=[-f*.6,.4];p.brow=.8}
    if(night){// tuang air panas ke gelas lalu serahkan
      const k=ss(t,tUang-.6,tUang);p.f=1;p.handA=[mix(110,240,k),mix(-330,-360,k)];p.handB=[50,-300];p.look=[.6,.1];p.smile=1}}
  // penjual berdiri di samping sepeda saat berhenti, di sadel saat mengayuh
  const px=seated?bx:bx+f*-430;
  if(seated){orang(c,ORANG_GAYA.penjual,bx,Z0+10,p,t,'belakang');sepeda(c,bx,Z0,f,t,{roll,crank:-crank,ayun:.12+speed*.05,lari:speed});orang(c,ORANG_GAYA.penjual,bx,Z0+10,p,t,'depan')}
  else{bayang(c,px,Z0+70);orang(c,ORANG_GAYA.penjual,px,Z0+70,p,t);sepeda(c,bx,Z0,f,t,{roll,crank:0,ayun:.06,standar:1})}
  // uap termos dan es berkilau
  {const B=SEPEDA,tp=P3(bx+(B.rw[0]-40)*f,B.rw[1]-330,Z0);seed(3);for(let i=0;i<7;i++){const u=(t*.6+i/7)%1;c.globalAlpha=Math.sin(Math.PI*u)*(t>tTermos&&t<tKel?.45:.18);el(c,tp[0]+Math.sin(u*6+i)*20*tp[2],tp[1]-u*180*tp[2],(14+30*u)*tp[2],(10+22*u)*tp[2],'#fffaf0')}c.globalAlpha=1;
    if(t>tEs&&t<tKel){const ep=P3(bx+(B.rw[0]+58)*f,B.rw[1]-260,Z0);for(let i=0;i<5;i++){const a=t*4+i*1.3,r=(60+20*Math.sin(t*3+i))*ep[2];c.fillStyle='#e9f7ff';c.font=`800 ${(40*ep[2])|0}px Baloo`;c.fillText('✦',ep[0]+Math.cos(a)*r,ep[1]+Math.sin(a)*r*.6)}}}
  // gelas kopi di tangan pembeli pertama
  for(const b of buyers.filter(b=>b.Z<=100)){bayang(c,b.X,b.Z);orang(c,b.G,b.X,b.Z,{mode:b.walk?'jalan':'diri',phase:b.ph,f:b.f,talk:0,smile:.9,blink:blinkK(t,1.3),look:[-.5,0],handA:b.walk?undefined:[-60,-340],
    pegang:(cc,h)=>{if(t>tUang){cc.save();poly(cc,[[h[0]-20,h[1]-10],[h[0]+20,h[1]-10],[h[0]+15,h[1]-62],[h[0]-15,h[1]-62]],'rgba(240,246,250,.9)',INK,3);el(cc,h[0],h[1]-58,15,5,'#6b3e22');cc.restore()}}},t)}
  // latar depan
  foreG(c,t,-200);
  // malam: gelap dengan cahaya lampu jalan
  if(s.night>.01){const lp=P3(LX+70,-950,LZ);c.save();const d=.8*s.night;const g=rg(c,lp[0],lp[1]+500*lp[2],60*lp[2],1250*lp[2],[[0,`rgba(10,14,36,${d*(1-.85*s.lamp)})`],[.6,`rgba(10,14,36,${d*(1-.4*s.lamp)})`],[1,`rgba(10,14,36,${d})`]]);c.fillStyle=g;c.fillRect(0,0,W,H);
    if(s.lamp>0){c.globalCompositeOperation='lighter';c.fillStyle=rg(c,lp[0],lp[1]+40,10,600*lp[2],[[0,`rgba(255,220,150,${.35*s.lamp})`],[1,'rgba(255,200,120,0)']]);c.fillRect(0,0,W,H)}c.restore()}
  // label dan hitungan uang
  {const B=SEPEDA,rq=P3(bx+(B.bar[0]-60)*f,B.bar[1]-40,Z0),tq=P3(bx+(B.rw[0]-40)*f,B.rw[1]-400,Z0),eq=P3(bx+(B.rw[0]+58)*f,B.rw[1]-300,Z0);
    pil(c,'RENTENG KOPI',Math.min(Math.max(rq[0],250),830),rq[1]-120,t,tRenteng,tTermos-.05);pil(c,'TERMOS AIR PANAS',Math.min(Math.max(tq[0],330),750),tq[1]-60,t,tTermos,tKel,'#c8302c');
    pil(c,'ES BATU',Math.min(Math.max(eq[0],220),860),Math.max(eq[1]+40,tq[1]+70),t,tEs,tKel,'#2f7fb2');
    pil(c,'PAGI',260,560,t,tKel,tKel+.6+(tMal-tKel)*.5,'#e0a030',64);pil(c,'MALAM',820,560,t,tMal-.1,tRamai,'#2d3b6e',64);
    if(false){const k=ss(t,tUang,tJuta+.3),v=mix(1000000,1500000,k);pil(c,rupiah(t<tUang+.3?1000000:v)+' SEHARI',540,620,t,tUang-.2,KDUR+1,'#2e8a4e',72);
      seed(4);for(let i=0;i<6;i++){const a0=tUang+i*.18,u=lin(t,a0,a0+.9);if(u<=0||u>=1)continue;const x=mix(720+R(-80,80),540,u),y=mix(300,600,u*u);c.save();c.globalAlpha=1-u*.6;c.translate(x,y);c.rotate(Math.sin(t*8+i)*.4);rr(c,-46,-22,92,44,6,'#6fae6a',INK,4);c.font='800 24px Baloo';c.fillStyle='#fffaf0';c.textAlign='center';c.fillText('Rp',0,8);c.restore()}}}
  // bloom, vignette, grain, caption
  const b=bloom.getContext('2d');b.globalCompositeOperation='copy';b.filter='blur(7px) contrast(1.3) brightness(.86)';b.drawImage(C,0,0,270,480);b.filter='none';
  c.save();c.globalCompositeOperation='screen';c.globalAlpha=.2;c.drawImage(bloom,0,0,W,H);c.restore();c.drawImage(vig,0,0,W,H);
  c.save();c.globalCompositeOperation='overlay';c.globalAlpha=.13;const g=(t*12)|0;c.drawImage(grain[g%3],-((g*97)%200),-((g*61)%200));c.restore();
  capG(c,t)};
