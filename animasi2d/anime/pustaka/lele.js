// ===== Lele raksasa (Short 70, cerita konyol warga) dan benda ceritanya. Dimuat rakit/lapis.js mulai Short 70, sesudah anime.js. Semua nama ada di PUS dengan awalan lele =====
var LELE={};(()=>{
// garis lebih mulus daripada halus() dan goresan() bawaan, karena lelenya digambar besar
const gorAsli=globalThis.goresan||goresan;const gorHalus=eval('('+gorAsli.toString().replace('m=14','m=48')+')');
const mulus=(p,tutup=1)=>{const n=p.length,q=new Path2D(),g=i=>tutup?p[(i%n+n)%n]:p[cl(i,0,n-1)],D=(a,b)=>Math.max(Math.pow(Math.hypot(a[0]-b[0],a[1]-b[1]),.5),1e-3);for(let i=0;i<(tutup?n:n-1);i++){const A=g(i-1),B=g(i),C=g(i+1),E=g(i+2),t0=0,t1=D(A,B),t2=t1+D(B,C),t3=t2+D(C,E);for(let j=0;j<14;j++){const t=mix(t1,t2,j/14),l=(P,Q,a,b)=>[0,1].map(k=>P[k]*(b-t)/(b-a)+Q[k]*(t-a)/(b-a)),a1=l(A,B,t0,t1),a2=l(B,C,t1,t2),a3=l(C,E,t2,t3),b1=l(a1,a2,t0,t2),b2=l(a2,a3,t1,t3),v=l(b1,b2,t1,t2);(i||j)?q.lineTo(...v):q.moveTo(...v)}}if(tutup)q.closePath();return q};
const F='#5d7488',B='#3f5266',G='#16222e',PR='#f3e6c8',PB='#d3bd97',PI='rgba(232,110,96,.42)',Lg='#4a2f20';
const kumisL=(c,p,w=15)=>{gorHalus(c,p,w+7,G,1);gorHalus(c,p,w,F,1)};
// mata besar berkilau, kelopak: 0 terbuka, .45 datar (gaya khasnya), 1 tertutup
function mata(c,x,y,r,o={}){const k=o.kelopak===undefined?.34:o.kelopak,l=o.lihat||[0,0];const R_=r*1.16;
  if(k>=.95){gorHalus(c,o.senang?[[x-r,y+8],[x,y-r*.55],[x+r,y+8]]:[[x-r,y-4],[x,y+r*.4],[x+r,y-4]],11,G,1);return}
  el(c,x,y,R_,R_,F,G,6);c.save();c.beginPath();c.arc(x,y,r,0,TAU);c.clip();c.fillStyle='#fdf8ee';c.fillRect(x-r,y-r,2*r,2*r);const ix=x+l[0]*r*.32,iy=y+4+l[1]*r*.3,q=r*(o.kecil?.42:.68);
  el(c,ix,iy,q,q*1.06,lg(c,0,iy-q,0,iy+q,[[0,'#1c0f0c'],[.45,'#5a3420'],[1,'#c08048']]),'#1c0f0c',3);el(c,ix,iy,q*.5,q*.54,'#120807');el(c,ix-q*.36,iy-q*.4,q*.34,q*.27,'#fffdf6');el(c,ix+q*.36,iy+q*.42,q*.17,q*.14,'rgba(255,240,210,.85)');
  const yy=y-r+2*r*k,m=(o.miring||0)*r*.35;c.fillStyle=F;c.beginPath();c.moveTo(x-r-4,y-r-9);c.lineTo(x+r+4,y-r-9);c.lineTo(x+r+4,yy+m);c.quadraticCurveTo(x,yy+r*.14,x-r-4,yy-m);c.fill();c.restore();
  if(k>.02)gorHalus(c,[[x-r-3,yy-m],[x,yy+r*.08],[x+r+3,yy+m]],9,G,1)}
function peci(c,x,y,s,r=0){c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);cel(c,J2('M-92 4 L-84 -78 Q-78 -96 -40 -100 L46 -100 Q80 -96 84 -78 L92 4 Q0 30 -92 4Z'),'#2a2c3e','#171826','#0c0d16',5,12);gorHalus(c,[[-84,-76],[0,-62],[84,-76]],4,'#4c5070',1);el(c,0,-34,15,15,'#e2b04a','#6a4412',3);huruf(c,'RT',0,-27,18,'#5a3410');c.restore()}
function koyo(c,x,y,r=0,s=1){c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);rr(c,-34,-24,68,48,9,'#f2d9ae','#6a4a2c',4);for(const a of[-16,0,16])for(const b of[-9,9])el(c,a,b,3,3,'#c9a878');c.restore()}
// ---------- tampak depan, muncul dari lubang. (0,0) = garis air. mulut: senyum|datar|mangap|kunyah|sendawa|mual
LELE.depan=(c,o={})=>{const s=o.s||1,P_=o.pipi||0,m=o.mulut||'senyum',buka=m=='mangap'?1:0;c.save();c.rotate(o.r||0);c.scale(s,s);const w=x=>x*(1+P_*.12),g=o.gemuk||0;
  // sirip dada
  for(const q of[-1,1]){const n=o.sirip===undefined?.0:o.sirip;c.save();c.translate(q*(212+g*46),-150);c.scale(q,1);c.rotate(-n);cel(c,mulus([[-22,-34],[52,-58],[118,-34],[136,16],[104,54],[44,48],[-18,34]],1),F,B,G,6,12);for(const a of[-20,4,28])gorHalus(c,[[20,a*.6],[70,a],[112,a*1.1+4]],5,B,1);c.restore()}
  // kumis belakang
  for(const q of[-1,1])kumisL(c,[[q*w(190),-338],[q*330,-420],[q*420,-392],[q*(456),-318+(o.goyang||0)*20]],15);
  // badan dan kepala
  const y0=buka?-60:0,p=[[0,46],[-120,40],[-214-g*50,6],[-232-g*66,-120],[-w(262),-262],[-w(276),-340],[-w(240),-430+y0],[-w(190),-474+y0],[-100,-506+y0],[0,-514+y0],[100,-506+y0],[w(190),-474+y0],[w(240),-430+y0],[w(276),-340],[w(262),-262],[232+g*66,-120],[214+g*50,6],[120,40]];const bd=mulus(p,1,.95);
  cel(c,bd,F,B,G,8,26);c.save();c.clip(bd);
  const pr=mulus([[0,70],[-130-g*60,60],[-158-g*78,-70],[-150-g*30,-190],[-190,-262],[0,-222],[190,-262],[150+g*30,-190],[158+g*78,-70],[130+g*60,60]],1);c.fillStyle=PB;c.fill(pr);c.save();c.clip(pr);c.translate(-12,-10);c.fillStyle=PR;c.fill(pr);c.restore();for(const y of[-120,-60,0])gorHalus(c,[[-96-g*50,y-8],[0,y+8],[96+g*50,y-8]],5,PB,1);
  seed(31);for(let i=0;i<16;i++){const a=R(-1,1);el(c,a*200,-480+y0+R(0,90)+a*a*50,R(6,15),R(4,9),'rgba(214,232,240,.2)')}gorHalus(c,[[-190,-440+y0],[-110,-478+y0],[-10,-488+y0]],13,'rgba(255,255,255,.3)',1);
  for(const q of[-1,1])el(c,q*w(212),-300+P_*4,46,28,PI);c.restore();
  // hidung
  for(const q of[-1,1])el(c,q*34,-398+y0*.8,8,6,G);
  // mulut
  const L=(q,l=13)=>gorHalus(c,q,l,G,1);
  if(m=='mangap'){const q=mulus([[-228,-352],[-120,-398],[0,-408],[120,-398],[228,-352],[206,-230],[110,-150],[0,-132],[-110,-150],[-206,-230]],1);cel(c,q,'#7c2f36','#4e1a26',G,9,0);c.save();c.clip(q);el(c,0,-250,120,86,'#3a0f1a');cel(c,mulus([[-130,-130],[-112,-200],[0,-224],[112,-200],[130,-130],[0,-90]],1),'#e2837a','#bf5a5a','#6a2028',5,8);gorHalus(c,[[0,-212],[0,-150]],6,'#bf5a5a',1);c.restore();gorHalus(c,[[-232,-354],[-120,-402],[0,-413],[120,-402],[232,-354]],24,G,1);gorHalus(c,[[-226,-355],[-120,-401],[0,-412],[120,-401],[226,-355]],14,'#8da4b4',1)}
  else if(m=='sendawa'){el(c,0,-296,66,54,'#7c2f36',G,9);el(c,0,-276,40,22,'#e2837a')}
  else if(m=='kunyah'){for(const q of[-1,1]){gorHalus(c,[[q*150,-352],[q*188,-318],[q*170,-276]],9,G,1)}L([[-120,-306],[-70,-318],[-20,-304],[30,-318],[80,-304],[120,-312]],15)}
  else if(m=='mual')L([[-170,-290],[-110,-312],[-56,-290],[0,-312],[56,-290],[110,-312],[170,-290]],14);
  else if(m=='datar'){L([[-196,-314],[-90,-302],[0,-300],[90,-302],[196,-314]],14)}
  else{L([[-214,-338],[-130,-286],[0,-268],[130,-286],[214,-338]],15);for(const q of[-1,1])L([[q*224,-352],[q*212,-336],[q*192,-332]],10)}
  // kumis depan
  const my=m=='mangap'?-366:-340;for(const q of[-1,1]){kumisL(c,[[q*w(150),my],[q*250,my-26],[q*352,my+30],[q*(388),my+126+(o.goyang||0)*16]],17);const cy=m=='mangap'?-146:-250;kumisL(c,[[q*66,cy],[q*96,cy+54],[q*82,cy+112],[q*112,cy+150]],12)}
  if(o.dada){c.save();c.clip(bd);o.dada(c,g);c.restore();c.strokeStyle=G;c.lineWidth=8;c.stroke(bd)}
  for(const q of[-1,1])mata(c,q*150,-440+y0,46,{...o.mata,miring:((o.mata||{}).miring===undefined?.32:o.mata.miring)*q});
  if(o.kepala)o.kepala(c,y0);if(o.peci)peci(c,6,-496+y0,1.06,.05);if(o.koyo)for(const q of[-1,1])koyo(c,q*214,-392,q*.3,1);c.restore()};
