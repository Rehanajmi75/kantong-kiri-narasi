// ===== Short Kantong Kiri: gerobak gorengan (format rantai masalah-solusi), gaya 2.5D =====
// Dipakai bersama lib.js, art.js, film.js, world25.js. Waktu tiap kata dari Whisper (waktu_gorengan.json, sudah termasuk D=0,2).
const GDUR=69.6;
let WT=[];
const S_=i=>WT[i].a, E_=i=>WT[i].b;
const WD=(i,w,k=0)=>{let n=0;for(const x of WT[i].w){if(x[0].toLowerCase().replace(/[^a-z]/g,'').startsWith(w)){if(n==k)return x[1];n++}}return WT[i].a};
const blinkG=t=>{const p=[];for(let x=.9;x<70;x+=3.1+((x*7)%1.3))p.push(x);for(const b of p){const x=Math.abs(t-b);if(x<.09)return 1-x/.09}return 0};
// world layout (ground Y=0, up negative, Z away from the lens)
const TOPY=-290,GX0=-380,GX1=380,GZ0=-260,GZ1=-40,PKZ=40,PKX=70,PKS=1.04;
const WJ={x:120,z:-150,r:100},ETA={x0:-350,x1:-80,z0:-245,z1:-75,h:225};
let OX=0;   // gerobak + Pak Kantong offset after the push
function pr(X,Y,Z){return P3(X+OX,Y,Z)}
function poly3(c,pts,f,s,lw){poly(c,pts.map(p=>{const q=pr(p[0],p[1],p[2]);return[q[0],q[1]]}),f,s,lw)}
// flat painted quad between 4 world points (rows mapped strip by strip)
function quad4(c,im,a,b,d,e,n=24){const h=im.height/n;for(let i=0;i<n;i++){const u=i/n,v=(i+1)/n,L=(p,q,k)=>[mix(p[0],q[0],k),mix(p[1],q[1],k),mix(p[2],q[2],k)];
  const A=pr(...L(a,d,u)),B=pr(...L(b,e,u)),Cc=pr(...L(a,d,v));c.save();c.transform((B[0]-A[0])/im.width,(B[1]-A[1])/im.width,(Cc[0]-A[0])/h,(Cc[1]-A[1])/h,A[0],A[1]);c.drawImage(im,0,i*h,im.width,Math.min(h+1.5,im.height-i*h),0,0,im.width,Math.min(h+1.5,im.height-i*h));c.restore()}}
