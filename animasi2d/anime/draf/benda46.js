// ===== Gambar kunci Short 49 (jebakan nyamuk) dan 55 (bikin tempe), Pak Kantong 2.5D. Semua dari kode, tanpa gambar AI. Dipanggil benda46_run.js =====
globalThis.goy=globalThis.goy||((t,f,p=0)=>Math.sin(t*f+p));
const kn=(x,y,a=.5,p='open',b=46)=>({x,y,a,p,b}),kr=(x,y,a=-.5,p='open',b=-56)=>({x,y,a,p,b,f:-1});
// nyamuk belang: badan ramping, kaki panjang, moncong; r memutar
function nyamuk(c,x,y,s,r=0,m=1){c.save();c.translate(x,y);c.rotate(r);c.scale(s*m,s);
  for(const[a,b]of[[-.5,.95],[-.15,.8]]){c.save();c.translate(4,-22);c.rotate(a);el(c,-34,-34,50*b,17,'rgba(222,240,250,.86)',INK,4.5,.75);pth(c,`M-8 -12 L${-56*b} ${-54*b}`,null,'rgba(70,90,120,.6)',2.5);c.restore()}
  for(const[i,q]of[[0,'M14 6 L34 46 L24 92'],[1,'M2 8 L4 54 L-14 100'],[2,'M-10 8 L-34 44 L-64 82'],[3,'M-14 4 L-54 14 L-92 -8']]){pth(c,q,null,INK,7);pth(c,q,null,'#fffaf0',2.4)}
  c.save();c.translate(-14,6);c.rotate(.32);el(c,-44,0,58,14,'#2f3040',INK,5.5);for(let i=0;i<4;i++)pth(c,`M${-20-i*20} -12 q-6 12 0 24`,null,'#fffaf0',5.5);c.restore();
  el(c,6,-4,29,25,'#3a3c50',INK,5.5);pth(c,'M-8 -18 q14 -8 26 2',null,'#fffaf0',4.5);pth(c,'M50 8 L104 44',null,INK,9);pth(c,'M50 8 L102 43',null,'#7b7f96',3.6);pth(c,'M48 -14 q16 -30 40 -30',null,INK,5);pth(c,'M40 -18 q4 -30 22 -42',null,INK,5);
  el(c,40,-2,24,22,'#3a3c50',INK,5.5);el(c,46,-6,13,14,'#fffdf4',INK,4);el(c,50,-4,5.5,7,INK);pth(c,'M32 -24 L58 -18',null,INK,5.5);c.restore()}
const jentik=(c,x,y,s,r)=>{c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);pth(c,'M0 0 q10 14 0 28 q-10 14 2 28',null,INK,11);pth(c,'M0 0 q10 14 0 28 q-10 14 2 28',null,'#c9a27a',5);el(c,0,-6,9,9,'#c9a27a',INK,4);c.restore()};
SIAP.k49=()=>{buildG();
  // jebakan: asal (0,560) = alas. Badan dibungkus plastik hitam, separuh depannya digambar terbuka supaya isinya kelihatan
  benda('jebak',460,600,p=>{
    p.pth('M70 150 L78 548 Q80 584 118 586 L342 586 Q380 584 382 548 L390 150Z','#dff1f4',9);
    // plastik hitam di luar, tepinya melipat; jendela tembus di tengah supaya isinya kelihatan
    p.pth('M52 204 Q90 186 130 202 Q180 188 230 204 Q284 188 330 202 Q372 186 408 204 L396 548 Q392 594 342 594 L118 594 Q68 594 64 548Z','#2c2d3a',9);
    p.pth('M82 236 q14 130 8 300 M104 232 q8 60 4 120',null,8,'#5d607a');p.pth('M380 240 q-14 130 -8 280 M360 236 q-6 50 -2 90',null,7,'#4a4d64');
    p.rr(118,232,224,336,54,'#8fcfe0',8);p.pth('M124 300 L124 286 Q126 238 172 236 L288 236 Q334 238 336 286 L336 300Z','#e4f4f7',0);p.pth('M126 300 H334',null,6,'#d8f4fa');
    p.pth('M124 246 L336 246 C326 290 296 306 284 346 L284 398 L176 398 L176 346 C164 306 134 290 124 246Z','rgba(244,251,252,.75)',0);
    p.pth('M130 300 L330 300 C312 318 292 330 284 350 L284 398 L176 398 L176 350 C168 330 148 318 130 300Z','rgba(143,207,224,.85)',0);
    p.pth('M124 250 C138 292 166 310 176 348 L176 398 M336 250 C322 292 294 310 284 348 L284 398',null,8);
    p.pth('M170 396 L290 396 Q286 440 230 442 Q174 440 170 396Z','#fff6dc',6);p.rr(164,378,132,20,7,'#e0483a',5);
    // bibir atas corong
    p.pth('M62 122 L398 122 C394 158 380 178 364 200 Q340 196 330 202 Q284 188 230 204 Q180 188 130 202 Q112 194 96 200 C80 178 66 158 62 122Z','rgba(240,250,252,.95)',8);p.el(230,122,168,30,'#cfe6ea',8);p.el(230,127,146,20,'#a9cfd6',0)},{sd:49});
  {const z=ART.jebak.getContext('2d');z.strokeStyle='rgba(120,96,60,.75)';z.lineWidth=2;z.save();z.beginPath();z.ellipse(230,400,54,38,0,0,TAU);z.rect(0,0,0,0);z.clip();for(let i=0;i<10;i++){z.beginPath();z.moveTo(174+i*12.4,400);z.lineTo(178+i*11.4,440);z.moveTo(174,402+i*5);z.lineTo(288,402+i*5);z.stroke()}z.restore()}mips('jebak',ART.jebak,4);
  benda('pojok',620,430,p=>{p.rr(20,60,580,56,10,'#b9744a',9);p.rr(60,112,54,300,8,'#8a5230',8);p.rr(506,112,54,300,8,'#8a5230',8);p.rr(90,190,440,34,6,'#9a5f38',7);p.pth('M40 78 H580 M60 98 H400',null,5,'#d79a68')},{sd:50})};