// ---------- tampak samping, kepala ke kanan. (0,0) = tanah di tengah badan
LELE.samping=(c,o={})=>{const s=o.s||1,m=o.mulut||'senyum',g=o.goyang||0;c.save();c.scale(o.balik?-s:s,s);c.rotate(o.r||0);
  // ekor dan sirip
  cel(c,mulus([[-430,-150],[-500,-250-g*20],[-570,-292-g*20],[-590,-210],[-574,-120],[-584,-40+g*10],[-540,-14],[-480,-60]],1),F,B,G,7,12);for(const a of[-1,0,1])gorHalus(c,[[-460,-146+a*20],[-520,-150+a*54],[-568,-150+a*90]],5,B,1);
  cel(c,mulus([[60,-318],[-20,-392],[-180,-382],[-340,-306],[-430,-230],[-440,-150],[-200,-200]],1),F,B,G,7,10);seed(5);for(let i=0;i<9;i++){const x=20-i*46;gorHalus(c,[[x,-300+i*9],[x-16,-346+i*13]],5,B,1)}
  cel(c,mulus([[-60,-60],[-150,8],[-330,2],[-440,-70],[-420,-130],[-160,-110]],1),F,B,G,7,10);
  kumisL(c,[[330,-300],[430,-372],[500,-350],[540,-280]],14);
  // badan
  const bd=mulus([[452,-222],[440,-150],[372,-64],[240,-14],[60,-4],[-140,-26],[-330,-92],[-456,-142],[-456,-178],[-330,-240],[-130,-310],[80,-340],[230,-374],[352,-352],[432,-292]],1);cel(c,bd,F,B,G,8,24);c.save();c.clip(bd);
  const pr=mulus([[470,-170],[330,-168],[160,-130],[-60,-100],[-300,-110],[-300,40],[470,40]],1);c.fillStyle=PB;c.fill(pr);c.save();c.clip(pr);c.translate(-12,-12);c.fillStyle=PR;c.fill(pr);c.restore();seed(9);for(let i=0;i<22;i++)el(c,R(-300,340),R(-330,-190),R(7,16),R(4,9),'rgba(214,232,240,.2)');gorHalus(c,[[-160,-284],[40,-316],[210,-346]],13,'rgba(255,255,255,.3)',1);el(c,330,-196,46,28,PI);c.restore();
  if(o.punggung)o.punggung(c);
  // sirip dada
  cel(c,mulus([[150,-120],[96,-150],[30,-110],[6,-50],[60,-30],[140,-66]],1),F,B,G,7,10);for(const a of[0,1,2])gorHalus(c,[[124,-112+a*16],[80,-104+a*24],[42,-86+a*20]],5,B,1);
  // mata jauh lalu mulut, mata dekat
  mata(c,408,-330,33,{miring:.2,...o.mata});
  if(m=='sendawa'){el(c,432,-226,34,46,'#7c2f36',G,9);el(c,438,-206,18,18,'#e2837a')}
  else if(m=='mual')gorHalus(c,[[448,-214],[410,-232],[376,-208],[340,-230],[306,-210],[280,-226]],14,G,1);
  else{gorHalus(c,[[455,-236],[410,-196],[330,-188],[266,-226]],15,G,1);gorHalus(c,[[256,-242],[266,-226],[284,-220]],10,G,1)}
  kumisL(c,[[400,-250],[470,-250],[520,-180],[512,-96]],16);kumisL(c,[[300,-196],[290,-130],[322,-84],[312,-36]],12);
  mata(c,300,-318,45,{miring:-.2,...o.mata});el(c,430,-272,6,5,G);if(o.koyo)koyo(c,214,-300,-.2,1);if(o.peci)peci(c,330,-366,.95,.14);c.restore()};