// ---------------------------------------------------------------- painted assets
function buildG(){seed(301);
  const gor=(kind,pale)=>paint(220,160,c=>{const base=pale?['#f6e3a6','#e9cc84','#d9b468']:['#e9a440','#c9772a','#9a5420'];
    if(kind=='bakwan'){pth(c,'M20 90 C14 50 60 22 110 26 C168 20 208 52 200 92 C196 128 150 140 110 136 C62 140 24 126 20 90Z',lg(c,0,20,0,140,[[0,base[0]],[.6,base[1]],[1,base[2]]]));
      for(let i=0;i<26;i++){const x=R(40,180),y=R(40,120);pth(c,`M${x} ${y} q${R(-14,14)} ${R(-8,8)} ${R(-22,22)} ${R(-6,6)}`,null,i%3==0?'#e07a2a':i%3==1?'#7cab4a':'#f2d690',R(4,7))}}
    else if(kind=='tahu'){rr(c,34,34,152,96,26,lg(c,0,30,0,130,[[0,base[0]],[.55,base[1]],[1,base[2]]]));pth(c,'M60 46 q50 -10 100 0',null,'rgba(255,240,190,.6)',8);el(c,110,96,30,10,pale?'#d8b878':'#7a3c18')}
    else{pth(c,'M14 98 C30 44 120 30 206 58 C214 82 196 120 150 128 C92 138 30 132 14 98Z',lg(c,0,30,0,135,[[0,base[0]],[.6,base[1]],[1,base[2]]]));for(let i=0;i<14;i++)el(c,R(40,190),R(60,120),R(5,12),R(3,7),pale?'#fff2c0':'#f6c66a')}
  },{passes:[[10,1.4,16],[5,1,18]],ink:c=>{c.lineWidth=5;c.strokeStyle=INK;if(kind=='bakwan')pth(c,'M20 90 C14 50 60 22 110 26 C168 20 208 52 200 92 C196 128 150 140 110 136 C62 140 24 126 20 90Z',null,INK,5);else if(kind=='tahu')rr(c,34,34,152,96,26,null,INK,5);else pth(c,'M14 98 C30 44 120 30 206 58 C214 82 196 120 150 128 C92 138 30 132 14 98Z',null,INK,5)}});
  for(const k of['bakwan','tahu','pisang']){mips(k,gor(k,0));mips(k+'P',gor(k,1))}
  mips('lemas',paint(240,120,c=>{pth(c,'M10 104 C30 70 80 66 120 70 C170 66 220 74 232 104 C200 116 40 118 10 104Z',lg(c,0,60,0,116,[[0,'#c88a3a'],[1,'#7a4a1c']]));for(let i=0;i<10;i++)el(c,R(40,200),R(84,104),R(6,14),R(2,4),'#d9a04a')},{passes:[[8,1.3,14]],ink:c=>pth(c,'M10 104 C30 70 80 66 120 70 C170 66 220 74 232 104 C200 116 40 118 10 104Z',null,INK,5)}));
  // gerobak front panel, side, counter top, roof
  ART.gpan=paint(1520,540,c=>{c.fillStyle=lg(c,0,0,0,540,[[0,'#3f9bb8'],[1,'#2a7590']]);c.fillRect(0,0,1520,540);for(let i=0;i<9;i++)poly(c,[[0,40+i*58],[1520,46+i*58]],null,'rgba(20,70,90,.35)',5,0);
    rr(c,40,40,1440,460,20,null,'#f4ead2',16);c.fillStyle='#244a5c';c.font='800 210px Baloo';c.textAlign='center';c.fillText('GORENGAN',768,318);c.fillStyle='#ffd23c';c.fillText('GORENGAN',756,306);
    c.font='800 74px Baloo';c.fillStyle='#fff4dc';c.fillText('BAKWAN · TAHU ISI · PISANG',760,440);for(const x of[110,1410]){el(c,x,110,18,18,'#e0483a');el(c,x,430,18,18,'#e0483a')}},{passes:[[14,1.3,13],[7,1,15],[4,.4,16]],flow:()=>0});
  ART.gside=paint(500,540,c=>{c.fillStyle=lg(c,0,0,0,540,[[0,'#2f87a2'],[1,'#1f5f76']]);c.fillRect(0,0,500,540);rr(c,30,30,440,480,16,null,'#e8dcc0',12)},{passes:[[14,1.3,13],[7,1,15]],flow:()=>0});
  ART.gtop=paint(1500,440,c=>{c.fillStyle='#b8834e';c.fillRect(0,0,1500,440);for(let i=0;i<9;i++){rr(c,0,i*50,1500,46,4,['#c99560','#b07a46','#d4a46e'][i%3]);for(let k=0;k<6;k++)pth(c,`M${R(1500)} ${i*50+R(8,38)} q${R(60,160)} ${R(-6,6)} ${R(200,320)} 0`,null,'rgba(110,60,25,.35)',3)}},{passes:[[12,1.2,14],[6,.8,16]],flow:()=>0});
  ART.groof=paint(1600,700,c=>{for(let i=0;i<10;i++){c.fillStyle=i%2?'#f4ead2':'#e0483a';c.fillRect(i*160,0,160,700)}c.fillStyle='rgba(60,20,10,.18)';c.fillRect(0,0,1600,700)},{passes:[[16,1.2,12],[8,1,14]],flow:()=>1.57});
  ART.gval=paint(1600,180,c=>{for(let i=0;i<10;i++){c.fillStyle=i%2?'#f4ead2':'#e0483a';c.fillRect(i*160,0,160,120)}for(let i=0;i<20;i++){c.beginPath();c.arc(40+i*80,120,40,0,Math.PI);c.fillStyle=Math.floor(i/2)%2?'#f4ead2':'#e0483a';c.fill()}},{passes:[[10,1.2,12],[5,1,14]],flow:()=>0,ink:c=>{for(let i=0;i<20;i++){c.beginPath();c.arc(40+i*80,120,40,0,Math.PI);P(c,null,INK,4)}}});
  ART.alu=paint(400,400,c=>{c.fillStyle=lg(c,0,0,400,0,[[0,'#8f979e'],[.4,'#e8eef0'],[1,'#7a8288']]);c.fillRect(0,0,400,400)},{passes:[[8,1.2,10]],flow:()=>1.57});
  ART.iron=paint(600,160,c=>{c.fillStyle=lg(c,0,0,0,160,[[0,'#5c5c62'],[1,'#26262b']]);c.fillRect(0,0,600,160);for(let i=0;i<30;i++)el(c,R(600),R(160),R(10,40),R(3,8),'rgba(140,140,150,.35)')},{passes:[[8,1.2,12]],flow:()=>0});
  ART.legw=paint(80,400,c=>{rr(c,10,0,60,400,8,'#8a5c37');rr(c,16,0,16,400,6,'#c99560')},{passes:[[7,1.4,12]],flow:()=>1.57});
  mips('wheel',paint(360,360,c=>{el(c,180,180,168,168,'#2b2624');el(c,180,180,140,140,'#c9ccd2');el(c,180,180,128,128,'#3a6f86');for(let i=0;i<12;i++){const a=i*TAU/12;poly(c,[[180,180],[180+Math.cos(a)*126,180+Math.sin(a)*126]],null,'#e8ecef',7,0)}el(c,180,180,26,26,'#e0a040');el(c,180,180,10,10,INK)},{passes:[[8,1.2,12],[4,.6,14]],flow:()=>0,ink:c=>{el(c,180,180,168,168,null,INK,6);el(c,180,180,128,128,null,INK,4)}}));
  // people (pembeli) standing, origin at feet
  const orang=(sd,o)=>{seed(sd);return paint(300,640,c=>{const sk=o.skin;
    rr(c,96,560,46,70,14,'#3a2a26');rr(c,158,560,46,70,14,'#3a2a26');rr(c,92,370,116,210,30,o.pants);
    pth(c,'M70 250 C70 200 230 200 230 250 L240 400 C200 420 100 420 60 400Z',o.shirt);el(c,150,150,72,80,sk);
    if(o.hat=='peci')rr(c,96,64,108,42,10,'#2a2422');else if(o.hat=='helm'){pth(c,'M74 140 C70 60 230 60 226 140Z','#e0483a');rr(c,70,126,160,22,8,'#a33021')}else if(o.hat=='jilbab'){pth(c,'M70 170 C60 60 240 60 230 170 L244 270 Q150 300 56 270Z',o.veil);el(c,150,160,60,66,sk)}else{pth(c,'M80 120 C80 60 220 60 220 120 Q150 96 80 120Z','#2a2422')}
    if(o.bag)rr(c,190,300,70,90,14,o.bag);
    for(const s of[-1,1])pth(c,`M${150+s*78} 250 Q${150+s*100} 330 ${150+s*92} 400`,null,o.shirt,30)},{passes:[[10,1.3,13],[5,1,15]],ink:c=>{rr(c,92,370,116,210,30,null,INK,5);pth(c,'M70 250 C70 200 230 200 230 250 L240 400 C200 420 100 420 60 400Z',null,INK,5);const fy=o.hat=='jilbab'?160:150;
    for(const sx of[-1,1]){el(c,150+sx*24,fy-6,9,12,INK);el(c,150+sx*22,fy-10,3,4,'#fff');el(c,150+sx*44,fy+18,14,8,'rgba(240,110,90,.55)')}pth(c,`M126 ${fy+22} Q150 ${fy+48} 174 ${fy+22}`,'#7a2a2a',INK,5)}})};
  mips('p1',orang(401,{skin:'#e8b88a',shirt:'#4f8fd0',pants:'#2f3d6a',hat:'helm',bag:null}));
  mips('p2',orang(402,{skin:'#d9a476',shirt:'#e98aa4',pants:'#6a4a7a',hat:'jilbab',veil:'#6fb59a',bag:'#c9773a'}));
  mips('p3',orang(403,{skin:'#f0c49a',shirt:'#ffffff',pants:'#c33a2e',hat:'none',bag:null,kid:1}));
  mips('p4',orang(404,{skin:'#c99266',shirt:'#7aa04a',pants:'#3a3a3a',hat:'peci',bag:null}));
  // motorbike with rider (side view, facing right), origin at wheels bottom centre
  mips('motor',paint(780,520,c=>{for(const x of[170,610]){el(c,x,420,92,92,'#2a2422');el(c,x,420,52,52,'#b9bec4');el(c,x,420,16,16,'#444')}
    pth(c,'M150 330 C220 250 420 240 520 290 L640 300 L660 360 L560 390 L250 390 Z','#d43a2e');pth(c,'M330 270 C380 230 470 230 510 262 L470 300 L340 300Z','#2a2a2e');rr(c,600,250,60,30,8,'#2a2a2e');
    pth(c,'M380 250 C360 170 400 110 450 112 C500 116 510 190 480 250Z','#4a6fa8');el(c,450,80,46,46,'#e8b88a');pth(c,'M400 70 C400 20 500 20 500 70Z','#ffd23c');poly(c,[[470,170],[600,250]],null,'#4a6fa8',26,0);rr(c,380,300,60,120,16,'#2f3d6a')},{passes:[[10,1.3,13],[5,1,15]],ink:c=>{for(const x of[170,610])el(c,x,420,92,92,null,INK,6);pth(c,'M150 330 C220 250 420 240 520 290 L640 300 L660 360 L560 390 L250 390 Z',null,INK,5)}}));
  mips('puff',paint(260,200,c=>{for(let i=0;i<14;i++)el(c,130+R(-70,70),110+R(-40,40),R(30,60),R(24,44),['#d9c29a','#c9ad80','#e8d8b4'][R(3)|0])},{passes:[[10,1.3,10]],blur:3}));
  mips('daun',paint(700,260,c=>leaf(c,20,130,660,0,.12,90,'#4f8a3c','#b9cf74'),{passes:[[10,1.3,14],[5,1,16]]}));
  mips('jerigen',paint(260,340,c=>{rr(c,30,60,200,270,30,lg(c,30,0,230,0,[[0,'#f6d24a'],[1,'#c99a1a']]));rr(c,150,20,50,50,10,'#d43a2e');rr(c,60,30,70,26,12,null,'#c99a1a',14);el(c,130,200,56,22,'rgba(255,255,255,.25)')},{passes:[[9,1.3,12]],ink:c=>rr(c,30,60,200,270,30,null,INK,5)}));
  mips('botol',paint(140,360,c=>{pth(c,'M40 120 C40 90 56 80 56 50 L84 50 C84 80 100 90 100 120 L104 340 L36 340Z',lg(c,36,0,104,0,[[0,'#f6c64a'],[.5,'#ffe9a0'],[1,'#d99a20']]));rr(c,52,22,36,30,6,'#e0483a')},{passes:[[7,1.3,12]],ink:c=>pth(c,'M40 120 C40 90 56 80 56 50 L84 50 C84 80 100 90 100 120 L104 340 L36 340Z',null,INK,5)}));
  mips('jam',paint(300,300,c=>{el(c,150,150,140,140,'#e0483a');el(c,150,150,116,116,'#fff6e2');for(let i=0;i<12;i++){const a=i*TAU/12;poly(c,[[150+Math.cos(a)*96,150+Math.sin(a)*96],[150+Math.cos(a)*108,150+Math.sin(a)*108]],null,INK,7,0)}},{passes:[[8,1.2,10]],ink:c=>el(c,150,150,140,140,null,INK,6)}));
  ART.sky_s=ART.sky}
// ---------------------------------------------------------------- background (kampung yard, far to near)
function skyG(c,t,sore,night){sky25(c);
  if(sore>0){c.save();c.globalCompositeOperation='multiply';c.fillStyle=`rgba(255,${mix(255,170,sore)|0},${mix(255,120,sore)|0},1)`;c.fillRect(0,0,W,CAM.hz+60);c.restore();c.save();c.globalCompositeOperation='screen';c.fillStyle=lg(c,0,CAM.hz-500,0,CAM.hz+40,[[0,'rgba(255,120,60,0)'],[1,`rgba(255,140,70,${.45*sore})`]]);c.fillRect(0,0,W,CAM.hz+60);c.restore()}}
function bgG(c,t,near){
  plane(c,'lawn',-1300,-1400,9000);
  c.fillStyle=lg(c,0,CAM.hz-60,0,CAM.hz+190,[[0,'rgba(255,214,150,0)'],[.28,'rgba(255,214,150,.6)'],[1,'rgba(255,214,150,0)']]);c.fillRect(0,CAM.hz-60,W,250);
  const L=[];const Q=(Z,f)=>L.push([Z,f]);
  for(const[x,z,s,f]of[[-1500,3300,2.1,0],[-650,3500,1.7,1],[1500,2700,2.3,1],[2500,2900,2.4,0],[620,3000,2.2,0],[-2400,3000,2.4,0]])Q(z,()=>spr(c,'tree',x,20,z,s,.5,.98,{flip:f}));
  Q(1900,()=>{const d=P3(300,0,1900)[3];dyn(c,d,c=>quad3(c,ART.side,215,2500,215,1701,-900,0,20))});Q(1700,()=>spr(c,'house',30,0,1700,2.05,0,.95));
  for(const[x,z,s]of[[420,1560,.95],[1130,1540,1],[1650,1500,.9],[250,1450,.8]])Q(z,()=>{shade(c,x,z,75*s,40*s,.3);spr(c,'pot',x,0,z,s*1.1,.5,.98)});
  for(let i=0;i<10;i++){const z=300+i*150,x=-760-i*4;Q(z,()=>spr(c,'post',x,0,z,.95,.5,.98))}
  for(const[x,z,s,f]of[[-900,1250,1.0,1],[900,1000,.9,1],[-1250,600,.95,0]])Q(z,()=>{shade(c,x+30,z-40,170,90,.35);spr(c,'banana',x,0,z,s,.5,.867,{flip:f,sk:Math.sin(t*1.1+z)*.012})});
  for(const[x,z,k,s,p]of ART.tufts)if(z>near)Q(z,()=>spr(c,'tuft'+k,x,4,z,s,.5,.98,{sk:Math.sin(t*1.6+p)*.05}));
  L.sort((a,b)=>b[0]-a[0]).forEach(q=>q[1]())}