KB.k49=(c,t)=>{CAM.f=1300;CAM.hz=800;CAM.y=-640;CAM.ap=9;CAM.focus=1240;orbit(0,-60,1290,.03);skyG(c,t,0,0);bgG(c,t,-100);
  const TX=-205,TZ=-90,PX=225,PZ=40,S=.98;shade(c,TX+20,TZ-10,270,90,.42);taruh(c,'pojok',TX,0,TZ,.86,.5,.95);
  taruh(c,'jebak',TX,-306,TZ-20,.86,.5,.99);dw(c,TX,-306,TZ-22,c=>{jentik(c,-50,-100,.8,.3);jentik(c,44,-96,.75,-.5);jentik(c,-6,-66,.7,1.1)});
  pakShadow(c,PX,PZ,S);pakW(c,PX,0,PZ,S,{yaw:-.22,pit:.1,tilt:.04,mouth:.85,brow:1,look:[-.5,-.12],blink:0,legs:1,R:kn(-222,-96,-1.25,'point',50),L:kr(228,-100,.35,'open',-54)});
  const q=P3(TX,-306,TZ);{const x=q[0]+22,y=q[1]-520*q[2];pth(c,`M${x-250} ${y-170} C${x-190} ${y-260} ${x-90} ${y-60} ${x-150} ${y-250} C${x-170} ${y-330} ${x-60} ${y-300} ${x-70} ${y-240}`,null,'rgba(255,253,244,.0)',1);nyamuk(c,x-40,y-92,1.3,.62)}nyamuk(c,520,640,.62,.35,-1);nyamuk(c,890,520,.66,.2,-1);
  foreG(c,t,-100);akhir(c)};
