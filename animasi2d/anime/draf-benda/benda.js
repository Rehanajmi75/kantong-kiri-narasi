// ===== Gambar kunci genre "rahasia benda sehari-hari", Pak Kantong 2.5D. Semua dari kode, tanpa gambar AI. =====
const KB={},SIAP={};
async function mulai(n){await init0g();buildWorld();buildPak25();const s0=ART.sky;MIP.sky25=[s0];mips('sky25',s0,3);if(SIAP[n])SIAP[n]()}
const lok=(X,Y,Z,PX,PZ,S)=>{const q=P3(PX,-345*S,PZ),p=P3(X,Y,Z),s=S*q[2];return{x:(p[0]-q[0])/s,y:(p[1]-q[1])/s}};
const dw=(c,X,Y,Z,f)=>{const q=P3(X,Y,Z);c.save();c.translate(q[0],q[1]);c.scale(q[2],q[2]);f(c);c.restore()};
// benda lukis: warna lewat paint(), garis tepi digambar terpisah supaya tetap tajam dan tidak tembus benda di depannya
function benda(key,w,h,fn,o={}){
  const mk=(c,ink)=>{const g=(path,f,lw,s)=>{if(ink){if(f){c.globalCompositeOperation='destination-out';path(c,'#000');c.globalCompositeOperation='source-over'}if(lw&&!s)path(c,null,INK,lw)}else{if(f)path(c,f);if(s)path(c,null,s,lw)}};
    return{ink,c,rr:(x,y,w,h,r,f,lw=6,s)=>g((c,F,S,L)=>rr(c,x,y,w,h,r,F,S,L),f,lw,s),el:(x,y,a,b,f,lw=6,s,rot=0)=>g((c,F,S,L)=>el(c,x,y,a,b,F,S,L,rot),f,lw,s),
      pth:(d,f,lw=6,s)=>g((c,F,S,L)=>pth(c,d,F,S,L),f,lw,s),poly:(p,f,lw=6,s,cl=1)=>g((c,F,S,L)=>poly(c,p,F,S,L,cl),f,lw,s),
      pipa:(d,w,f)=>{pth(c,d,null,INK,w+12);pth(c,d,null,f,w)},txt:(s,x,y,px,f,st)=>{if(!ink)return;c.font=`800 ${px}px Baloo`;c.textAlign='center';if(st){c.strokeStyle=st;c.lineWidth=px*.18;c.lineJoin='round';c.strokeText(s,x,y)}c.fillStyle=f;c.fillText(s,x,y)}}};
  const ik=cv(w,h),z=ik.getContext('2d');fn(mk(z,true));seed(o.sd||5);
  const p=paint(w,h,c=>{fn(mk(c,false))},{passes:o.passes||[[11,1.3,11],[5,1,13]],flow:o.flow});p.getContext('2d').drawImage(ik,0,0);ART[key]=p;mips(key,p,4);return p}
const taruh=(c,key,X,Y,Z,s=1,ax=.5,ay=1,o)=>spr(c,key,X,Y,Z,s,ax,ay,o);
function akhir(c,k=.2){c.drawImage(vig,0,0,W,H)}
const hati=(c,x,y,s,f)=>{c.save();c.translate(x,y);c.scale(s,s);pth(c,'M0 10 C-20 -14 -8 -26 0 -12 C8 -26 20 -14 0 10Z',f,INK,4);c.restore()};
const wavy=(c,x,y,h,f,w,n=1)=>pth(c,`M${x} ${y} q${14*n} ${-h/6} 0 ${-h/3} q${-14*n} ${-h/6} 0 ${-h/3} q${14*n} ${-h/6} 0 ${-h/3}`,null,f,w);

// ---------------------------------------------------------------- 41 WC
SIAP.wc=()=>{
  ART.dKM=paint(1500,1400,c=>{for(let y=0;y<14;y++)for(let x=0;x<15;x++){const b=y>8;c.fillStyle=b?['#5fb3b0','#6cbcb8','#56a8a6'][(x*3+y*5)%3]:['#e9efe2','#f3f3e6','#e2ebdf'][(x*7+y*3)%3];c.fillRect(x*100,y*100,100,100)}
    
    c.fillStyle=lg(c,0,0,1500,0,[[0,'rgba(255,225,160,.35)'],[.5,'rgba(255,255,255,0)'],[1,'rgba(40,60,90,.28)']]);c.fillRect(0,0,1500,1400)},{passes:[[16,1.2,9],[8,1,10]],flow:()=>0});{const z=ART.dKM.getContext('2d');z.strokeStyle='rgba(110,135,128,.6)';z.lineWidth=4;for(let i=0;i<=15;i++){z.beginPath();z.moveTo(i*100,0);z.lineTo(i*100,1400);z.moveTo(0,i*100);z.lineTo(1500,i*100);z.stroke()}rr(z,-5,880,1510,26,0,'#e0a03a',INK,4)}
  tile('lt',paint(512,512,c=>{for(let y=0;y<4;y++)for(let x=0;x<4;x++){c.fillStyle=(x+y)%2?'#c9b48c':'#e6d8b6';c.fillRect(x*128,y*128,128,128)}c.strokeStyle='rgba(110,85,60,.6)';c.lineWidth=5;for(let i=0;i<5;i++){c.strokeRect(i*128,-5,128,530);c.strokeRect(-5,i*128,530,128)}},{passes:[[12,1.2,9],[6,1,10]]}),1.5);
  ART.tanah=paint(1300,760,c=>{c.fillStyle=lg(c,0,0,0,760,[[0,'#8a5a36'],[.3,'#9c6a40'],[.65,'#7a4b2c'],[1,'#573420']]);c.fillRect(0,0,1300,760);for(let i=0;i<9;i++)pth(c,`M0 ${90+i*80} q325 ${R(-40,40)} 650 0 t650 0`,null,i%2?'rgba(60,32,18,.3)':'rgba(214,160,104,.3)',R(10,26));
    for(let i=0;i<70;i++){const x=R(1300),y=R(60,750),r=R(8,30);el(c,x+3,y+4,r,r*.75,'rgba(45,24,14,.6)');el(c,x,y,r,r*.75,['#b9a184','#a48a6c','#cbb596','#8f7a62'][i%4])}},{passes:[[16,1.3,13],[8,1,15]]});
  benda('kloset',560,520,p=>{ // potongan samping; asal (0,520) = lantai
    p.rr(26,40,128,270,18,'#f7f6ee');p.rr(14,20,152,40,12,'#ffffff');p.rr(70,6,40,18,8,'#c9d2d8',5);
    p.pth('M150 300 L470 300 C470 400 400 440 372 470 L372 514 L96 514 L96 440 C96 400 118 380 150 372Z','#f7f6ee');
    p.pth('M206 304 L452 304 C446 372 398 396 362 420 C330 440 292 436 276 412 C262 388 236 376 214 372Z','#dfe6e4',5);
    p.pth('M232 360 L424 360 C404 386 384 400 356 416 C330 430 298 428 282 404 C272 384 252 372 232 360Z','#46b4e4',5);
    p.pth('M246 366 q80 12 160 0',null,5,'#c9f0ff');
    p.rr(150,280,336,26,13,'#e8a13a');p.pth('M150 284 C120 200 130 90 168 70 L190 76 C168 120 172 220 184 282Z','#f0b452')},{sd:3});
  benda('embergayung',330,330,p=>{p.pth('M40 110 L290 110 L262 322 L68 322Z','#2f8fd6');p.el(165,110,125,34,'#1f6fae');p.el(165,114,108,25,'#8fdcf0',4);p.pth('M62 210 L268 210',null,7,'#8cc8f4');p.pth('M196 92 L300 20 L318 40 L222 112Z','#f2694f',5);p.pth('M120 78 q50 -24 100 0 l-10 56 q-40 16 -80 0Z','#ff8468',5);p.el(170,78,50,14,'#c9432f',4)});
  benda('rakwc',420,470,p=>{p.rr(60,10,300,330,24,'#8a5c37');p.rr(84,34,252,282,14,'#bfe4ea',5);p.poly([[120,60],[180,60],[110,240],[110,120]],'rgba(255,255,255,.8)',0);p.rr(20,400,380,26,8,'#a9744a');p.rr(60,330,56,72,10,'#f2694f',5);p.rr(72,312,32,22,5,'#fff3df',4);p.rr(150,346,46,56,8,'#f6c445',5);p.pth('M250 402 L258 330 L300 330 L306 402Z','#7cc4b8',5);p.pth('M268 334 L252 270',null,9,'#e0483a');p.pth('M288 334 L300 276',null,9,'#3f7fd0')});
  benda('jendelaKM',360,300,p=>{p.rr(10,10,340,280,10,'#8a5c37');p.rr(34,34,292,232,4,'#9fdcec',5);for(let i=0;i<5;i++)p.rr(34,40+i*46,292,30,4,i%2?'#d8f2f4':'#c2e8ee',4)})};