function foreG(c,t,near){for(const[x,z,k,s,p]of ART.tufts)if(z<=near&&Math.abs(x)>450)spr(c,'tuft'+k,x,4,z,s,.5,.98,{sk:Math.sin(t*1.6+p)*.05})}
function leafyG(c,X,Y,Z,s,t,f,r=0){spr(c,'fgsharp',X,Y,Z,s,.07,.99,{flip:f,rot:Math.sin(t*.9+X)*.025+r})}
// ---------------------------------------------------------------- state of the build-up
function st(t){const o={};
  o.roof=t<S_(3)?0:back(t,WD(3,'atap')-.05,WD(3,'atap')+.55,1.6);o.body=ss(t,WD(3,'atap')+.25,WD(3,'atap')+.8);
  o.wheel=ss(t,WD(3,'roda')-.5,WD(3,'roda')+.1);o.rain=t>S_(2)+.15&&t<WD(3,'atap')+.5?ss(t,S_(2)+.15,S_(2)+.6)*(1-ss(t,WD(3,'atap')+.2,WD(3,'atap')+.5)):0;
  o.flame=1-ss(t,WD(2,'mati')-.15,WD(2,'mati')+.15)*(1-ss(t,WD(3,'atap')+.6,WD(3,'atap')+.9));
  o.push=ss(t,S_(4)+.1,E_(4)+.55);o.eta=back(t,WD(6,'kotak')-.05,WD(6,'kotak')+.45,1.4);o.rack=back(t,WD(9,'rak')-.05,WD(9,'rak')+.35,2);
  o.sore=ss(t,S_(11)-.5,S_(11)+1.1);o.dark=ss(t,WD(14,'hitam')-.4,WD(14,'hitam')+.6)*(1-ss(t,WD(15,'disaring')+.4,E_(15)-.4));
  o.night=ss(t,S_(16)+.1,WD(16,'hilang')+.1);o.lamp=t<WD(17,'lampu')-.15?0:back(t,WD(17,'lampu')-.15,WD(17,'lampu')+.25,2.4);o.glow=ss(t,WD(17,'lampu')-.1,WD(17,'lampu')+.35);
  return o}
// ---------------------------------------------------------------- gerobak pieces
function stage0(c,t,s){ // small wooden table before the gerobak exists
  const k=1-s.body;if(k<.02)return;c.save();c.globalAlpha=k;for(const[x,z]of[[GX0+60,GZ0+30],[GX1-60,GZ0+30],[GX0+60,GZ1-30],[GX1-60,GZ1-30]]){const a=pr(x,TOPY,z),b=pr(x,0,z);poly(c,[[a[0]-9*a[2],a[1]],[a[0]+9*a[2],a[1]],[b[0]+9*b[2],b[1]],[b[0]-9*b[2],b[1]]],'#8a5c37',INK,3*a[2])}c.restore()}
function counter(c,t,s){quad4(c,ART.gtop,[GX0-10,TOPY,GZ0-10],[GX1+10,TOPY,GZ0-10],[GX0-10,TOPY,GZ1+10],[GX1+10,TOPY,GZ1+10],18);
  const a=pr(GX0-10,TOPY,GZ0-10),b=pr(GX1+10,TOPY,GZ0-10);poly(c,[[a[0],a[1]],[b[0],b[1]]],null,INK,5*a[2],0)}
function frontPanel(c,t,s){if(s.body<.01)return;const y1=TOPY+(0-TOPY+0)*0,Y0=TOPY+8,Y1=mix(TOPY+8,-70,s.body);
  quad4(c,ART.gpan,[GX0,Y0,GZ0],[GX1,Y0,GZ0],[GX0,Y1,GZ0],[GX1,Y1,GZ0],20);
  const v=viewA(OX,GZ0);if(v<-.05)quad4(c,ART.gside,[GX1,Y0,GZ0],[GX1,Y0,GZ1],[GX1,Y1,GZ0],[GX1,Y1,GZ1],12);else if(v>.05)quad4(c,ART.gside,[GX0,Y0,GZ1],[GX0,Y0,GZ0],[GX0,Y1,GZ1],[GX0,Y1,GZ0],12);
  const a=pr(GX0,Y0,GZ0),b=pr(GX1,Y0,GZ0),d=pr(GX1,Y1,GZ0),e=pr(GX0,Y1,GZ0);poly(c,[[a[0],a[1]],[b[0],b[1]],[d[0],d[1]],[e[0],e[1]]],null,INK,5*a[2])}
function wheels(c,t,s){if(s.wheel<.01)return;const roll=(1-s.wheel)*700,spin=-(OX/90)-(1-s.wheel)*8;
  for(const sd of[-1,1]){const X=sd<0?GX0+110-roll:GX1-110+roll;shade(c,X+OX,GZ0-10,90,30,.35);spr(c,'wheel',X+OX,0,GZ0-14,.62,.5,1,{rot:spin*(sd<0?1:1)})}}
function poles(c,t,s,front){if(s.roof<.01)return;const dy=(1-cl(s.roof,0,1.2))*-760;for(const x of[GX0+10,GX1-10]){const z=front?GZ0+6:GZ1-6,a=pr(x,-905+dy,z),b=pr(x,TOPY,z);if(b[3]<90)continue;
  poly(c,[[a[0]-7*a[2],a[1]],[a[0]+7*a[2],a[1]],[b[0]+7*b[2],b[1]],[b[0]-7*b[2],b[1]]],'#d6dde2',INK,3*a[2])}}
function roof(c,t,s){if(s.roof<.01)return;const dy=(1-s.roof)*-760,Yf=-900+dy,Yb=-960+dy;
  quad4(c,ART.groof,[GX0-70,Yb,GZ1+70],[GX1+70,Yb,GZ1+70],[GX0-70,Yf,GZ0-70],[GX1+70,Yf,GZ0-70],16);
  quad4(c,ART.gval,[GX0-70,Yf-6,GZ0-72],[GX1+70,Yf-6,GZ0-72],[GX0-70,Yf+92,GZ0-72],[GX1+70,Yf+92,GZ0-72],8)}
// wajan, oil, flame
function oilCol(s){const k=s.dark;return[mix(232,40,k)|0,mix(168,26,k)|0,mix(52,14,k)|0]}
function wajan(c,t,s){const X=WJ.x,Z=WJ.z;
  if(s.flame>.02){for(let i=0;i<14;i++){const a=i/14*TAU+t*3,q=pr(X+Math.sin(a)*48,TOPY+12,Z-Math.cos(a)*48),h=(26+10*Math.sin(t*20+i))*s.flame*q[2];el(c,q[0],q[1]-h*.4,7*q[2],h*.6,i%2?'rgba(90,150,255,.85)':'rgba(255,170,60,.8)')}}
  const T=cyl(c,ART.iron,X+OX,Z,WJ.r,TOPY-24,TOPY+18,{Rb:46,n:48,ink:5});
  const rim=ring3(X+OX,TOPY-24,Z,WJ.r,48);poly(c,rim,'#2b2b30',INK,6*pr(X,TOPY,Z)[2]);
  const oc=oilCol(s),O=ring3(X+OX,TOPY-20,Z,WJ.r-12,48);poly(c,O,`rgb(${oc})`);
  c.save();poly(c,O,null);c.clip();for(let i=0;i<9;i++){const a=i*2.3+t*.4,q=pr(X+Math.cos(a)*55,TOPY-20,Z+Math.sin(a)*45),u=Math.sin(t*2+i);c.globalAlpha=.4+.3*u;el(c,q[0],q[1],(16+8*u)*q[2],4*q[2],s.dark>.5?'rgba(120,110,100,.6)':'#fff2b0')}c.globalAlpha=1;c.restore();
  const vw=viewA(X+OX,Z),F=ring3(X+OX,TOPY-24,Z,WJ.r,30,vw-1.5,vw+1.5),k=pr(X,TOPY,Z)[2];poly(c,F,null,INK,10*k,0);poly(c,F,null,'#7a7a82',5*k,0)}