// ---------------- 55 tempe
const biji=(p,x,y,a,r,f,g='#9a6c30')=>{if(p.ink){el(p.c,x,y,a,a*.74,f,g,2.6,r);el(p.c,x-a*.3,y-a*.26,a*.26,a*.16,'rgba(255,250,225,.8)',null,0,r)}};
SIAP.k55=()=>{SIAP.kulkas();
  // tempe dalam plastik bening (belum jadi): kedelai kuning rapat
  benda('bungkus',560,230,p=>{p.pth('M40 60 Q40 40 64 40 L496 40 Q520 40 520 60 L532 176 Q532 204 500 204 L60 204 Q28 204 28 176Z','#f0dca4',9);seed(5);for(let r=0;r<6;r++)for(let i=0;i<17;i++)biji(p,54+i*29+(r%2)*13+R(-3,3),62+r*25+R(-3,3),15,R(-.6,.6),['#f3cf78','#eabf60','#f7dc94'][(i+r)%3]);
    p.pth('M14 50 L46 74 L36 172 L8 196Z','rgba(220,244,250,.95)',7);p.pth('M546 50 L516 74 L526 172 L552 196Z','rgba(220,244,250,.95)',7);p.pth('M70 60 H300 M90 80 H190',null,11,'rgba(255,255,255,.85)')},{sd:55});
  // tempe jadi: balok putih dipotong, sisi potong memperlihatkan kedelai
  benda('tempe',620,330,p=>{p.pth('M30 292 Q120 316 310 314 Q520 314 600 288 Q560 250 470 262 L120 262 Q50 254 30 292Z','#4f9a3f',8);p.pth('M60 290 Q300 276 580 288',null,5,'#9fd06a');
    p.poly([[70,150],[150,92],[420,92],[340,150]],'#fffaf0',9);p.poly([[70,150],[340,150],[340,274],[70,274]],'#fbf3df',9);p.poly([[340,150],[420,92],[420,212],[340,274]],'#e8d8b2',9);seed(8);
    for(let i=0;i<62;i++){const x=88+(i%13)*19.4+R(-5,5),y=166+((i/13)|0)*22+R(-5,5);if(R(1)<.8)biji(p,x,y,R(8.5,12.5),R(-1.4,1.4),['#eac67c','#f3d694','#dfb566'][i%3],'#c9a25c')}
    for(let i=0;i<14;i++){const u=(i%4)/3.4,x=352+u*62;biji(p,x,168-u*50+((i/4)|0)*29+R(-3,3),8,-.6,'#dcbb78','#b8924e')}
    for(let i=0;i<10;i++)p.el(110+R(270),104+R(34),R(10,22),4,'#f1e6cc',0);
    p.poly([[436,222],[482,186],[602,194],[566,234]],'#fffaf0',8);p.poly([[436,222],[566,234],[566,280],[436,268]],'#fbf3df',8);for(let i=0;i<9;i++)biji(p,450+i*12.6,238+(i%2)*18+i,8,R(-1,1),i%2?'#eac67c':'#f3d694','#c9a25c')},{sd:56});
  benda('mejaT',640,430,p=>{p.rr(10,20,620,50,12,'#c98458',9);p.rr(50,66,48,350,8,'#8a5230',8);p.rr(542,66,48,350,8,'#8a5230',8);p.rr(70,70,500,54,6,'#a9653f',8);p.pth('M30 38 H600',null,6,'#eab184')},{sd:57});
  benda('mangkok',330,240,p=>{p.pth('M50 90 C70 20 260 20 280 90Z','#f0cf80',7);seed(4);for(let i=0;i<26;i++){const a=R(-1,1);biji(p,165+a*96,82-R(0,1)*46*(1-a*a),14,R(-.7,.7),['#f3cf78','#eabf60','#f7dc94'][i%3])}p.pth('M24 88 L306 88 C300 170 240 222 165 222 C90 222 30 170 24 88Z','#3f8f86',9);p.pth('M52 118 C64 158 92 184 118 194',null,10,'#8fd0c6')},{sd:58});
  benda('ragi',170,230,p=>{p.pth('M20 40 L150 40 L158 214 L12 214Z','#fffaf0',8);p.rr(16,14,138,32,5,'#e0483a',7);p.txt('RAGI',85,112,44,'#8a4a1e');p.txt('TEMPE',85,152,36,'#8a4a1e');p.pth('M44 176 H126',null,7,'#e0a03a')},{sd:59})};
KB.k55=(c,t)=>{dapur(c,t,{a:0,jx:300});const TX=-190,TZ=60,PX=250,PZ=10,S=.95,HY=-318;shade(c,TX+20,TZ,310,80,.4);taruh(c,'mejaT',TX,0,TZ,.86,.5,.97);
  taruh(c,'bungkus',TX-8,HY+8,TZ-30,.86,.5,.93);
  shade(c,PX+20,PZ-10,190,56,.38);const TIP=P3(TX+70,HY-88,TZ-36),g=lok(TX+158,HY-262,TZ-40,PX,PZ,S);
  dw(c,TX-8,HY+8,TZ-34,c=>{seed(3);for(const[x,y]of[[-180,-140],[-120,-92],[-60,-142],[-6,-92],[-130,-44],[-20,-44],[120,-50]])el(c,x,y,7,6,'#5a3418',INK,2.5)});
  // tusuk bambu dari tangan ke bungkus
  {const a=P3(TX+176,HY-330,TZ-40);for(const[f,l]of[[INK,17],['#e6bf78',9]]){c.lineCap='round';pth(c,`M${a[0]} ${a[1]} L${TIP[0]} ${TIP[1]}`,null,f,l)}}
  pakW(c,PX,0,PZ,S,{yaw:-.24,pit:.16,tilt:-.03,mouth:.8,brow:.9,look:[-.35,.18],blink:0,legs:1,R:kn(g.x,g.y,-2.2,'grip',40),L:kr(222,-70,.4,'open',-54)});
  for(let i=0;i<3;i++){const a=-2.5+i*.55;pth(c,`M${TIP[0]+Math.cos(a)*30} ${TIP[1]+Math.sin(a)*30} L${TIP[0]+Math.cos(a)*62} ${TIP[1]+Math.sin(a)*62}`,null,INK,13);pth(c,`M${TIP[0]+Math.cos(a)*30} ${TIP[1]+Math.sin(a)*30} L${TIP[0]+Math.cos(a)*62} ${TIP[1]+Math.sin(a)*62}`,null,'#ffd23c',7)}
  shade(c,-140,-330,250,60,.36);taruh(c,'tempe',-140,0,-340,.74,.5,.95);shade(c,256,-380,150,46,.36);taruh(c,'mangkok',256,0,-370,.72,.5,.96);taruh(c,'ragi',112,0,-350,.62,.5,.96);akhir(c)};