KB.wc=(c,t)=>{CAM.f=1300;CAM.hz=560;CAM.y=-640;CAM.ap=5;CAM.focus=1240;orbit(0,0,1300,.0);
  c.fillStyle='#d9e6da';c.fillRect(0,0,W,H);quad3(c,ART.dKM,-900,520,900,520,-1500,10,60);
  taruh(c,'jendelaKM',250,-890,515,1.0,.5,.5);taruh(c,'rakwc',-120,-620,512,.95,.5,.5);
  c.save();c.beginPath();c.rect(0,0,W,P3(0,0,-150)[1]);c.clip();plane(c,'lt',0,0,1822);c.restore();
  {const a=P3(0,0,520)[1];c.fillStyle=lg(c,0,a-14,0,a+60,[[0,'rgba(60,50,40,.45)'],[1,'rgba(60,50,40,0)']]);c.fillRect(0,a-6,W,70)}
  // cahaya jendela
  c.save();c.globalCompositeOperation='screen';c.fillStyle=lg(c,850,300,300,1200,[[0,'rgba(255,236,170,.34)'],[1,'rgba(255,220,140,0)']]);poly(c,[[720,180],[960,180],[620,1260],[120,1260]],c.fillStyle);c.restore();
  shade(c,-20,250,100,40,.3);taruh(c,'embergayung',-30,0,250,.72,.5,.98);
  // tanah terpotong
  const Z=-150;quad3(c,ART.tanah,-520,Z,520,Z,0,620,20);
  dw(c,0,0,Z,c=>{rr(c,-500,-8,1000,30,2,'#d9c9a4',INK,6);
    // tangki septik
    const tk=()=>{rr(c,-10,190,420,330,12,'#a7a59c',INK,8);rr(c,20,222,360,268,6,'#4b3a30',INK,5);c.save();c.beginPath();c.rect(23,225,354,262);c.clip();
      c.fillStyle='#7f9a86';c.fillRect(20,290,360,200);c.fillStyle=lg(c,0,410,0,490,[[0,'#6d4b2c'],[1,'#4a2f1c']]);pth(c,'M20 426 q60 -26 120 -4 t120 4 t120 -8 L380 492 L20 492Z',c.fillStyle);pth(c,'M20 286 q30 -12 60 0 t60 0 t60 0 t60 0 t60 0 t60 0 L380 304 L20 304Z','#a98a55');
      seed(8);for(let i=0;i<16;i++)el(c,R(40,365),R(315,410),R(4,10),R(4,10),'rgba(220,235,215,.35)','rgba(240,250,235,.75)',2.5);c.restore();
      rr(c,196,260,18,170,3,'#8d8b83',INK,5);rr(c,120,172,110,24,6,'#c4c1b6',INK,6)};tk();
    // pipa udara
    const pd='M352 224 L352 178 Q352 150 384 150 L418 150 Q448 150 448 118 L448 -1500';pth(c,pd,null,INK,46);pth(c,pd,null,'#e9e6dc',34);pth(c,pd,null,'rgba(120,120,110,.4)',8);
  });
  // bau yang tertahan
  const bau=()=>dw(c,0,0,Z,c=>{for(const[x,y,h]of[[-376,215,96],[-364,100,96],[-250,276,20],[-120,284,20]])if(h>50)wavy(c,x,y,h,'#9fd35a',9);for(const x of[-260,-150,-40])pth(c,`M${x} 272 q12 -12 24 0 t24 0 t24 0`,null,'#9fd35a',8)});
  shade(c,-250,-60,220,40,.3);taruh(c,'kloset',-198,0,Z,1,.5,.99);
  // leher angsa tembus pandang di atas badan kloset
  dw(c,-198-280,-515,Z,c=>{const d='M316 408 C262 446 226 440 204 412 C182 384 168 372 148 384 C118 400 108 430 108 470 L108 725 Q108 777 160 781 L512 801';pth(c,d,null,INK,66);pth(c,d,null,'#e9f4f4',52);pth(c,'M150 392 C122 410 110 436 108 470 L108 725 Q108 777 160 781 L512 801',null,'#5a4636',36);pth(c,'M322 398 C262 446 226 440 204 412 C190 394 180 386 168 384',null,'#46b4e4',38);pth(c,'M292 420 C256 434 230 428 212 404',null,'#d5f5ff',8)});bau();
  const PX=165,PZ=20,S=.98;shade(c,PX+20,PZ-10,190,56,.38);const g=lok(-150,-230,-60,PX,PZ,S);
  pakW(c,PX,0,PZ,S,{yaw:-.24,pit:.14,tilt:.03,mouth:.85,brow:1,look:[-.35,.15],blink:0,legs:1,R:{x:g.x,y:g.y+40,a:-1.95,p:'point',b:44},L:{x:222,y:-110,a:.3,p:'open',b:-54,f:-1}});
  // gas keluar lewat atas
  dw(c,448,-1000,Z,c=>{});akhir(c)};