// ---------- lubang jalan. isi(c) digambar di dalam lubang dan tertutup bibir depan. air 0..1
LELE.lubang=(c,X,Z,rx,rz,o={},isi)=>{seed(o.sd||4);const n=34,N=[...Array(n)].map(()=>R(-.07,.07)),ti=(k,Y)=>N.map((v,i)=>{const a=i/n*TAU;return P3(X+Math.cos(a)*rx*(k+v),Y,Z+Math.sin(a)*rz*(k+v)).slice(0,2)}),pl=q=>{const p=new Path2D();q.forEach((v,i)=>i?p.lineTo(...v):p.moveTo(...v));p.closePath();return p};
  const luar=pl(ti(1.13,0)),dl=ti(1,0),dalam=pl(dl);
  c.save();c.fillStyle='rgba(60,52,80,.28)';c.filter='blur(10px)';c.fill(pl(ti(1.24,0)));c.restore();
  seed(12);for(let i=0;i<9;i++){const a=i/9*TAU+R(-.2,.2),q=[];let r=1.1;for(let j=0;j<4;j++){q.push(P3(X+Math.cos(a+R(-.08,.08))*rx*r,0,Z+Math.sin(a+R(-.08,.08))*rz*r).slice(0,2));r+=R(.07,.16)}goresan(c,q,7,'#4b4656',1)}
  c.fillStyle='#7d7a86';c.fill(luar);c.strokeStyle='#3a3542';c.lineWidth=5;c.lineJoin='round';c.stroke(luar);c.fillStyle='#8a5c40';c.fill(dalam);
  c.save();c.clip(dalam);const y0=P3(X,0,Z+rz)[1],y1=P3(X,0,Z-rz)[1];c.fillStyle=lg(c,0,y0,0,y1,[[0,'#9a6a48'],[.35,'#5e3c30'],[1,'#33222a']]);c.fillRect(-300,y0-60,1700,y1-y0+140);
  if(o.air){const w=pl(ti(1.02,o.air===1?26:o.air)),gt=o.t||0;c.fillStyle=lg(c,0,y0,0,y1,[[0,'#a9ccd2'],[.4,'#6fa0ae'],[1,'#46707f']]);c.fill(w);c.strokeStyle='#e6f4f4';c.lineWidth=5;c.stroke(w);seed(3);for(let i=0;i<9;i++){const q=P3(X+(R(-.7,.7)+Math.sin(gt*1.3+i)*.03)*rx,o.air===1?26:o.air,Z+R(-.6,.7)*rz);goresan(c,[[q[0]-R(20,52),q[1]],[q[0],q[1]-3],[q[0]+R(20,52),q[1]]],5,'rgba(236,250,250,.75)',1)}}
  else{seed(6);for(let i=0;i<12;i++){const q=P3(X+R(-.6,.6)*rx,40,Z+R(-.3,.8)*rz);cel(c,halus([[q[0]-R(9,20),q[1]+5],[q[0]-6,q[1]-R(7,14)],[q[0]+9,q[1]-R(6,12)],[q[0]+R(12,22),q[1]+6]],1,.8),'#8d8a96','#5d5a68','#2f2b38',3,4)}}
  c.restore();c.strokeStyle='#2c2430';c.lineWidth=5;c.stroke(dalam);
  if(isi){c.save();const p=new Path2D();const dp=dl.slice(n/2).concat([dl[0]]);p.moveTo(-600,-900);p.lineTo(-600,dp[0][1]);dp.forEach(v=>p.lineTo(...v));p.lineTo(1700,dp[dp.length-1][1]);p.lineTo(1700,-900);p.closePath();c.clip(p);isi(c);c.restore()}
  // bongkah aspal di bibir depan
  seed(o.sd2||8);for(let i=0;i<8;i++){const a=Math.PI*(1.08+i*.12)+R(-.05,.05),q=P3(X+Math.cos(a)*rx*1.16,0,Z+Math.sin(a)*rz*1.16),r=R(12,26);cel(c,halus([[q[0]-r,q[1]+6],[q[0]-r*.6,q[1]-r*.7],[q[0]+r*.4,q[1]-r*.8],[q[0]+r,q[1]+2],[q[0],q[1]+10]],1,.6),'#a3a0ac','#74717e','#3a3542',4,5)}};