function bubblesW(c,t,pts,s,amt=1){if(s.flame<.2)return;seed(77);for(const p of pts)for(let i=0;i<7;i++){const ph=R(),a=R(TAU),r=R(18,40),u=(t*2.2+ph)%1,q=pr(p[0]+Math.cos(a)*r,TOPY-20-u*4,p[1]+Math.sin(a)*r*.7);el(c,q[0],q[1],(3+5*u)*q[2]*amt,(2+3*u)*q[2]*amt,null,`rgba(255,250,220,${.8*Math.sin(Math.PI*u)})`,2)}}
function steamW(c,t,s,amt=1){seed(9);for(let i=0;i<16;i++){const ph=R(),u=(t/2.6+ph)%1,q=pr(WJ.x+R(-50,50)+Math.sin(u*7+i)*20,TOPY-30-u*360,WJ.z+R(-30,30));c.globalAlpha=Math.sin(Math.PI*u)*.18*amt;el(c,q[0],q[1],(20+70*u)*q[2],(16+50*u)*q[2],s.dark>.4?'#8a8478':'#fffaf0')}c.globalAlpha=1}
function gor(c,k,X,Y,Z,sc=.38,o={}){spr(c,k,X+OX,Y,Z,sc,.5,.8,o)}
// glass etalase
function etalase(c,t,s,inner){const k=cl(s.eta,0,1.15),h=ETA.h*k,drop=(1-cl(s.eta,0,1))*-420,Y0=TOPY-4+drop,Y1=TOPY-4-h+drop*0;
  const pts=(y)=>[[ETA.x0,y,ETA.z0],[ETA.x1,y,ETA.z0],[ETA.x1,y,ETA.z1],[ETA.x0,y,ETA.z1]];
  if(k<.02){inner();return}
  const top=TOPY-4-ETA.h+drop,bot=TOPY-4+Math.min(0,drop);
  // back and side panes behind the food
  poly3(c,[[ETA.x0,top,ETA.z1],[ETA.x1,top,ETA.z1],[ETA.x1,bot,ETA.z1],[ETA.x0,bot,ETA.z1]],'rgba(200,235,240,.18)');
  inner();
  poly3(c,[[ETA.x0,top,ETA.z0],[ETA.x1,top,ETA.z0],[ETA.x1,bot,ETA.z0],[ETA.x0,bot,ETA.z0]],'rgba(205,240,245,.22)');
  poly3(c,pts(top),'rgba(215,245,250,.25)');
  const e=pr(ETA.x0,top,ETA.z0)[2]*5;
  for(const[x,z]of[[ETA.x0,ETA.z0],[ETA.x1,ETA.z0],[ETA.x0,ETA.z1],[ETA.x1,ETA.z1]])poly3(c,[[x,top,z],[x,bot,z]],null,'#e6ecef',e);
  poly3(c,pts(top),null,'#e6ecef',e);poly3(c,[[ETA.x0,bot,ETA.z0],[ETA.x1,bot,ETA.z0]],null,'#e6ecef',e);
  // sheen
  const a=pr(ETA.x0+40,top+20,ETA.z0),b=pr(ETA.x0+120,bot-20,ETA.z0);poly(c,[[a[0],a[1]],[a[0]+30*a[2],a[1]],[b[0]+30*b[2],b[1]],[b[0],b[1]]],'rgba(255,255,255,.28)')}
function pile(c,t,s,pale=0){const L=[['bakwan',-300,-150],['tahu',-230,-180],['pisang',-150,-140],['tahu',-290,-110],['bakwan',-200,-115],['pisang',-130,-195]];
  for(const[k,x,z]of L){const pk=pale&&(x+z)%2==0;gor(c,pk?k+'P':k,x,TOPY-6,z,.34)}
  if(s.sore>.5){for(const[k,x,z]of[['bakwanP',-280,-205],['tahuP',-180,-210]])gor(c,k,x,TOPY-6,z,.32)}}
// ---------------------------------------------------------------- people, flies, rain, motor
function person(c,k,X,Z,t,o={}){const b=Math.abs(Math.sin(t*(o.walk?9:2)+X))*(o.walk?10:3);shade(c,X,Z,60,24,.3);spr(c,k,X,-b,Z,o.s||.9,.5,.985,{flip:o.flip,rot:o.walk?Math.sin(t*9+X)*.03:0})}
function flies(c,t,s,t0){const out=[];for(let i=0;i<3;i++){const land=t0+.7+i*.35,bonk=i==1?WD(6,'kotak')+.3:1e9;let X,Y,Z;const tx=[-280,-200,-150][i],tz=[-150,-120,-180][i];
    const fly=(tt)=>[tx+Math.cos(tt*5+i*2)*160,TOPY-120-Math.sin(tt*7+i)*60,tz+Math.sin(tt*4+i)*90];
    if(t<t0)continue;if(t<land){[X,Y,Z]=fly(t);const k=ss(t,land-.4,land);X=mix(X,tx,k);Y=mix(Y,TOPY-30,k);Z=mix(Z,tz,k)}else if(s.eta<.05){[X,Y,Z]=[tx+Math.sin(t*20+i)*3,TOPY-30,tz]}
    else if(i!=1){const u=t-WD(6,'kotak');[X,Y,Z]=fly(t);X+=u*500*(i?1:-1);Y-=u*260}
    else{const u=t-bonk;if(u<0){[X,Y,Z]=fly(t);Z=ETA.z0-120}else{X=-215+Math.sin(u*14)*30*Math.exp(-u*2);Y=TOPY-ETA.h-40+Math.min(u*u*260,ETA.h*.4);Z=ETA.z0-30}}
    const q=pr(X,Y,Z);if(q[3]<100)continue;const r=7*q[2];el(c,q[0],q[1],r,r*.8,'#1c1a1a');const wf=Math.sin(t*90+i)*.6;c.globalAlpha=.7;el(c,q[0]-r*.9,q[1]-r,r*1.2,r*.5,'#e8f4ff',null,0,-.5+wf);el(c,q[0]+r*.9,q[1]-r,r*1.2,r*.5,'#e8f4ff',null,0,.5-wf);c.globalAlpha=1;
    if(i==1&&t>bonk&&t<bonk+1.6){for(let j=0;j<3;j++){const a=t*6+j*2.1;c.fillStyle='#ffd23c';c.font=`800 ${(26*q[2])|0}px Baloo`;c.fillText('★',q[0]+Math.cos(a)*r*3,q[1]-r*3+Math.sin(a)*r)}}}}
function rain(c,t,k){if(k<.02)return;seed(5);c.save();c.globalAlpha=.55*k;c.strokeStyle='#dfefff';c.lineWidth=3;for(let i=0;i<150;i++){const x=(R(1300)+t*120)%1300-110,y=(R(2000)+t*2300)%2000-60,l=R(40,90);c.beginPath();c.moveTo(x,y);c.lineTo(x-l*.18,y+l);c.stroke()}c.restore();
  c.save();c.globalCompositeOperation='multiply';c.fillStyle=`rgba(150,165,190,${.55*k})`;c.fillRect(0,0,W,H);c.restore()}
// ---------------------------------------------------------------- Pak Kantong helpers
function pkQ(Y=0){return pr(PKX,Y-345*PKS,PKZ)}
function toLocal(X,Y,Z){const q=pkQ(),p=pr(X,Y,Z),s=PKS*q[2];return{x:(p[0]-q[0])/s,y:(p[1]-q[1])/s}}
function PK(c,t,o,clip=true){const m=env(t),q=pkQ();c.save();if(clip){const be=pr(GX0,TOPY,GZ1+40),bf=pr(GX1,TOPY,GZ1+40);c.beginPath();c.moveTo(-50,-50);c.lineTo(W+50,-50);c.lineTo(W+50,Math.min(be[1],bf[1])+(o.clipDy||0));c.lineTo(-50,Math.min(be[1],bf[1])+(o.clipDy||0));c.closePath();c.clip()}
  pakW(c,PKX+OX,-(o.hop||0),PKZ,PKS,{yaw:o.yaw||0,pit:o.pit===undefined?.12:o.pit,tilt:(o.tilt||0)+Math.sin(t*2.3)*.015,sq:-m*.018+(o.sq||0),mouth:o.mouth===undefined?m:o.mouth,round:o.round||0,blink:o.eyesShut?1:blinkG(t),wink:o.wink,brow:(o.brow===undefined?.35+m*.45:o.brow),look:o.look||[0,.05],cap:-m*4+(o.cap||0),legs:1,L:o.L,R:o.R});c.restore()}