// ---------------------------------------------------------------- 42 rumah panggung
SIAP.panggung=()=>{
  benda('rumah',1240,1260,p=>{const w='#a9683a',w2='#8d5330';
    // tiang belakang
    for(const x of[250,520,760,990])p.rr(x,760,40,400,4,'#5a3825',5);
    p.rr(120,742,1000,40,4,'#6b4128');
    // dinding papan
    p.rr(170,420,900,330,4,w);for(let i=0;i<15;i++)p.pth(`M${230+i*60} 424 V746`,null,5,i%2?w2:'#c98a55');
    for(const x of[250,840]){p.rr(x,480,150,170,4,'#4a2c1c');p.rr(x-46,478,50,174,3,'#d9a24e');p.rr(x+146,478,50,174,3,'#d9a24e');for(let i=0;i<4;i++){p.pth(`M${x-40} ${502+i*38} h38`,null,5,'#9c6a2e');p.pth(`M${x+152} ${502+i*38} h38`,null,5,'#9c6a2e')}p.rr(x+18,498,114,130,3,'#ffdf8f',4)}
    p.rr(540,466,170,284,4,'#4a2c1c');p.rr(556,484,138,266,3,'#2f6f66');p.pth('M625 486 V748',null,6,'#1f4f4a');p.el(642,620,7,7,'#f0c65a',3);
    // teras dan pagar
    p.rr(96,720,1048,34,4,'#c98a55');for(let i=0;i<17;i++)if(i<7||i>9)p.rr(118+i*60,636,16,88,3,'#d9a24e',4);p.rr(96,620,462,20,4,'#e0b062',5);p.rr(700,620,444,20,4,'#e0b062',5);
    // atap
    p.pth('M30 440 L330 90 L300 40 L360 70 L880 70 L940 40 L910 90 L1210 440Z','#7a4a33',7);for(let r=0;r<8;r++){const y=100+r*42,k=(y-90)/350;p.pth(`M${330-300*k} ${y} L${910+300*k} ${y}`,null,9,r%2?'#5d3726':'#a06a48')}for(let i=0;i<26;i++){const u=i/25;p.pth(`M${345+u*550} 92 L${60+u*1120} 430`,null,4,'rgba(50,28,18,.35)')}p.pth('M620 170 L700 330 L540 330Z','#d9a24e',6);p.pth('M620 200 L620 330 M580 262 H660',null,6,'#8d5330')},{sd:9});
  benda('tiang',190,470,p=>{p.rr(64,4,62,376,5,'#b5763f',7);p.pth('M80 10 V374',null,9,'#d9a05e');p.pth('M112 10 V374',null,6,'#7d4c28');p.pth('M8 460 L26 392 Q30 378 48 376 L142 376 Q160 378 164 392 L182 460 Q95 470 8 460Z','#b4bab2',8);p.pth('M36 392 Q94 382 152 392',null,8,'#e6e9e0');p.pth('M34 440 q22 -14 44 0 M100 424 q22 10 46 0',null,5,'#828a82');for(let i=0;i<7;i++)p.el(30+i*22,452-(i%2)*8,9,5,'#7fa05c',0)},{flow:()=>1.57});
  benda('batu',360,200,p=>{p.pth('M16 184 L44 60 Q60 34 100 30 L262 28 Q300 34 314 62 L346 184 Q180 204 16 184Z','#aab0a8',8);p.pth('M60 62 Q180 44 300 62',null,10,'#dfe3da');p.pth('M60 150 q50 -30 90 0',null,7,'#7f877f');p.pth('M200 120 q40 20 90 0',null,7,'#8c948b');for(let i=0;i<14;i++)p.el(50+i*20,176-(i%3)*16,12,7,i%2?'#7fa05c':'#8f9a8a',0)});
  benda('tiangbesar',150,560,p=>{p.rr(22,4,106,550,8,'#b5763f',8);p.pth('M46 10 V548',null,14,'#d9a05e');p.pth('M104 10 V548',null,9,'#7d4c28');p.pth('M72 60 q20 40 0 90 t4 120 t-6 140',null,5,'#8d5330');p.rr(4,150,142,46,8,'#8a5c37',7);p.el(75,173,14,14,'#e0b062',5)},{flow:()=>1.57});
  benda('ayam',220,210,p=>{p.pth('M62 120 C20 90 20 50 34 36 C54 70 70 74 92 82Z','#7a2f1c',5);p.pth('M60 110 C70 70 120 72 140 60 C150 30 190 30 190 62 C190 110 170 160 116 162 C80 162 58 146 60 110Z','#e08a3a',6);p.pth('M88 108 q34 -10 50 14 q-28 26 -56 8Z','#b85f28',5);p.pth('M158 40 q4 -20 14 -8 q10 -16 14 4 q12 -4 6 14Z','#e0483a',4);p.pth('M190 58 L212 66 L190 74Z','#f6c445',4);p.el(174,58,6,6,'#241612',0);p.pth('M108 162 L104 198 M128 160 L130 198 M92 200 h22 M118 200 h22',null,6,'#d98a2a')});
  benda('tanggakayu',300,520,p=>{p.poly([[70,6],[104,6],[60,512],[14,512]],'#b5763f');p.poly([[196,6],[230,6],[286,512],[240,512]],'#b5763f');for(let i=0;i<6;i++){const y=60+i*78,k=i/6;p.rr(72-k*46,y,156+k*92,26,5,'#dba761')}})};