// riak dan cipratan di garis air sekitar badan
LELE.riak=(c,rx=300,s=1,t=0)=>{for(const[k0,a]of[[1,.95],[1.18,.6]]){const k=k0+Math.sin(t*2.6+k0*4)*.025;c.strokeStyle=`rgba(236,250,250,${a})`;c.lineWidth=8*s/k;c.beginPath();c.ellipse(0,18,rx*k,46*k,0,.08,Math.PI-.08);c.stroke()}};
LELE.ciprat=(c,n,x0,x1,y,h,sd=3,ar=0)=>{seed(sd);for(let i=0;i<n;i++){const x=R(x0,x1),v=R(.3,1),r=R(7,17),xx=x+ar*v*60;c.save();c.translate(xx,y-h*v);c.rotate(ar*.7);cel(c,J2(`M0 ${-r*1.9} Q${r*1.1} ${-r*.2} 0 ${r} Q${-r*1.1} ${-r*.2} 0 ${-r*1.9}Z`),'#bfe4ee','#7fb8c8','#2f6478',3,3);c.restore()}};
// ---------- balon ucapan di koordinat layar. B = baris teks, ekor ke (tx,ty)
LELE.balon=(c,x,y,B,tx,ty,o={})=>{const u=o.u||50;c.font=`800 ${u}px Baloo`;const w=Math.max(...B.map(b=>c.measureText(b).width))+72,h=B.length*u*1.02+48,d=new Path2D();d.roundRect(x-w/2,y-h/2,w,h,40);const s=ty>y?1:-1,bx=cl(tx,x-w/2+70,x+w/2-70),e=new Path2D();e.moveTo(bx-26,y+s*(h/2-6));e.quadraticCurveTo(bx-4,y+s*(h/2+20),tx,ty);e.quadraticCurveTo(bx+26,y+s*(h/2+20),bx+30,y+s*(h/2-6));e.closePath();
  c.save();c.translate(6,9);c.fillStyle='rgba(50,30,50,.25)';c.fill(d);c.restore();c.lineJoin='round';c.strokeStyle='#33211c';c.lineWidth=13;c.stroke(d);c.stroke(e);c.fillStyle='#fffaf0';c.fill(d);c.fill(e);B.forEach((b,i)=>huruf(c,b,x,y-h/2+24+u*.86+i*u*1.02,u,o.f||'#33211c'))};