const HR=(x,y,a,p,b)=>({x,y,a,p,b}),HL=(x,y,a,p,b)=>({x,y,a,p,b,f:-1});
const RESTR={x:-215,y:110,a:2.4,p:'rest',b:40},RESTL={x:215,y:110,a:-2.4,p:'rest',b:-40,f:-1};
// ---------------------------------------------------------------- camera per sentence
function camG(t){const keys=[ // [time, target x, target z, dist, angle, eye y, horizon]
  [0,0,-60,1350,.3,-600,760],[S_(1),0,-80,1100,.08,-620,750],[S_(2),0,-80,1300,-.12,-660,760],[S_(3),0,-60,1550,-.05,-700,740],
  [S_(4),60,-60,1500,.1,-680,750],[E_(4)+.6,220,-60,1450,.18,-660,760],[S_(5),180,-120,1200,.26,-620,760],[S_(6),40,-140,1000,.06,-640,770],
  [S_(7),60,-110,1250,-.04,-650,760],[S_(8),330,-140,820,-.18,-780,700],[S_(9),340,-150,760,-.08,-800,690],[S_(10),300,-110,1150,-.12,-690,740],
  [S_(11),200,-80,1650,.3,-640,770],[S_(12),300,-140,1050,.12,-700,750],[S_(13),280,-100,1250,0,-680,760],[S_(14),340,-150,800,-.14,-760,710],
  [S_(15),280,-130,1100,-.25,-700,750],[S_(16),220,-80,1350,0,-660,760],[S_(17),130,-110,1550,.12,-660,770],[S_(18),220,-60,1900,.28,-620,800],
  [S_(19),230,-40,1150,0,-650,760],[S_(21),230,-40,1250,-.06,-650,760],[GDUR,230,-40,1350,-.1,-650,760]];
  let i=0;while(i<keys.length-1&&t>=keys[i+1][0])i++;const b=keys[i],a=keys[Math.max(0,i-1)],nx=keys[Math.min(keys.length-1,i+1)],dur=Math.max(.3,nx[0]-b[0]),u=ss(t,b[0],b[0]+Math.min(dur*.6,1.1)),m=k=>mix(a[k],b[k],u);
  const drift=(t-b[0])*18;orbit(m(1),m(2),m(3)-drift,m(4)+Math.sin(t*.31)*.012);CAM.y=m(5);CAM.hz=m(6)}