function air(c,t,Z0,Z1){const y0=P3(0,0,Z1)[1],y1=P3(0,0,Z0)[1];const L=(y,s,o)=>{let d=`M-20 ${y}`;for(let i=0;i<9;i++)d+=` q${35} ${s*(i%2?1:-1)} 70 0 q35 ${-s*(i%2?1:-1)} 70 0`;return d};c.save();c.beginPath();c.moveTo(-20,y0);for(let x=-20;x<=1100;x+=20)c.lineTo(x,y0+Math.sin(x*.02+1)*5);for(let x=1100;x>=-20;x-=20)c.lineTo(x,y1+Math.sin(x*.013)*16);c.closePath();c.fillStyle=lg(c,0,y0,0,y1,[[0,'#d8c79a'],[.35,'#a9a676'],[1,'#6f8f7c']]);c.fill();c.strokeStyle='#4f5a44';c.lineWidth=6;c.stroke();c.clip();
  seed(23);for(let i=0;i<34;i++){const v=R(),y=mix(y0+8,y1-8,v),x=R(-40,1080),l=mix(50,170,v);pth(c,`M${x} ${y} q${l/4} ${-7} ${l/2} 0 t${l/2} 0`,null,i%3?'rgba(255,248,215,.75)':'rgba(70,95,80,.5)',mix(3,7,v))}c.restore()}
KB.panggung=(c,t)=>{CAM.f=1300;CAM.hz=880;CAM.y=-560;CAM.ap=7;CAM.focus=1300;orbit(0,0,1300,.03);skyG(c,t,0,0);
  plane(c,'lawn',-1900,-1400,9000);c.fillStyle=lg(c,0,CAM.hz-60,0,CAM.hz+160,[[0,'rgba(255,224,160,0)'],[.28,'rgba(255,224,160,.65)'],[1,'rgba(255,224,160,0)']]);c.fillRect(0,CAM.hz-60,W,220);
  for(const[x,z,s,f]of[[-1700,3300,2.2,0],[1500,3000,2.2,1],[2300,2600,2.2,0],[-2500,2900,2.4,1],[300,3500,1.9,0]])spr(c,'tree',x,20,z,s,.5,.98,{flip:f});
  for(const[x,z,s,f]of[[-900,1200,1.1,1],[960,1000,1.05,0]])spr(c,'banana',x,0,z,s,.5,.867,{flip:f});
  air(c,t,-70,760);
  const HX=-120,HZ=70,K=.84;
  taruh(c,'rumah',HX,0,HZ,K,.5,.935);
  c.save();c.globalCompositeOperation='multiply';const q0=P3(HX-420,-370,HZ),q1=P3(HX+420,0,HZ);c.fillStyle=lg(c,0,q0[1],0,q1[1],[[0,'rgba(90,70,80,.5)'],[1,'rgba(200,190,180,.05)']]);c.fillRect(q0[0],q0[1]+16,q1[0]-q0[0],q1[1]-q0[1]-16);c.restore();
  for(const x of[-405,-150,100,400]){const p=P3(HX+x,0,HZ-60);el(c,p[0],p[1]+2,112*p[2]*.86,20*p[2],'rgba(60,80,70,.5)','rgba(255,248,215,.85)',3);taruh(c,'tiang',HX+x,10,HZ-60,.86,.5,.985)}
  dw(c,HX-278,-140,HZ-40,c=>rr(c,-96,-4,192,18,4,'#8a5c37',INK,5));taruh(c,'ayam',HX-278,-140,HZ-44,.8,.5,.97);
  taruh(c,'tanggakayu',HX-52,20,HZ-130,.84,.5,.985);
  // rumput depan
  {const y=P3(0,0,-70)[1];c.save();c.beginPath();c.moveTo(-20,H+20);for(let x=-20;x<=1100;x+=20)c.lineTo(x,y+Math.sin(x*.013)*16-4);c.lineTo(1100,H+20);c.closePath();c.clip();plane(c,'lawn',-1900,-1400,3000);c.restore()}
  const PX=214,PZ=-130,S=.94;pakShadow(c,PX,PZ,S);const g=lok(HX+172,-128,HZ-60,PX,PZ,S);
  // ular bingung
  dw(c,-210,0,-330,c=>{pth(c,'M-90 0 q30 -34 60 -6 t60 -4 q26 -20 20 -60',null,INK,34);pth(c,'M-90 0 q30 -34 60 -6 t60 -4 q26 -20 20 -60',null,'#7fb04c',23);pth(c,'M-84 -4 q28 -28 54 -4 t58 -4',null,'#d5e07a',6);el(c,52,-80,27,20,'#7fb04c',INK,6);el(c,46,-88,8,9,'#fff',INK,3);el(c,64,-88,8,9,'#fff',INK,3);el(c,47,-91,3.5,4,'#241612');el(c,65,-91,3.5,4,'#241612');c.fillStyle='#ffd23c';c.strokeStyle=INK;c.lineWidth=9;c.lineJoin='round';c.font='800 60px Baloo';c.textAlign='center';c.strokeText('?',104,-86);c.fillText('?',104,-86)});
  pakW(c,PX,0,PZ,S,{yaw:-.26,pit:.16,tilt:.04,mouth:.9,brow:1.1,look:[-.4,.3],blink:0,legs:1,R:{x:g.x,y:g.y,a:-2.5,p:'point',b:44},L:{x:224,y:-120,a:.3,p:'open',b:-56,f:-1}});
  foreG(c,t,-100);akhir(c)};