// ---------- benda
LELE.helm=(c,s=1,r=0,f='#d9503f',b='#9c3230')=>{c.save();c.rotate(r);c.scale(s,s);cel(c,J2('M-72 26 Q-82 -76 4 -80 Q84 -76 76 18 L70 34 L-60 40Z'),f,b,'#3a1618',5,12);cel(c,J2('M0 -30 Q56 -36 78 -14 L78 14 L4 20 Q-8 -6 0 -30Z'),'#33404c','#1c2630','#121a22',4,6);goresan(c,[[16,-20],[44,-24],[64,-14]],6,'rgba(255,255,255,.7)',1);goresan(c,[[-52,-34],[-30,-60],[6,-66]],8,'rgba(255,255,255,.45)',1);goresan(c,[[-44,38],[-20,66],[12,60]],6,'#2a262e',1);c.restore()};
LELE.helmProyek=(c,T,S)=>{const[x,y]=S.kepala;c.save();c.translate(x-2,y-46);cel(c,J2('M-60 0 Q-58 -62 0 -66 Q58 -62 60 0Z'),'#f3c233','#c98f1e','#5a3a10',4,10);goresan(c,[[0,-66],[4,-34],[2,-4]],9,'#c98f1e',1);cel(c,J2('M-74 -4 Q0 16 74 -4 L70 12 Q0 30 -70 12Z'),'#f3c233','#c98f1e','#5a3a10',4,4);c.restore()};
LELE.pelana=(c)=>{cel(c,halus([[-150,-300],[-120,-352],[-40,-344],[60,-350],[130,-378],[150,-330],[120,-250],[60,-190],[-70,-186],[-130,-240]],1,.85),'#b5483e','#833034','#3a1618',7,12);goresan(c,[[-116,-262],[-60,-208],[52,-210],[106,-262]],6,'#f0c25a',1);cel(c,halus([[-132,-316],[-104,-372],[-20,-356],[60,-362],[128,-398],[146,-344],[60,-318],[-60,-314]],1,.85),'#8a5230','#5f3620','#2f1a12',6,8)};
LELE.tutupPanci=(c,s=1,r=0)=>{c.save();c.rotate(r);c.scale(s,s);el(c,0,0,74,74,'#c3ccd2','#3a444c',5);el(c,-4,-5,58,58,'#dfe6ea','#94a0a8',4);c.save();c.beginPath();c.arc(0,0,70,0,TAU);c.clip();c.rotate(-.7);c.fillStyle='rgba(255,255,255,.55)';c.fillRect(-52,-80,18,170);c.fillRect(-26,-80,8,170);c.restore();el(c,0,0,17,17,'#2b2a32','#121216',4);el(c,-5,-5,5,5,'rgba(255,255,255,.6)');c.restore()};
LELE.tiket=(c,n,s=1,r=0)=>{c.save();c.rotate(r);c.scale(s,s);rr(c,-52,-40,104,80,10,'#fff6e0',Lg,5);c.fillStyle='#c8483a';c.fillRect(-48,-36,96,22);huruf(c,'ANTREAN',0,-19,19,'#fffaf0');huruf(c,n,0,30,50,'#33211c');c.restore()};
LELE.cangkul=(c,a,b)=>{const an=Math.atan2(b[1]-a[1],b[0]-a[0]),L=Math.hypot(b[0]-a[0],b[1]-a[1]);c.save();c.translate(...a);c.rotate(an);rr(c,0,-9,L,18,7,'#b98450',Lg,4);c.translate(L-6,0);cel(c,J2('M-24 -16 L22 -20 L40 -8 L50 92 L-20 100 L-26 12Z'),'#9aa6ae','#6b767e','#2a3238',5,8);c.restore()};
LELE.baju=(c,f,b,g)=>{cel(c,J2('M-34 -58 Q0 -40 34 -58 L84 -30 L66 14 L44 2 L46 74 L-46 74 L-44 2 L-66 14 L-84 -30Z'),f,b,g,5,9)};
LELE.celana=(c,f,b,g)=>{cel(c,J2('M-42 -60 L42 -60 L56 74 L14 76 L0 -8 L-14 76 L-56 74Z'),f,b,g,5,9)};
LELE.kotakSuara=(c,s=1)=>{c.save();c.scale(s,s);el(c,0,4,110,16,'rgba(40,24,50,.35)');rr(c,-94,-150,188,152,8,'#e9eef0','#3a444c',5);c.fillStyle='rgba(90,110,130,.25)';c.fillRect(44,-146,46,144);rr(c,-102,-170,204,34,8,'#c8483a','#4a1a18',5);rr(c,-36,-161,72,11,4,'#2a1214');huruf(c,'KOTAK',0,-86,40,'#33211c');huruf(c,'SUARA',0,-46,40,'#33211c');c.restore()};
LELE.umbul=(c,y0=300,sd=1)=>{const P=['#d9503f','#fff6e0','#e2b04a','#3f8f86'];for(const[a,b,l]of[[[-40,y0],[560,y0-40],110],[[560,y0-40],[1130,y0+10],100]]){const q=u=>[mix(a[0],b[0],u),mix(a[1],b[1],u)+l*4*u*(1-u)];goresan(c,[q(0),q(.25),q(.5),q(.75),q(1)],5,'#4a3a3a',1);for(let i=0;i<9;i++){const u=(i+.5)/9,v=q(u),w=q(u+.03),an=Math.atan2(w[1]-v[1],w[0]-v[0]);c.save();c.translate(...v);c.rotate(an);cel(c,J2('M-24 0 L24 0 L0 58Z'),P[i%4],'rgba(60,30,40,.25)',Lg,3.4,0);c.fillStyle=P[i%4];c.fill(J2('M-22 2 L22 2 L0 54Z'));c.restore()}}};
// truk aspal, menghadap kanan. (0,0) = tanah di tengah
LELE.truk=(c)=>{const g='#1c2028';el(c,0,4,470,24,'rgba(40,24,50,.35)');rr(c,-430,-128,860,46,8,'#4a4f5a',g,6);
  const as=halus([[-410,-352],[-330,-410],[-230,-424],[-130,-402],[-40,-420],[60,-390],[120,-352]],1,.8);cel(c,as,'#3a3a46','#24242e','#121218',6,10);seed(2);for(let i=0;i<26;i++)el(c,R(-370,90),R(-396,-362),R(5,12),R(4,8),i%2?'#54545f':'#1c1c24');
  cel(c,J2('M-440 -356 L150 -356 L128 -122 L-404 -122Z'),'#e2953a','#b36b24','#4a2a10',7,14);for(let i=0;i<5;i++){c.strokeStyle='#8f541c';c.lineWidth=9;c.beginPath();c.moveTo(-338+i*108,-346);c.lineTo(-330+i*104,-130);c.stroke()}rr(c,-270,-280,250,84,12,'#fff6e0','#4a2a10',6);huruf(c,'ASPAL',-145,-214,74,'#33211c');
  cel(c,J2('M176 -122 L176 -404 Q178 -428 204 -430 L330 -430 Q360 -428 374 -398 L416 -276 Q440 -270 442 -244 L442 -122Z'),'#d9503f','#a3372f','#3a1618',7,14);cel(c,J2('M214 -396 L322 -396 Q338 -394 346 -376 L380 -282 L214 -282Z'),'#bfe0ea','#8fbccc','#24404e',6,8);goresan(c,[[240,-380],[232,-340],[236,-300]],9,'rgba(255,255,255,.7)',1);rr(c,212,-262,60,14,6,'#7f2a26');el(c,428,-196,17,24,'#ffe9a0','#5a3a10',5);rr(c,392,-150,64,32,8,'#6a707c',g,5);
  for(const x of[-300,-170,300]){el(c,x,-68,72,72,'#24242c',g,6);el(c,x,-68,40,40,'#aab4bc',g,5);el(c,x,-68,14,14,'#56626a',g,4);for(let i=0;i<6;i++)el(c,x+Math.cos(i/6*TAU)*27,-68+Math.sin(i/6*TAU)*27,4.5,4.5,'#56626a')}
  for(const x of[-300,-120,30])uapT(c,x,-440)};