// ---------------------------------------------------------------- the frame
function frame(t){const c=cx;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.filter='none';CAM.f=1300;
  const s=st(t);OX=220*s.push;camG(t);const m=env(t);
  // focus target by sentence
  const fW=pr(WJ.x,TOPY,WJ.z)[3],fP=pkQ()[3],fE=pr(-210,TOPY,-160)[3];
  let fo=fP;if(t>=S_(5)&&t<S_(8))fo=mix(fP,fE,ss(t,S_(5)+.3,S_(5)+.8));if(t>=S_(8)&&t<S_(11))fo=fW;if(t>=S_(12)&&t<S_(13))fo=fW;if(t>=S_(14)&&t<S_(16))fo=mix(fW,fP,ss(t,WD(14,'pahit')-.3,WD(14,'pahit')));
  CAM.focus=fo;CAM.ap=11;
  skyG(c,t,s.sore,s.night);bgG(c,t,-200);
  shade(c,OX,(GZ0+GZ1)/2,520,170,.36);pakShadow(c,PKX+OX,PKZ,PKS);
  // ---- Pak Kantong pose per sentence
  const o={};const q=pkQ();const wajTop=[WJ.x,TOPY-28,WJ.z];
  let held=null,sutil=null,daun=null,taste=0;
  const i=WT.findIndex((x,k)=>t<(WT[k+1]?WT[k+1].a:1e9));
  if(t<S_(1)){ // toss a bakwan up and catch it (beside the face, never over it)
    const j=lin(t,.35,1.25),bx=mix(340,280,j),by=-200-Math.sin(Math.PI*j)*230;o.look=t>.3&&t<1.3?[.45,mix(.2,-.8,Math.sin(Math.PI*j))]:[0,.05];o.brow=.6+m*.4;
    o.L=HL(mix(250,200,ss(t,.2,.35)),mix(40,-40,ss(t,.2,.35))-(t>1.2&&t<1.6?30:0),-.6,'open',-60);o.R=HR(-200,80,2.2,'rest',40);
    if(t>.35&&t<1.25)held=['bakwan',bx,by,-30];else held=['bakwan',toLocalInv(o.L.x+10,o.L.y-60)];o.yaw=.12}
  else if(t<S_(2)){o.brow=.9;o.L=HL(250,-120+Math.sin(t*8)*10,-1.3,'open',-60);o.R=HR(-250,-120+Math.sin(t*8+1)*10,1.3,'open',60);o.mouth=Math.max(m,.3);o.hop=Math.abs(Math.sin((t-S_(1))*5))*18}
  else if(t<S_(3)){ // rain: banana leaf over the wajan, buyer runs
    const k=ss(t,WD(2,'hujan'),WD(2,'hujan')+.4);o.look=[.2,.6];o.yaw=.18;o.brow=.2;o.R=HR(mix(-215,-175,k),mix(110,55,k),-.6,'grip',30);o.L=HL(mix(215,175,k),mix(110,55,k),.8,'grip',-30);
    daun=k;if(t>WD(2,'mati')-.1)o.brow=-.2,o.round=.5;}
  else if(t<S_(4)){o.look=[0,-.8*ss(t,WD(3,'atap')-.4,WD(3,'atap'))*(1-ss(t,WD(3,'roda')-.5,WD(3,'roda')))+.5*ss(t,WD(3,'roda')-.5,WD(3,'roda'))];o.brow=.7;o.yaw=-.1*ss(t,WD(3,'roda')-.5,WD(3,'roda'));o.L=RESTL;o.R=RESTR;o.sq=Math.sin(lin(t,WD(3,'atap')+.4,WD(3,'atap')+.8)*Math.PI)*.05}
  else if(t<S_(5)){const k=ss(t,S_(4),S_(4)+.3);o.R=HR(mix(-215,-160,k),mix(110,40,k),1.6,'grip',30);o.L=HL(mix(215,160,k),mix(110,40,k),-1.6,'grip',-30);o.tilt=.06*k;o.brow=.6;o.look=[0,.1]}
  else if(t<S_(6)){o.look=[-.6,.3];o.yaw=-.3;o.brow=-.1;o.mouth=Math.max(m,.15);o.L=HL(160,0,-1.0,'open',-40);o.R=HR(-230,-60+Math.sin(t*14)*30,.4,'open',-30)}
  else if(t<S_(8)){o.look=[-.55,.35];o.yaw=-.32;o.brow=.6;o.R=HR(-250,-40,-.2,'point',-40);o.L=RESTL}
  else if(t<S_(11)){ // sutil: lift bakwan, drip, droop on plate; then tirisan
    o.yaw=.28;o.look=[.4,.6];o.pit=.2;o.brow=.4;o.L=RESTL;
    const a8=S_(8),d8=E_(8)-a8,pIn=[WJ.x+20,TOPY-24,WJ.z+20],pUp=[WJ.x+30,TOPY-150,WJ.z+10],plate=[WJ.x+170,TOPY-4,WJ.z-60],rk=[WJ.x-40,TOPY-38,WJ.z+30];
    const T=x=>x;let head;const k1=a8+.15*d8,k2=a8+.42*d8,k3=a8+.62*d8;
    if(t<S_(9)){head=kf3(t,[[a8,pUp],[k1,pIn],[k2,pUp],[k3,plate.map((v,j)=>j==1?v-14:v)]]);if(t>=k1&&t<k3)held=['bakwan3',head];sutil=head;if(t>=k3)o.brow=-.2,o.look=[.6,.8]}
    else{const a9=WD(9,'rak')+.4,b9=a9+1.0;head=kf3(t,[[S_(9),pUp],[a9,[WJ.x+30,TOPY-24,WJ.z+10]],[a9+.45,pUp],[b9,rk.map((v,j)=>j==1?v-10:v)],[b9+.6,pUp]]);sutil=head;if(t>a9&&t<b9)held=['tahu3',head];
      if(t>S_(10)){sutil=null;o.look=[0,.05];o.yaw=.1;o.brow=.7;o.L=HL(...Object.values(toLocal(rk[0]-30,rk[1]-70,rk[2])),.8,'point',-30)}}}
  else if(t<S_(14)){ // sore queue; double fry
    o.yaw=.15;o.brow=.6;o.look=[.3,.4];o.L=RESTL;const a=WD(12,'digoreng')-.1;
    if(t<S_(12)){o.look=[mix(-.2,.6,(Math.sin(t*3)+1)/2),.1];o.brow=1;o.R=HR(-240,-80+Math.sin(t*11)*20,.3,'open',-30)}
    else{const head=kf3(t,[[S_(12),[WJ.x-80,TOPY-110,WJ.z-40]],[a,[WJ.x+10,TOPY-24,WJ.z]],[a+.55,[WJ.x+10,TOPY-24,WJ.z]],[a+.9,[WJ.x+10,TOPY-170,WJ.z]]]);sutil=head;held=[(t<a+.45?'tahuP':'tahu')+'3',head];o.look=[.35,.5];if(t>a+.9)o.mouth=Math.max(m,.35),o.brow=.9}}
  else if(t<S_(15)){taste=ss(t,WD(14,'rasanya')-.3,WD(14,'rasanya'));o.yaw=.05;o.look=[0,.05];o.L=HL(mix(215,90,taste),mix(110,30,taste),-1.5,'grip',-40);o.R=RESTR;
    if(t>WD(14,'pahit')-.2){o.brow=-.5;o.round=.6;o.tilt=Math.sin(t*30)*.03;o.sq=.03}}
  else if(t<S_(16)){o.yaw=-.25;o.look=[-.6,.5];o.brow=.4;o.L=RESTL;o.R=HR(-260,20,1.2,'grip',30)}
  else if(t<S_(18)){o.L=RESTL;o.R=HR(-120,-260*s.glow-40,2.8,'grip',20);o.look=[-.1,-.6*(1-s.glow)];o.brow=.5+.5*s.glow}
  else if(t<S_(19)){o.brow=.8;o.R=HR(-250,-180+Math.sin(t*12)*25,-.4,'open',-30);o.L=RESTL;o.hop=Math.abs(Math.sin(t*5))*10}
  else if(t<S_(21)){const a=WD(19,'bakwan'),b=WD(19,'tahu'),ua=ss(t,a-.3,a)*(1-ss(t,b-.4,b-.1)),ub=ss(t,b-.3,b);
    o.L=HL(250,mix(40,-170,ua),-.4,'grip',-40);o.R=HR(-250,mix(40,-170,ub),.4,'grip',40);o.look=[ua*.6-ub*.6,-.2*(ua+ub)];o.yaw=.15*ua-.15*ub;o.brow=.6;o.tilt=.04*ua-.04*ub}
  else{o.R=HR(-250,-200+Math.sin(t*12)*25,-.4,'open',-30);o.L=RESTL;o.brow=.7;o.wink=t>E_(21)-.6;o.hop=Math.abs(Math.sin(t*4))*10}
  if(!o.L)o.L=RESTL;if(!o.R)o.R=RESTR;
  if(sutil){const g=toLocal(sutil[0]-190,sutil[1]-80,sutil[2]+110);o.R=HR(Math.min(g.x,-215),Math.max(g.y,70),.6,'grip',30)}
  // ---- draw: poles behind, Pak Kantong, counter, items, front
  poles(c,t,s,false);
  PK(c,t,o,false);
  stage0(c,t,s);
  counter(c,t,s);
  PK(c,t,o);
  // things on the counter (back to front)
  const fry=[[WJ.x-40,WJ.z+40,'pisang'],[WJ.x+45,WJ.z-25,'bakwan'],[WJ.x-50,WJ.z-30,'tahu']];
  wajan(c,t,s);
  c.save();poly(c,ring3(WJ.x+OX,TOPY-20,WJ.z,WJ.r-12,40),null);c.clip();for(const[x,z,k]of fry)gor(c,k,x,TOPY-12+Math.sin(t*6+x)*2,z,.3);c.restore();
  bubblesW(c,t,fry.map(f=>[f[0],f[1]]),s);
  if(s.rack>.01){drawRack(c,t,s)}
  // plate (tirisan step) with the limp bakwan
  if(t>S_(8)-.3&&t<S_(11)){const P=[WJ.x+170,TOPY-4,WJ.z-60],q=pr(...P);el(c,q[0],q[1],80*q[2],24*q[2],'#f4f2ea',INK,4*q[2]);const k3=S_(8)+.62*(E_(8)-S_(8));
    if(t>k3){const sag=ss(t,k3,k3+1.2);c.save();c.globalAlpha=.7*sag;el(c,q[0],q[1]+4*q[2],(30+40*sag)*q[2],(8+10*sag)*q[2],'rgba(230,160,40,.8)');c.restore();
      if(sag<.5)gor(c,'bakwan',P[0],P[1],P[2],.38,{sx:1+.2*sag});else gor(c,'lemas',P[0],P[1],P[2],.36);}
    if(t>S_(10)-.2){gor(c,'tahu',WJ.x-40,TOPY-46,WJ.z+20,.32);gor(c,'bakwan',WJ.x-70,TOPY-46,WJ.z+50,.3)}}
  if(held){if(held[0].endsWith('3')){const h=held[1];gor(c,held[0].slice(0,-1),h[0],h[1]-6,h[2],.34)}}
  if(sutil)drawSutil(c,t,sutil,o);
  // drips from the lifted bakwan / rack
  drips(c,t,s);
  steamW(c,t,s,t>S_(8)&&t<S_(11)?1.4:1);
  // etalase (or open pile before)
  etalase(c,t,s,()=>pile(c,t,s,t>S_(11)));
  flies(c,t,s,S_(5)+.2);
  // jerigen and strainer step
  if(t>S_(15)-.4&&t<S_(16)+.2)strainStep(c,t,s);
  frontPanel(c,t,s);wheels(c,t,s);poles(c,t,s,true);roof(c,t,s);
  // daun pisang over the wajan, held by Pak Kantong
  if(daun){spr(c,'daun',WJ.x-10+OX,TOPY-34-5*Math.sin(t*3),WJ.z-90,.34*daun,.5,.5,{rot:-.08+Math.sin(t*4)*.04})}
  // tossed or held bakwan at the start (screen-local to Pak Kantong)
  if(held&&!held[0].endsWith('3')){const qq=pkQ(),sc=PKS*qq[2];const lx=held.length==4?held[1]:held[1].x,ly=held.length==4?held[2]:held[1].y;c.save();c.translate(qq[0]+lx*sc,qq[1]+ly*sc);c.rotate(t*6);const im=MIP.bakwan[0];c.drawImage(im,-im.width*.5*.45*sc,-im.height*.5*.45*sc,im.width*.45*sc,im.height*.45*sc);c.restore()}
  if(t>=S_(19)-.3&&t<S_(21)){const qq=pkQ(),sc=PKS*qq[2];for(const[h,k,lab]of[[o.L,'bakwan','A'],[o.R,'tahu','B']]){const im=MIP[k][0],x=qq[0]+h.x*sc,y=qq[1]+h.y*sc;c.drawImage(im,x-55*sc,y-70*sc,110*sc,80*sc);
      c.save();c.font='800 84px Baloo';c.textAlign='center';c.lineJoin='round';c.lineWidth=18;c.strokeStyle=INK;const ty=y-120*sc;c.strokeText(lab,x,ty);c.fillStyle=lab=='A'?'#ffd23c':'#7fd3ff';c.fillText(lab,x,ty);c.restore()}}
  // smoke puffs and the bitter moment
  if(s.dark>.2){seed(31);for(let k=0;k<10;k++){const ph=R(),u=(t*.5+ph)%1,qq=pr(WJ.x+R(-40,40),TOPY-60-u*420,WJ.z);c.globalAlpha=.35*s.dark*Math.sin(Math.PI*u);el(c,qq[0]+Math.sin(u*6+k)*30,qq[1],(30+80*u)*qq[2],(24+60*u)*qq[2],'#5a544c')}c.globalAlpha=1}
  if(taste>0){const L=o.L,qq=pkQ(),sc=PKS*qq[2];if(t<WD(14,'pahit')+.2){const im=MIP.bakwan[0];c.drawImage(im,qq[0]+L.x*sc-40*sc,qq[1]+L.y*sc-50*sc,90*sc,64*sc)}
    if(t>WD(14,'pahit')-.2){c.save();c.strokeStyle='#4a7a2a';c.lineWidth=7;for(let k=0;k<3;k++){const x=qq[0]+(-150+k*150)*sc,y=qq[1]-330*sc;c.beginPath();for(let j=0;j<6;j++)c.lineTo(x+Math.sin(j*1.6+t*20)*12,y-j*14);c.stroke()}c.restore()}}
  // customers
  people(c,t,s);
  // motorbike passes near the lens with dust
  motor(c,t,s);
  // lamp
  lampG(c,t,s);
  foreG(c,t,-200);
  if(t<S_(1)+.2){const k=1-ss(t,0,1.4);leafyG(c,-420-k*300,260,-1050,.62,t,0);leafyG(c,520+k*300,280,-1100,.64,t,1)}
  rain(c,t,s.rain);
  // night: darkness with the lamp's warm pool; only the eyes in the dark beat
  nightG(c,t,s,o);
  // dust over everything during the motor
  // bloom, grade, vignette, grain
  const b=bloom.getContext('2d');b.globalCompositeOperation='copy';b.filter='blur(7px) contrast(1.3) brightness(.86)';b.drawImage(C,0,0,270,480);b.filter='none';
  c.save();c.globalCompositeOperation='screen';c.globalAlpha=.22;c.drawImage(bloom,0,0,W,H);c.restore();c.drawImage(vig,0,0,W,H);
  c.save();c.globalCompositeOperation='overlay';c.globalAlpha=.13;const g=(t*12)|0;c.drawImage(grain[g%3],-((g*97)%200),-((g*61)%200));c.restore();
  stamps(c,t);clockG(c,t,s);capG(c,t)}