// ---------------------------------------------------------------- 43 helm
SIAP.helm=()=>{buildKota();
  tile('aspal',paint(512,512,c=>{c.fillStyle='#6f7078';c.fillRect(0,0,512,512);for(let i=0;i<420;i++)el(c,R(512),R(512),R(2,8),R(2,6),['#85868e','#5a5b64','#94959b'][i%3])},{passes:[[10,1.2,9],[5,1,10]]}),1.6);
  benda('helm',720,700,p=>{const L='M96 470 C40 210 190 40 380 40 C552 40 640 140 652 258 L556 270 C552 352 562 392 590 410 L672 436 C684 500 640 590 560 604 L300 612 C190 612 118 560 96 470Z';
    p.pth(L,'#e0382f',9);
    // lapisan gabus (EPS) dan busa kain
    p.pth('M140 462 C92 230 220 86 380 84 C512 84 594 160 606 254 L540 264 C534 360 546 404 566 432 L628 454 C634 510 600 560 548 566 L310 574 C220 572 160 530 140 462Z','#fbf6e6',6);
    p.pth('M214 444 C178 270 276 160 384 158 C470 158 530 206 536 266 L512 272 C506 380 520 420 542 452 L566 466 C566 500 546 520 520 522 L330 528 C268 526 226 498 214 444Z','#4a5a78',6);
    p.pth('M250 434 C222 290 300 194 386 192 C450 192 496 226 502 276 C498 384 512 430 536 470 L520 490 L346 494 C296 490 260 474 250 434Z','#2c2633',5);
    if(!p.ink){seed(6);for(let i=0;i<150;i++){const a=R(-3.5,-.35),r=R(238,268);el(p.c,378+Math.cos(a)*r*.93,330+Math.sin(a)*r*.93,R(5,10),R(5,10),i%2?'#e4dcc4':'#ffffff')}}
    // bagian gabus yang sudah gepeng
    p.pth('M330 86 C350 128 416 130 440 90',null,0);p.pth('M318 84 Q384 146 450 92 L450 84 Q384 74 318 84Z','#f0a93c',5);
    // potongan luar utuh di belakang kepala
    p.pth('M96 470 C46 250 150 90 292 52 L276 110 L306 150 L262 212 L282 270 L240 330 L262 392 L226 452 L250 520 L222 596 C150 576 110 530 96 470Z','#e0382f',8);p.pth('M108 380 C104 250 170 140 262 92',null,18,'#ff8a72');p.pth('M96 470 C130 440 190 430 232 440 L244 500 C190 490 140 500 112 520Z','#ffd23c',6);
    // kaca terangkat
    p.pth('M500 250 L462 74 Q470 30 520 22 Q668 30 712 178 Q716 214 680 220 L548 262Z','#a9def0',8);p.pth('M520 60 Q630 72 668 170',null,16,'#f2fcff');p.el(516,238,30,30,'#33343c',7);p.el(516,238,11,11,'#c9d2d8',4);
    // lubang angin
    p.rr(300,44,84,26,12,'#2c2633',6);p.rr(600,470,54,26,10,'#2c2633',6)},{sd:7});
  benda('meja',860,420,p=>{p.rr(20,10,820,60,8,'#c98a55',8);p.pth('M40 28 H820',null,8,'#e6b27a');p.rr(70,70,64,340,4,'#8a5c37',7);p.rr(726,70,64,340,4,'#8a5c37',7);p.rr(120,230,620,40,4,'#a06a42',6)},{flow:()=>0});
  benda('motor',900,620,p=>{for(const x of[170,730]){p.el(x,480,118,118,'#2c2b33',8);p.el(x,480,76,76,'#c9d2d8',6);p.el(x,480,24,24,'#6d6f78',5);for(let i=0;i<8;i++)p.pth(`M${x} 480 L${x+Math.cos(i*.785)*72} ${480+Math.sin(i*.785)*72}`,null,5,'#8d949c')}
    p.pth('M150 340 C210 250 330 250 420 262 L520 268 C560 300 560 390 590 440 L360 452 C330 380 240 360 150 380Z','#2f8fa8',8);p.pth('M590 440 C620 300 640 200 610 110 L680 90 C740 200 740 320 760 400 L690 420 L650 450Z','#2f8fa8',8);p.pth('M176 262 C250 216 400 214 500 240 L500 276 L190 292Z','#3a2e38',7);p.pth('M610 110 L540 84',null,20,'#33343c');p.el(690,150,34,40,'#ffe9a0',6);p.pth('M520 268 L590 440 L650 450',null,10,'#1f6478');p.pth('M206 300 q150 -30 300 -14',null,10,'#8ad0dc');p.rr(40,330,120,40,8,'#8d949c',6)})};
KB.helm=(c,t)=>{CAM.f=1300;OX=0;CAM.hz=830;CAM.y=-560;CAM.ap=7;CAM.focus=1240;orbit(0,0,1300,.03);skyG(c,t,0,0);
  quad3(c,MIP.gedung[0],-5200,6000,5200,6000,0,-2400,48);plane(c,'paving',0,0,4000);quad3(c,MIP.ruko[0],-3000,2300,3000,2300,-1500,0,120);
  for(const[x,z,k,f]of[[-1050,1500,1.35,0],[1250,1650,1.4,1]])spr(c,'tree',x,0,z,k,.5,.98,{flip:f});
  // aspal jalan
  {const y=P3(0,0,420)[1];c.save();c.beginPath();c.rect(0,y,W,H);c.clip();plane(c,'aspal',0,0,3000);c.restore();rr(c,-10,y-10,W+20,18,2,'#d9d3c3',INK,4);const a=P3(-900,0,-420),b=P3(900,0,-420),d=P3(900,0,-470),e=P3(-900,0,-470);for(let i=0;i<5;i++){const u=i*.24-.02,v=u+.14;poly(c,[[mix(a[0],b[0],u),mix(a[1],b[1],u)],[mix(a[0],b[0],v),mix(a[1],b[1],v)],[mix(e[0],d[0],v),mix(e[1],d[1],v)],[mix(e[0],d[0],u),mix(e[1],d[1],u)]],'#f4efe0')}}
  shade(c,330,330,330,70,.4);taruh(c,'motor',330,0,300,.86,.5,.965);
  const TX=-222,TZ=-60;shade(c,TX,TZ,330,70,.4);taruh(c,'meja',TX,0,TZ,.72,.5,.975);
  taruh(c,'helm',TX-12,-286,TZ-10,.72,.5,.885);
  // tali dagu menggantung
  dw(c,TX+40,-300,TZ-20,c=>{pth(c,'M-60 -6 C-70 60 -40 96 -4 110',null,INK,30);pth(c,'M-60 -6 C-70 60 -40 96 -4 110',null,'#3a4560',19);pth(c,'M96 -10 C110 50 96 86 70 104',null,INK,30);pth(c,'M96 -10 C110 50 96 86 70 104',null,'#3a4560',19);rr(c,-14,92,44,40,8,'#e0382f',INK,6);rr(c,44,88,40,36,8,'#c9d2d8',INK,6)});
  const PX=214,PZ=-90,S=.96;pakShadow(c,PX,PZ,S);const g=lok(TX+205,-420,TZ,PX,PZ,S);
  pakW(c,PX,0,PZ,S,{yaw:-.22,pit:.12,tilt:.03,mouth:.8,brow:1,look:[-.35,-.05],blink:0,legs:1,R:{x:g.x,y:g.y,a:-1.4,p:'point',b:40},L:{x:222,y:-110,a:.3,p:'open',b:-54,f:-1}});
  // angin masuk ventilasi
  dw(c,TX-52,-792,TZ-20,c=>{for(let i=0;i<3;i++){const x=i*34,d=`M${x+36} ${-50+i*6} q-8 34 -26 52 m-2 -20 l2 20 l20 -4`;pth(c,d,null,INK,15);pth(c,d,null,'#eafaff',8)}});
  akhir(c)};