const uapT=(c,x,y)=>{for(const[a,b]of[[0,.5],[16,.35]])goresan(c,[[x+a,y],[x+a+20,y-34],[x+a-6,y-68],[x+a+16,y-104]],12,`rgba(255,255,255,${b})`,1)};LELE.uap=uapT;
LELE.roda=(c,s=1,r=0)=>{c.save();c.scale(s,s);c.rotate(r);el(c,0,0,72,72,'#24242c','#121218',6);el(c,0,0,40,40,'#aab4bc','#121218',5);el(c,0,0,14,14,'#56626a','#121218',4);for(let i=0;i<6;i++)el(c,Math.cos(i/6*TAU)*27,Math.sin(i/6*TAU)*27,4.5,4.5,'#56626a');c.restore()};
// sapi, menghadap kiri ke kamera. pembanding ukuran
LELE.sapi=(c)=>{const f='#c98a54',b='#9a6238',g='#3f2414',p='#f6ead2';el(c,30,4,270,24,'rgba(40,24,50,.35)');for(const x of[-96,190])cel(c,J2(`M${x-26} -190 L${x-20} -14 L${x+22} -14 L${x+28} -190Z`),b,'#7a4a2a',g,6,6);
  goresan(c,[[258,-380],[318,-340],[312,-220],[326,-170]],17,g,1);goresan(c,[[258,-380],[318,-340],[312,-220]],9,f,1);el(c,326,-158,16,30,'#3a2418',g,4);
  cel(c,halus([[-150,-390],[-40,-424],[120,-412],[240,-402],[284,-330],[274,-210],[200,-166],[20,-150],[-120,-170],[-176,-260]],1,.9),f,b,g,7,22);for(const x of[-140,146]){cel(c,J2(`M${x-28} -210 L${x-22} -8 L${x+26} -8 L${x+32} -210Z`),f,b,g,6,8);rr(c,x-25,-26,54,28,8,'#4a3a34',g,5);c.fillStyle=p;c.fillRect(x-20,-74,42,46)}
  // kepala
  c.save();c.translate(-214,-400);for(const q of[-1,1]){cel(c,runcing([[q*46,-74,q*.2],[q*92,-132,q*.1],[q*70,-62,0]]),'#efe3c8','#c9b48c',g,5,4);cel(c,halus([[q*62,-46],[q*128,-64],[q*142,-34],[q*78,-14]],1,.9),f,b,g,5,6)}cel(c,halus([[-66,-70],[0,-92],[66,-70],[74,0],[56,74],[0,100],[-56,74],[-74,0]],1,.9),f,b,g,7,12);cel(c,halus([[-62,46],[0,26],[62,46],[66,86],[0,116],[-66,86]],1,.9),p,'#d3bd97',g,5,8);for(const q of[-1,1]){el(c,q*24,70,8,11,'#5a3828');el(c,q*36,-22,18,21,'#fdf8ee',g,5);el(c,q*36-6,-18,10,12,'#1c0f0c');el(c,q*36-10,-23,3.6,3.6,'#fff');goresan(c,[[q*18,-58-q*5],[q*36,-66],[q*56,-56+q*5]],7,g,1)}goresan(c,[[-16,96],[2,90],[20,98]],6,g,1);c.restore()};