function toLocalInv(x,y){return{x,y}}
function kf3(t,keys){if(t<=keys[0][0])return keys[0][1];for(let i=0;i<keys.length-1;i++){const[a,p]=keys[i],[b,q]=keys[i+1];if(t<=b){const u=ss(t,a,b);return[mix(p[0],q[0],u),mix(p[1],q[1],u),mix(p[2],q[2],u)]}}return keys[keys.length-1][1]}
function drawSutil(c,t,h,o){const qq=pkQ(),sc=PKS*qq[2];const grip=pr(h[0]-130,h[1]-150,h[2]+150);
  // move Pak Kantong's right hand to the grip is approximated by drawing the handle to his hand
  const R=o.R;const hx=qq[0]+R.x*sc,hy=qq[1]+R.y*sc,hd=pr(...h);
  poly(c,[[hx,hy],[hd[0]-30*hd[2],hd[1]-10*hd[2]]],null,INK,13*hd[2],0);poly(c,[[hx,hy],[hd[0]-30*hd[2],hd[1]-10*hd[2]]],null,'#d6dde2',7*hd[2],0);
  el(c,hd[0],hd[1],46*hd[2],14*hd[2],'#cfd6da',INK,4*hd[2]);for(let k=-2;k<=2;k++)el(c,hd[0]+k*14*hd[2],hd[1],3*hd[2],2*hd[2],INK)}
function drawRack(c,t,s){const k=cl(s.rack,0,1.3),X=WJ.x-40,Z=WJ.z+30,Y=TOPY-34,Rr=(WJ.r-10)*k;const p=(x,z)=>{const q=pr(X+x,Y,Z+z);return[q[0],q[1]]};
  const arc=[];for(let i=0;i<=24;i++){const a=Math.PI*i/24;arc.push(p(-Rr*Math.cos(a)*.9,Rr*Math.sin(a)*.6))}const sc=pr(X,Y,Z)[2];
  c.save();poly(c,arc,null,INK,7*sc,0);poly(c,arc,null,'#e6ecef',4*sc,0);for(let j=1;j<6;j++){const z=Rr*.6*j/6,hw=Rr*.9*Math.sqrt(1-(j/6)**2);const a=p(-hw,z),b=p(hw,z);poly(c,[a,b],null,'#e6ecef',3*sc,0)}
  for(let j=-3;j<=3;j++){const x=Rr*.9*j/4,hz=Rr*.6*Math.sqrt(Math.max(0,1-(j/4)**2));poly(c,[p(x,0),p(x,hz)],null,'#e6ecef',3*sc,0)}poly(c,[p(-Rr*.9,0),p(Rr*.9,0)],null,'#e6ecef',4*sc,0);c.restore()}
function drips(c,t,s){const go=(t0,t1,src,sd,rate=6)=>{if(t<t0)return;seed(sd);const n=Math.floor((Math.min(t,t1)-t0)*rate)+1;for(let i=0;i<n;i++){const tb=t0+i/rate+R(.08);if(tb>t)continue;const o=src(tb),dt=t-tb,y=o[1]+1400*dt*dt;
      const surf=TOPY-20;if(y<surf){const q=pr(o[0]+R(-12,12),y,o[2]);el(c,q[0],q[1],4*q[2],6*q[2],'#ffcf4a',INK,1.5*q[2])}else{const tf=Math.sqrt(Math.max(0,(surf-o[1])/1400)),age=dt-tf;if(age<.7)rings3(c,o[0]+OX,surf,o[2],t,tb+tf,.25)}}};
  const a8=S_(8),d8=E_(8)-a8,k1=a8+.15*d8,k3=a8+.62*d8;
  go(k1+.1,a8+.42*d8+.1,tb=>{const pIn=[WJ.x+20,TOPY-24,WJ.z+20],pUp=[WJ.x+30,TOPY-150,WJ.z+10];return kf3(tb,[[a8,pUp],[k1,pIn],[a8+.42*d8,pUp]])},11,7);
  if(s.rack>.5){const b9=WD(9,'rak')+1.4;go(b9,S_(11),()=>[WJ.x-40,TOPY-50,WJ.z+20],12,4);go(S_(10)-.2,S_(11),()=>[WJ.x-70,TOPY-50,WJ.z+50],13,3)}}
function strainStep(c,t,s){const a=S_(15),pour=ss(t,a+.3,a+.7)*(1-ss(t,WD(15,'diganti')-.4,WD(15,'diganti')-.1)),fresh=ss(t,WD(15,'diganti')-.2,WD(15,'diganti')+.2)*(1-ss(t,E_(15)+.1,E_(15)+.5));
  const J=[WJ.x+280,0,WJ.z-120];shade(c,J[0]+OX,J[2],70,30,.4);spr(c,'jerigen',J[0]+OX,0,J[2],.55,.5,1);
  if(pour>.02){const top=pr(J[0]-10,-200,J[2]),src=pr(WJ.x+60,TOPY-120,WJ.z-40);c.save();c.globalAlpha=pour;poly(c,[[src[0],src[1]],[top[0],top[1]]],null,'#2a1a0e',14*top[2],0);el(c,top[0],top[1],50*top[2],14*top[2],'#c9ccd2',INK,4*top[2]);for(let k=-2;k<=2;k++)el(c,top[0]+k*16*top[2],top[1],3*top[2],2*top[2],INK);c.restore()}
  if(fresh>.02){const b=pr(WJ.x+70,TOPY-200,WJ.z-30);c.save();c.globalAlpha=fresh;spr(c,'botol',WJ.x+70+OX,TOPY-150,WJ.z-30,.5,.5,1,{rot:2.2});const m=pr(WJ.x+40,TOPY-24,WJ.z);poly(c,[[b[0]-40*b[2],b[1]+30*b[2]],[m[0],m[1]]],null,'#f6c64a',10*b[2],0);c.restore()}}
function people(c,t,s){// runner in the rain
  if(t>S_(2)&&t<S_(3)+.5){const u=lin(t,WD(2,'pembeli')-.2,E_(2)+.6),X=mix(380,-1500,u*u),Z=-520;person(c,'p1',X+OX,Z,t,{walk:1,flip:1,s:.92});if(u<.9){const q=pr(X-OX*0,-560,Z);}}
  // queue in the afternoon, then gone in the dark, back with the lamp
  if(t>S_(11)-.3&&t<S_(16)+.4){const al=1-ss(t,S_(16),S_(16)+.4),ks=['p2','p4','p3','p1'];for(let k=3;k>=0;k--){const ar=S_(11)+.2+k*.45,u=ss(t,ar,ar+1.2),X=mix(1500,660+k*30,u),Z=-420+k*150;c.save();c.globalAlpha=al;person(c,ks[k],X,Z,t,{walk:u<.98,flip:1,s:k==2?.72:.9});c.restore();
      if(k==0&&t>WD(12,'beli')-.3&&t<E_(12)){const q=pr(X,-620,Z);c.save();c.font='800 70px Baloo';c.fillStyle='#ffd23c';c.strokeStyle=INK;c.lineWidth=10;c.strokeText('!',q[0]-10,q[1]);c.fillText('!',q[0]-10,q[1]);c.restore()}}}
  if(t>WD(17,'kelihatan')-.2){for(let k=2;k>=0;k--){const ar=WD(17,'kelihatan')+k*.4,u=ss(t,ar,ar+1.3),X=mix(-1700,[-60,-150,-250][k],u),Z=[-430,-330,-230][k],ks=['p3','p2','p4'];person(c,ks[k],X,Z,t,{walk:u<.98,s:k==0?.72:.9})}}}
function motor(c,t,s){const a=S_(5)-.1,u=lin(t,a,a+1.5);if(u<=0||u>=1.6)return;const X=mix(-1700,1900,u),Z=-720;
  if(u<1){const q=P3(X,0,Z);CAM.ap=6;spr(c,'motor',X,Math.sin(t*30)*4,Z,.9,.5,1)}
  seed(61);for(let i=0;i<22;i++){const tb=a+R(1.4),age=t-tb;if(age<0||age>1.8)continue;const X0=mix(-1700,1900,lin(tb,a,a+1.5))-200;spr(c,'puff',X0-age*80,-60-age*120,Z+R(-60,60),.9+age*1.4,.5,.6,{al:.75*(1-age/1.8)})}}