// ---------------------------------------------------------------- 44 ATM
SIAP.atm=()=>{buildKota();haze(ART.ruko,'#1b2160',.62);haze(ART.gedung,'#232a6c',.72);for(const k of['ruko','gedung'])mips(k,ART[k],4);{const z=ART.ruko.getContext('2d');for(let i=0;i<8;i++)for(const wx of[40,220])if((i*3+wx)%4!=1){z.fillStyle='rgba(255,206,110,.85)';z.fillRect(i*400+wx+6,96,128,138);z.fillStyle='rgba(60,40,50,.7)';z.fillRect(i*400+wx+66,96,8,138)}mips('ruko',ART.ruko,4)}
  benda('atm',760,1240,p=>{p.rr(30,16,700,176,26,'#f2b632',9);p.rr(56,40,648,128,16,'#1f4f8c',7);p.txt('ATM',380,142,124,'#fff8e4');
    p.rr(60,180,640,1040,16,'#2f78b8',9);p.rr(84,206,592,400,14,'#235d92',6);
    p.rr(130,236,400,270,14,'#10283c',8);p.rr(148,254,364,234,6,'#9fe4ea',0);p.txt('MASUKKAN PIN',330,316,46,'#14506a');for(let i=0;i<6;i++){p.rr(170+i*54,346,44,58,8,'#f7fbf6',5);p.el(192+i*54,375,10,10,'#14506a',0)}p.txt('6 angka',330,462,44,'#e0483a');
    p.rr(560,250,96,30,8,'#14202c',5);p.rr(556,300,104,20,6,'#7be08a',4);p.rr(556,350,104,120,8,'#dfe6e4',5);p.pth('M572 376 h72 M572 400 h60 M572 424 h68',null,6,'#8d949c');
    p.poly([[110,540],[650,540],[690,640],[70,640]],'#4f9fdc',8);for(let r=0;r<3;r++)for(let i=0;i<4;i++)p.rr(212+i*62-r*5,550+r*29,50+r*2,22,5,i==3?['#e0483a','#f6c445','#4fae5a'][r]:'#f4f2ea',4);p.rr(480,560,140,24,6,'#14202c',5);
    p.rr(110,670,540,520,12,'#3a4450',8);p.rr(138,698,484,464,8,'#1b2028',7);
    // brankas baja terbuka
    for(let r=0;r<3;r++){p.rr(150,706+r*152,392,140,4,'#2a313b',5);for(let i=0;i<5;i++)for(let k=0;k<4;k++){p.rr(162+i*74,816+r*152-k*24,66,22,3,['#e58a8a','#7fb8e0','#8ecb8a'][(i+r)%3],4);p.rr(186+i*74,816+r*152-k*24,18,22,0,'#f7f1de',2)}}
    p.pth('M552 690 L720 650 L720 1200 L552 1170Z','#9aa4ae',9);p.pth('M572 716 L700 686 L700 1166 L572 1142Z','#b9c2ca',6);p.el(640,900,42,50,'#5d6772',7);p.el(640,900,14,17,'#dfe6ea',5);for(let i=0;i<4;i++)p.pth(`M640 900 L${640+Math.cos(i*1.57+.7)*52} ${900+Math.sin(i*1.57+.7)*62}`,null,9,'#e9eef0');for(const y of[740,1090])p.rr(556,y,40,46,6,'#6d7782',6)},{sd:4,passes:[[12,1.2,9],[6,1,11]]});
  benda('kartu',330,220,p=>{p.rr(8,8,314,204,24,'#e0483a',8);p.pth('M12 150 C100 90 220 190 318 110 L318 190 Q318 208 300 208 L30 208 Q12 208 12 190Z','#f0843c',0);p.rr(40,66,78,62,10,'#ffd76a',6);p.pth('M40 98 h78 M66 66 v62 M92 66 v62',null,4,'#a8761c');p.txt('KANTONG',212,56,38,'#fff6de');for(let i=0;i<4;i++)p.rr(44+i*64,150,46,14,4,'#fff6de',0)})};
KB.atm=(c,t)=>{CAM.f=1300;OX=0;CAM.hz=800;CAM.y=-600;CAM.ap=8;CAM.focus=1240;orbit(0,0,1300,.03);
  c.fillStyle=lg(c,0,0,0,CAM.hz+60,[[0,'#141a4a'],[.6,'#33337a'],[1,'#7a4f86']]);c.fillRect(0,0,W,CAM.hz+60);
  c.save();quad3(c,MIP.gedung[0],-5200,6000,5200,6000,0,-2400,48);plane(c,'paving',0,0,4000);{const y=P3(0,0,2300)[1];c.save();c.globalCompositeOperation='multiply';c.fillStyle='rgb(96,98,165)';c.fillRect(0,y,W,H);c.restore()}quad3(c,MIP.ruko[0],-3000,2300,3000,2300,-1500,0,120);c.restore();
  // langit bersih lagi di atas gedung, bintang, bulan
  seed(12);for(let i=0;i<70;i++){const x=R(W),y=R(340);el(c,x,y,R(1.5,4),R(1.5,4),'rgba(255,244,205,.9)')}el(c,880,170,62,62,'#fff0bf');el(c,856,156,52,52,'#232865');
  // lampu jendela dan lampion toko
  c.save();c.globalCompositeOperation='screen';for(const[x,y,r]of[[90,900,150],[960,880,190],[700,860,120]])el(c,x,y,r,r,rg(c,x,y,4,r,[[0,'rgba(255,196,96,.6)'],[1,'rgba(255,170,70,0)']]));c.restore();
  const AX=-190,AZ=60,q=P3(AX,0,AZ);
  c.save();c.globalCompositeOperation='screen';c.save();c.translate(q[0]+130,q[1]+50);c.scale(1,.34);el(c,0,0,640,640,rg(c,0,0,10,640,[[0,'rgba(255,222,140,.75)'],[.5,'rgba(255,205,120,.35)'],[1,'rgba(255,200,110,0)']]));c.restore();el(c,q[0],q[1]-620,640,760,rg(c,q[0],q[1]-620,40,700,[[0,'rgba(120,190,255,.35)'],[1,'rgba(120,190,255,0)']]));c.restore();
  shade(c,AX,AZ-10,350,80,.5);taruh(c,'atm',AX,0,AZ,.8,.5,.985);
  // linggis patah
  dw(c,-60,0,-330,c=>{for(const[d]of[['M-250 -6 L-90 -34'],['M-40 -10 L110 16 Q138 20 140 -8']]){pth(c,d,null,INK,30);pth(c,d,null,'#e0483a',18);pth(c,d,null,'rgba(255,190,170,.7)',5)}for(const[x,y,x2,y2]of[[-78,-56,-86,-84],[-60,-50,-56,-80],[-46,-40,-28,-62]])pth(c,`M${x} ${y} L${x2} ${y2}`,null,'#ffd23c',8)});
  const PX=215,PZ=-70,S=.94;pakShadow(c,PX,PZ,S);
  pakW(c,PX,0,PZ,S,{yaw:-.18,pit:.12,tilt:.04,mouth:.85,brow:1.1,look:[-.2,-.1],blink:0,legs:1,L:{x:232,y:-40,a:.2,p:'open',b:-50,f:-1},R:{x:-226,y:-24,a:-.5,p:'grip',b:40}});
  dw(c,PX-250,-345,PZ-40,c=>{c.rotate(-.16);c.drawImage(ART.kartu,-196,-150,240,160)});
  {const g=P3(PX,-345*S,PZ),s=S*g[2];c.save();c.translate(g[0],g[1]);c.scale(s,s);c.rotate(.04);hand(c,-226,-24,-.9,'grip',1);c.restore()}
  akhir(c)};