LELE.tumpeng=(c)=>{el(c,0,0,112,26,'#8a5c3c',Lg,5);el(c,0,-6,98,20,'#4f8a3f','#2c5a2c',4);cel(c,J2('M-52 -10 Q-10 -120 2 -128 Q14 -120 54 -10 Q0 8 -52 -10Z'),'#f3c84a','#d09a2a','#6a4412',5,9);for(const[x,f]of[[-74,'#b5683a'],[70,'#d9503f'],[-40,'#fff6e0'],[36,'#b5683a']])el(c,x,-8,21,14,f,Lg,4)};
LELE.selempang=(c,g=0,x=-10,y=-92,r=.5,T='KETUA RT')=>{c.save();c.translate(x,y);c.rotate(r);const p=J2('M-420 -52 L420 -52 L420 52 L-420 52Z');cel(c,p,'#d9503f','#a3372f','#4a1618',7,0);for(const y of[-38,38]){c.fillStyle='#f0c25a';c.fillRect(-420,y-3,840,6)}huruf(c,T,-6,T.length>9?21:24,T.length>9?60:74,'#fff6e0');c.restore()};
// tetes yang beterbangan sejak detik a. (0,0) = asal; vx, vy = kecepatan ke samping dan ke atas
LELE.semprot=(c,t,a,n,vx,vy,sd=3,lebar=120)=>{const u=t-a;if(u<=0||u>1.1)return;seed(sd);for(let i=0;i<n;i++){const x0=R(-lebar,lebar),x=x0+(R(-1,1)*vx+x0*1.1)*u,v=vy*R(.45,1),y=-v*u+900*u*u,r=R(8,18);if(y>40)continue;c.save();c.translate(x,y);c.rotate(Math.atan2(vx*.2,v));cel(c,J2(`M0 ${-r*1.7} Q${r*1.1} ${-r*.2} 0 ${r} Q${-r*1.1} ${-r*.2} 0 ${-r*1.7}Z`),'#bfe4ee','#7fb8c8','#2f6478',3,3);c.restore()}};
// cincin angin sendawa
LELE.angin=(c,t,n=3)=>{for(let i=0;i<n;i++){const u=(t*1.8+i/n)%1;c.strokeStyle=`rgba(255,255,255,${.9*(1-u)})`;c.lineWidth=12;c.beginPath();c.arc(0,0,40+u*210,-.8,.45);c.stroke()}};
for(const k in LELE)PUS['lele'+k[0].toUpperCase()+k.slice(1)]=LELE[k];
})();