function lampG(c,t,s){if(s.lamp<.01)return;const k=cl(s.lamp,0,1.3),Y=mix(-900,-740,cl(k,0,1)),X=40,Z=-140,sw=Math.sin(t*3)*.08*(1-ss(t,WD(17,'lampu')+.5,WD(17,'lampu')+3)),bx=X+Math.sin(sw)*160;
  const top=pr(X,-900,Z),b=pr(bx,Y,Z);poly(c,[[top[0],top[1]],[b[0],b[1]]],null,INK,4*b[2],0);
  if(s.glow>0){c.save();c.globalCompositeOperation='lighter';c.fillStyle=rg(c,b[0],b[1]+20*b[2],10,560*b[2],[[0,`rgba(255,220,140,${.5*s.glow})`],[.4,`rgba(255,180,90,${.18*s.glow})`],[1,'rgba(255,160,80,0)']]);c.fillRect(0,0,W,H);c.restore()}
  el(c,b[0],b[1]+26*b[2],24*b[2],30*b[2],s.glow>.3?'#fff6c8':'#e8e2d0',INK,4*b[2]);rr(c,b[0]-12*b[2],b[1]-4*b[2],24*b[2],14*b[2],3,'#9aa0a6',INK,3*b[2]);
  if(s.glow>.3)for(let i=0;i<4;i++){const a=t*(3+i)+i*1.6,x=b[0]+Math.cos(a)*(80+i*20)*b[2],y=b[1]+Math.sin(a*1.3)*50*b[2];el(c,x,y,7*b[2],4*b[2],'#d8c8a8');c.globalAlpha=.6;el(c,x-6*b[2],y-4*b[2],6*b[2],3*b[2],'#fff',null,0,Math.sin(t*60))
    ;el(c,x+6*b[2],y-4*b[2],6*b[2],3*b[2],'#fff',null,0,-Math.sin(t*60));c.globalAlpha=1}}
function nightG(c,t,s,o){if(s.night<.01)return;const lit=s.glow,b=pr(40,-760,-140);
  c.save();const d=.94*s.night;c.fillStyle=`rgba(8,12,34,${d})`;
  if(lit>0){c.globalCompositeOperation='source-over';const g=rg(c,b[0],b[1]+260*b[2],60*b[2],mix(1400,760,lit)*b[2],[[0,`rgba(8,12,34,${d*(1-.88*lit)})`],[.55,`rgba(8,12,34,${d*(1-.45*lit)})`],[1,`rgba(8,12,34,${d})`]]);c.fillStyle=g}
  c.fillRect(0,0,W,H);c.restore();
  // only his eyes in the dark beat
  if(lit<.5&&s.night>.6){const qq=pkQ(),sc=PKS*qq[2],bl=blinkG(t)||(Math.abs(t-(WD(16,'gelap')+.2))<.08?1:0);for(const sx of[-1,1]){const x=qq[0]+sx*60*sc,y=qq[1]-80*sc;el(c,x,y,41*sc,(50*(1-.94*bl)+.5)*sc,'#fffaf0');el(c,x+(o.look?o.look[0]*15:0)*sc,y+4*sc,15*sc,18*sc*(1-bl),'#160d10')}}}
function stamps(c,t){for(const[i,txt]of[[4,'GEROBAK'],[7,'ETALASE'],[10,'TIRISAN'],[13,'GORENG 2X']]){const a=WD(i,'namanya')+.25,b=E_(i)+.55;if(t<a-.05||t>b)continue;const p=back(t,a,a+.35,2.2),al=lin(t,a-.05,a+.05)*(1-lin(t,b-.15,b));
  c.save();c.globalAlpha=al;c.translate(540,560);c.rotate(-.05);c.scale(.5+.5*p,.5+.5*p);c.textAlign='center';c.lineJoin='round';c.font='800 52px Baloo';c.strokeStyle=INK;c.lineWidth=14;c.strokeText('INI NAMANYA',0,-126);c.fillStyle='#fffaf0';c.fillText('INI NAMANYA',0,-126);
  c.font='800 150px Baloo';c.lineWidth=30;c.strokeStyle='rgba(30,14,10,.55)';c.strokeText(txt,0,14);c.lineWidth=24;c.strokeStyle=INK;c.strokeText(txt,0,0);c.fillStyle='#ffd23c';c.fillText(txt,0,0);c.restore()}}
function clockG(c,t,s){const a=S_(11)+.2,b=S_(12)+.4;if(t<a||t>b)return;const al=lin(t,a,a+.2)*(1-lin(t,b-.2,b)),im=MIP.jam[0];c.save();c.globalAlpha=al;c.translate(160,640);c.rotate(Math.sin(t*20)*.05);c.drawImage(im,-110,-110,220,220);
  const r=(t-a)*9;c.strokeStyle=INK;c.lineCap='round';c.lineWidth=9;c.beginPath();c.moveTo(0,0);c.lineTo(Math.sin(r)*70,-Math.cos(r)*70);c.stroke();c.lineWidth=12;c.beginPath();c.moveTo(0,0);c.lineTo(Math.sin(r/12)*48,-Math.cos(r/12)*48);c.stroke();c.restore();
  // sweat drops on Pak Kantong
  const qq=pkQ(),sc=PKS*qq[2];for(let k=0;k<2;k++){const u=((t-a)*1.4+k*.5)%1;el(c,qq[0]+(150+k*30)*sc,qq[1]+(-200+u*120)*sc,10*sc,15*sc,'#bfe6ff',INK,3)}}
// captions: 1-4 words, keywords yellow, top area
const KEY=new Set(['wajan','selamat','gorengan','hujan','mati','kabur','atap','roda','gerobak','debu','lalat','kaca','etalase','ngembeng','minyak','lembek','rak','kawat','tirisan','sore','antrean','setengah','matang','lagi','dua','kali','hitam','pahit','disaring','gosong','magrib','gelap','lampu','kuning','laris','malam','bakwan','tahu','isi','komen','follow','kantong','kiri']);
let CAPG=[];
function buildCaps(){CAPG=[];for(const s of WT){let cur=[];const flush=()=>{if(cur.length){CAPG.push([cur[0][1],cur[cur.length-1][2]+.12,cur.map(x=>x[0])]);cur=[]}};
  for(const w of s.w){cur.push(w);if(cur.length>=3||/[,.?!]$/.test(w[0]))flush()}flush()}
  for(let i=0;i<CAPG.length-1;i++)CAPG[i][1]=Math.min(CAPG[i][1],CAPG[i+1][0]-.02)}
function capG(c,t){for(const[a,b,ws]of CAPG){if(t<a-.03||t>b)continue;const s=.7+.3*back(t,a-.03,a+.14,2.6),al=lin(t,a-.03,a+.04)*(1-lin(t,b-.1,b-.035));c.save();c.globalAlpha=al;c.translate(540,300);c.scale(s,s);c.rotate(-.012);c.lineJoin='round';
  c.font='800 104px Baloo';c.textAlign='left';const parts=ws.map(w=>[w+' ',KEY.has(w.toLowerCase().replace(/[^a-z]/g,''))]),tw=parts.reduce((q,[x])=>q+c.measureText(x).width,0)-c.measureText(' ').width;if(tw>960){const f=960/tw;c.scale(f,f)}
  for(const p of[0,1,2]){let x=-tw/2;for(const[s0,h]of parts){const y=p==0?10:0;if(p<2){c.strokeStyle=p?INK:'rgba(30,14,10,.55)';c.lineWidth=p?24:28;c.strokeText(s0.trim(),x,y)}else{c.fillStyle=h?'#ffd23c':'#fffaf0';c.fillText(s0.trim(),x,y)}x+=c.measureText(s0).width}}c.restore()}}
// sky, beams, fg leaf (same as film25.js)
function sky25(c){c.save();c.imageSmoothingQuality='medium';const sh=-CAM.a*1050-CAM.x*.05;c.translate(540+sh,CAM.hz);c.scale(1.5,1.5);const m=MIP.sky25[1];c.drawImage(m,-750,-1085,1500,2200);c.restore();c.fillStyle=lg(c,0,0,0,CAM.hz-60,[[0,'rgba(84,178,208,.9)'],[.45,'rgba(120,190,190,.5)'],[1,'rgba(255,220,160,0)']]);c.fillRect(0,0,W,CAM.hz)}
const init0g=init;async function init25(){await init0g();WT=await(await fetch('waktu_gorengan.json')).json();buildWorld();buildPak25();const s0=ART.sky;MIP.sky25=[s0];mips('sky25',s0,3);
  seed(12);mips('fgsharp',paint(900,1100,c=>{for(let i=0;i<8;i++)leaf(c,60,1090,R(600,1000),-1.65+i*.19,R(.4,1),R(60,90),['#2f5a35','#457a3c','#264a30','#5b8a45'][i%4],'#a9c066')},{passes:[[18,1.4,14],[8,1,16]]}));
  buildG();buildCaps();return 1}