// ---------------------------------------------------------------- 45 kulkas
SIAP.kulkas=()=>{
  ART.dD=paint(1500,1300,c=>{c.fillStyle=lg(c,0,0,1500,0,[[0,'#ffe0a0'],[1,'#f0b978']]);c.fillRect(0,0,1500,1300);for(let y=0;y<5;y++)for(let x=0;x<13;x++){c.fillStyle=['#8fc9b4','#a4d5c1','#7fbba6'][(x*5+y*3)%3];rr(c,x*120+4,700+y*122+4,112,114,8,c.fillStyle)}c.fillStyle='#b5653a';c.fillRect(0,676,1500,22)},{passes:[[16,1.2,9],[8,1,10]],flow:()=>0});
  tile('ltd',paint(512,512,c=>{for(let i=0;i<4;i++){c.fillStyle=['#b9744a','#c98458','#a9653f','#c07c50'][i];c.fillRect(0,i*128,512,128);c.fillStyle='rgba(70,34,20,.6)';c.fillRect(0,i*128,512,6);c.fillRect(i*140,i*128,6,128)}},{passes:[[12,1.2,9],[6,1,10]],flow:()=>0}),1.6);
  benda('rakd',620,330,p=>{p.rr(10,250,600,30,6,'#8a5c37',7);for(const[x,f,l]of[[40,'#e0483a','#f7f1de'],[170,'#f6c445','#c98420'],[300,'#5f9a4a','#f7f1de']]){p.rr(x,130,104,122,18,f,7);p.rr(x+10,104,84,32,8,l,6)}p.pth('M440 250 L456 150 L570 150 L586 250Z','#cf6c48',7);p.pth('M470 150 C440 90 480 60 500 110 C510 40 560 50 540 112 C580 80 600 110 560 150Z','#4f9a3f',6);p.rr(60,280,20,40,3,'#6b4128',5);p.rr(540,280,20,40,3,'#6b4128',5)});
  benda('jendelad',420,420,p=>{p.rr(10,10,400,400,12,'#8a5c37',8);p.rr(38,38,344,344,4,'#9fdcec',6);p.pth('M42 380 V320 Q110 250 180 310 Q260 240 378 316 V380Z','#7da04d',0);p.pth('M42 380 V350 Q180 300 378 356 V380Z','#5f8a48',0);p.el(300,120,60,26,'#fffaf0',0);p.pth('M210 38 V382 M38 210 H382',null,16,'#8a5c37');p.pth('M20 20 H400 L390 90 Q340 60 300 92 Q250 60 210 92 Q160 60 120 92 Q70 60 30 90Z','#f2694f',6)});
  benda('badan',620,1080,p=>{p.rr(14,14,592,1040,34,'#ef6a4e',9);p.rr(50,54,520,930,14,'#eaf7f6',7);p.rr(60,1050,70,26,6,'#33343c',5);p.rr(490,1050,70,26,6,'#33343c',5);
    p.rr(64,68,492,190,8,'#d3eef4',5);for(let i=0;i<3;i++){p.poly([[96+i*150,130],[136+i*150,104],[220+i*150,114],[220+i*150,206],[180+i*150,234],[96+i*150,218]].map(q=>[Math.min(q[0],548),q[1]]),'#a9e0f2',6);p.pth(`M${110+i*150} 146 L${170+i*150} 156`,null,7,'#ffffff')}
    p.rr(60,262,500,20,4,'#b9d4d8',5);
    // rak isi
    for(const y of[470,660,820])p.rr(60,y,500,16,4,'#9cc4cc',5);
    p.pth('M84 470 C70 400 100 350 150 360 C200 340 236 380 228 470Z','#5f9a4a',6);p.pth('M156 466 C150 420 152 400 156 372 M156 420 L118 392 M156 420 L196 396',null,6,'#c8e08a');p.rr(252,392,120,78,8,'#f3e3b2',6);p.pth('M260 420 h104 M260 444 h104',null,5,'#cda95a');for(let i=0;i<3;i++)p.el(420+i*50,442,25,30,i%2?'#f0cda0':'#e8b483',5);
    p.pth('M80 660 A110 110 0 0 1 300 660Z','#3f8a4a',7);p.pth('M98 656 A92 92 0 0 1 282 656Z','#ef5a50',5);for(let i=0;i<5;i++)p.el(126+i*32,630-(i%2)*24,5,8,'#2b1a16',0);p.rr(336,540,82,120,10,'#f2cf3f',6);p.rr(350,516,54,28,6,'#fff6de',5);p.rr(446,560,96,100,10,'#c9ecf7',6);p.rr(446,600,96,60,8,'#f08a4a',4);
    p.rr(92,740,180,80,10,'#f7f1de',6);p.pth('M100 744 C130 700 230 700 262 744Z','#d98a4a',6);p.el(360,776,46,42,'#e0483a',6);p.pth('M360 736 q8 -20 26 -22',null,7,'#4f7f42');p.el(456,780,44,38,'#f0953c',6);
    p.rr(64,846,492,130,12,'#bfe4ea',7);for(let i=0;i<4;i++){p.pth(`M${100+i*114} 962 L${120+i*114} 872 L${156+i*114} 872 L${172+i*114} 962Z`,['#f08a3c','#7fb04c','#f08a3c','#a86ab0'][i],6)}p.rr(250,850,120,20,8,'#7fb8c4',5)},{sd:11,passes:[[10,1.2,8],[5,1,10]]});
  ART.samping=paint(420,1040,c=>{c.fillStyle='#c94f38';c.fillRect(0,0,420,1040);c.fillStyle='rgba(60,20,20,.25)';c.fillRect(300,0,120,1040)},{passes:[[14,1.2,9]],flow:()=>1.57});
  {const z=ART.samping.getContext('2d');let d='M70 130';for(let i=0;i<7;i++)d+=` H340 q30 0 30 ${46} q0 ${46} -30 46 H70 ${i<6?'':''} q-30 0 -30 ${23} q0 23 30 23`;pth(z,d,null,INK,30);pth(z,d,null,'#f0843c',17);pth(z,d,null,'#ffd08a',5)}
  ART.pintu=(()=>{const g=benda('pintuS',560,1040,p=>{p.rr(8,8,544,1024,30,'#ef6a4e',9);p.rr(34,34,492,972,20,'#8f98a3',7);p.rr(66,66,428,908,12,'#f4fbfa',6);for(const y of[330,600,880]){p.rr(80,y,400,24,5,'#9cc4cc',5);p.rr(80,y-66,400,30,6,'rgba(190,228,234,.95)',5)}
      for(const[x,y,w,h,f]of[[100,170,70,160,'#4f9a5a'],[190,200,64,130,'#f6c445'],[280,150,76,180,'#e0483a'],[384,210,70,120,'#f7f1de'],[110,440,90,160,'#fffaf0'],[226,470,80,130,'#f08a4a'],[340,430,96,170,'#7fc4e8'],[120,730,80,150,'#8a5c37'],[240,760,90,120,'#7fb04c'],[360,720,80,160,'#f2cf3f']]){p.rr(x,y,w,h,14,f,6);p.rr(x+w*.28,y-26,w*.44,30,5,'#5d6772',5)}
      for(const y of[330,600,880])p.rr(80,y-52,400,52,6,'rgba(200,236,242,.75)',5)},{sd:14,passes:[[10,1.2,8],[5,1,10]]});const z=g.getContext('2d');z.fillStyle='#e7edf0';for(let i=0;i<20;i++){z.fillRect(44,60+i*47,14,22);z.fillRect(502,60+i*47,14,22)}return g})();
  benda('balok',420,330,p=>{p.pth('M20 250 L400 250 L372 318 L48 318Z','#8d949c',7);p.el(210,252,190,30,'#5aaed6',6);p.poly([[70,120],[150,66],[350,82],[350,214],[276,262],[70,240]],'#bfeaf7',8);p.poly([[70,120],[150,66],[350,82],[276,138]],'#eafaff',6);p.pth('M276 138 L276 260',null,6,'#7cc4e0');p.pth('M100 160 L180 170 M96 200 L150 206',null,9,'#ffffff')})};
KB.kulkas=(c,t)=>{CAM.f=1300;CAM.hz=720;CAM.y=-600;CAM.ap=6;CAM.focus=1260;orbit(0,0,1300,.0);
  c.fillStyle='#f6cd8c';c.fillRect(0,0,W,H);quad3(c,ART.dD,-1000,560,1000,560,-1620,20,60);c.save();c.beginPath();c.rect(0,P3(0,0,560)[1],W,H);c.clip();plane(c,'ltd',0,0,1861);c.restore();
  {const a=P3(0,0,560)[1];rr(c,-10,a-16,W+20,24,2,'#8a4f30',INK,4);c.fillStyle=lg(c,0,a,0,a+70,[[0,'rgba(60,30,20,.45)'],[1,'rgba(60,30,20,0)']]);c.fillRect(0,a+8,W,70)}
  taruh(c,'jendelad',330,-920,556,1.05,.5,.5);taruh(c,'rakd',-560,-1010,556,.9,.5,.5);
  c.save();c.globalCompositeOperation='screen';poly(c,[[640,370],[985,370],[700,1500],[80,1500]],lg(c,800,340,350,1400,[[0,'rgba(255,240,180,0)'],[.25,'rgba(255,240,180,.26)'],[1,'rgba(255,220,140,0)']]));c.restore();
  const KX=-128,KZ=170,w=410,X0=KX-w/2,X1=KX+w/2;shade(c,KX+60,KZ+40,360,110,.42);
  // sisi kanan dengan pipa kondensor
  quad3(c,ART.samping,X1-6,KZ,X1+150,KZ+230,-708,-18,20);{const a=P3(X1,-708,KZ),b=P3(X1+150,-708,KZ+230),d=P3(X1+150,-18,KZ+230),e=P3(X1,-18,KZ);poly(c,[a,b,d,e].map(q=>[q[0],q[1]]),null,INK,7)}
  taruh(c,'badan',KX,0,KZ,.668,.5,1);
  // cahaya dan hawa dingin
  {const q=P3(KX,-520,KZ);c.save();c.globalCompositeOperation='screen';el(c,q[0],q[1],300,420,rg(c,q[0],q[1],20,420,[[0,'rgba(200,245,255,.42)'],[1,'rgba(200,245,255,0)']]));c.restore()}
  // panas dibuang ke luar
  dw(c,X1+20,-742,KZ+90,c=>{for(let i=0;i<3;i++){wavy(c,i*42,0,150,INK,20);wavy(c,i*42,0,150,i%2?'#ff7a32':'#ffb43c',12)}});
  // pintu terbuka
  quad3(c,ART.pintu,X0-190,KZ-270,X0+4,KZ-6,-708,-20,260);
  const PX=228,PZ=-60,S=.92;shade(c,PX+30,PZ-10,190,56,.38);
  pakW(c,PX,0,PZ,S,{yaw:-.24,pit:.12,tilt:-.03,mouth:.85,brow:1,look:[-.4,0],blink:0,legs:1,R:{x:-226,y:20,a:-1.35,p:'point',b:46},L:{x:206,y:-70,a:.1,p:'grip',b:-52,f:-1}});
  dw(c,PX+186,-345*S-140,PZ-20,c=>{c.rotate(.12);const d='M-44 -66 L-44 0 A44 44 0 0 0 44 0 L44 -66';for(const[w,f]of[[46,INK],[32,'#e0382f']]){c.lineCap='butt';const p=new Path2D(d);c.strokeStyle=f;c.lineWidth=w;c.stroke(p)}for(const x of[-44,44])rr(c,x-22,-92,44,32,3,'#eef2f4',INK,6);for(const[a,b,e,f]of[[-60,-108,-72,-134],[0,-104,0,-134],[60,-108,72,-134]])pth(c,`M${a} ${b} L${e} ${f}`,null,'#ffd23c',9)});{const g=P3(PX,-345*S,PZ),q=S*g[2];c.save();c.translate(g[0],g[1]);c.scale(q,q);c.rotate(-.03);hand(c,206,-70,.1,'grip',-1);c.restore()}
  // balok es zaman dulu
  shade(c,-130,-330,200,46,.4);taruh(c,'balok',-130,0,-330,.7,.5,.96);dw(c,-130,0,-330,c=>{for(const[x,y]of[[-118,-52],[100,-60]])pth(c,`M${x} ${y} q14 24 0 32 q-18 -8 0 -32Z`,'#8fdcf4',INK,4)});
  akhir(c)};
