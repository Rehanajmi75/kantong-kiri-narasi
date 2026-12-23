// Manusia 2.5D bersendi untuk Short tanpa Pak Kantong: wajah ekspresif, lengan dan kaki dua ruas (IK),
// pose berdiri, jalan dan bersepeda. Satuan lokal = satuan dunia (tinggi badan sekitar 640), titik asal di tanah
// di bawah pinggul, y negatif ke atas. Dipakai lewat orang(c,X,Z,p) atau orangBelakang/orangDepan saat bersepeda.
const ORANG_GAYA={
  penjual:{kulit:'#b9784a',kulitG:'#8e5532',baju:'#e0663a',bajuG:'#a8442a',celana:'#3d4a5e',celanaG:'#28313f',sandal:'#6a4a34',rambut:'#1f1712',
    topi:{warna:'#2f6f8f',gelap:'#1f4a60'},handuk:'#f1ead8',garis:'#c9473b'},
  ibu:{kulit:'#cf9466',kulitG:'#a56c45',baju:'#6b8f5a',bajuG:'#4a6a3e',celana:'#5a4a6e',celanaG:'#3e3350',sandal:'#8a5a3a',rambut:'#2a1d18',
    kerudung:{warna:'#e3b9c6',gelap:'#b98a99'}},
  pemuda:{kulit:'#c48659',kulitG:'#94603b',baju:'#f2efe6',bajuG:'#c9c3b2',celana:'#2d3b55',celanaG:'#1d2638',sandal:'#30302e',rambut:'#15110f',
    jaket:{warna:'#3b6fa8',gelap:'#284d78'}}};
function ik2(a,b,l1,l2,bend){let dx=b[0]-a[0],dy=b[1]-a[1],d=Math.hypot(dx,dy);const m=l1+l2-.5;if(d>m){dx*=m/d;dy*=m/d;d=m}
  const k=Math.acos(Math.max(-1,Math.min(1,(l1*l1+d*d-l2*l2)/(2*l1*Math.max(d,1e-3))))),base=Math.atan2(dy,dx),an=base+bend*k;
  return[[a[0]+Math.cos(an)*l1,a[1]+Math.sin(an)*l1],[a[0]+dx,a[1]+dy]]}
function strokePts(c,pts,w,col,inkW){c.save();c.lineCap='round';c.lineJoin='round';c.beginPath();c.moveTo(pts[0][0],pts[0][1]);for(const p of pts.slice(1))c.lineTo(p[0],p[1]);
  if(inkW){c.strokeStyle=INK;c.lineWidth=w+inkW*2;c.stroke()}if(col){c.strokeStyle=col;c.lineWidth=w;c.stroke();
    // volume lukisan: kilau tipis di sisi terang dan bayangan di sisi gelap
    c.save();c.translate(-w*.16,-w*.12);c.strokeStyle='rgba(255,244,226,.22)';c.lineWidth=w*.32;c.stroke();c.restore();
    c.save();c.translate(w*.2,w*.16);c.strokeStyle='rgba(40,20,10,.16)';c.lineWidth=w*.3;c.stroke();c.restore()}c.restore()}
// satu kaki: pinggul -> lutut -> pergelangan, lalu telapak dan sandal
function kaki(c,G,hip,foot,f,dark,celanaPanjang){const[kn,an]=ik2(hip,foot,178,172,-f);const s=dark?.82:1,ce=dark?G.celanaG:G.celana,ku=dark?G.kulitG:G.kulit;
  const mid=[mix(kn[0],an[0],celanaPanjang?1:.38),mix(kn[1],an[1],celanaPanjang?1:.38)];
  strokePts(c,[hip,kn,an],46,null,5);
  strokePts(c,[kn,an],38,ku,0);strokePts(c,[hip,kn,mid],54,ce,0);
  // telapak
  const toe=[an[0]+f*58,an[1]+6];strokePts(c,[[an[0]-f*12,an[1]+4],toe],26,null,5);strokePts(c,[[an[0]-f*12,an[1]+4],toe],26,ku,0);
  strokePts(c,[[an[0]-f*20,an[1]+16],[toe[0]+f*6,toe[1]+12]],12,dark?'#4a3424':G.sandal,4);return kn}
// satu lengan: bahu -> siku -> tangan
function lengan(c,G,sh,hand,f,dark,bend=1,lengan_panjang){const[elb,hd]=ik2(sh,hand,122,118,bend*f);const ba=dark?G.bajuG:G.baju,ku=dark?G.kulitG:G.kulit;
  const sl=lengan_panjang?hd:[mix(sh[0],elb[0],.55),mix(sh[1],elb[1],.55)];
  strokePts(c,[sh,elb,hd],30,null,5);strokePts(c,[elb,hd],28,ku,0);strokePts(c,[sh,elb],30,ku,0);strokePts(c,[sh,sl],40,ba,0);
  if(G.jaket){const jw=dark?G.jaket.gelap:G.jaket.warna;strokePts(c,[sh,elb,[mix(elb[0],hd[0],.8),mix(elb[1],hd[1],.8)]],34,jw,0)}
  el_(c,hd[0],hd[1],17,15,ku);return hd}
function el_(c,x,y,rx,ry,f){el(c,x,y,rx,ry,f,INK,4)}
// badan: kaos dengan lipatan, handuk kecil di leher
function badan(c,G,hip,sh,f,lean){const w0=58,w1=66;const ang=Math.atan2(sh[1]-hip[1],sh[0]-hip[0])+Math.PI/2,nx=Math.cos(ang),ny=Math.sin(ang);
  const pts=[[hip[0]-nx*w0,hip[1]-ny*w0],[sh[0]-nx*w1,sh[1]-ny*w1],[sh[0]+nx*w1*.9,sh[1]+ny*w1*.9-4],[hip[0]+nx*w0,hip[1]+ny*w0]];
  const top=G.jaket?G.jaket.warna:G.baju,topG=G.jaket?G.jaket.gelap:G.bajuG;
  c.save();c.fillStyle=lg(c,sh[0]-f*60,sh[1],sh[0]+f*60,hip[1],[[0,topG],[.45,top],[1,top]]);poly(c,pts,null);c.fill();poly(c,pts,null,INK,5);
  if(G.jaket){poly(c,[[mix(sh[0],hip[0],.05)+f*6,sh[1]+10],[mix(sh[0],hip[0],.95)+f*10,hip[1]-6]],null,'#e9e3d3',10,0)}
  // lipatan kaos
  c.globalAlpha=.35;for(let k=0;k<3;k++){const u=.35+k*.18;poly(c,[[mix(sh[0],hip[0],u)-nx*40,mix(sh[1],hip[1],u)-ny*40],[mix(sh[0],hip[0],u+.05)+nx*10,mix(sh[1],hip[1],u+.05)+ny*10]],null,topG,4,0)}c.globalAlpha=1;
  // celana di pinggang
  poly(c,[[hip[0]-nx*w0,hip[1]-ny*w0],[hip[0]+nx*w0,hip[1]+ny*w0],[hip[0]+nx*w0*.95,hip[1]+ny*w0+30],[hip[0]-nx*w0*.95,hip[1]-ny*w0+30]],G.celana,INK,5);
  c.restore()}
// kepala dengan wajah: p.talk (mulut), p.smile, p.brow, p.look [x,y], p.blink, p.yaw (arah wajah 0..1 tiga perempat)
function kepala(c,G,nk,f,p,t){const r=56,hx=nk[0]+f*6,hy=nk[1]-58+(p.nod||0)*6;
  strokePts(c,[[nk[0],nk[1]+10],[nk[0]+f*4,nk[1]-20]],34,G.kulit,5);
  if(G.handuk){strokePts(c,[[nk[0]-f*30,nk[1]+4],[nk[0]+f*26,nk[1]+8]],22,G.handuk,4);strokePts(c,[[nk[0]+f*24,nk[1]+6],[nk[0]+f*34,nk[1]+70+Math.sin(t*6)*3]],20,G.handuk,4);
    poly(c,[[nk[0]+f*26,nk[1]+50],[nk[0]+f*36,nk[1]+50]],null,G.garis,5,0)}
  if(G.kerudung){const k=G.kerudung;el(c,hx-f*4,hy+8,r+16,r+20,k.warna,INK,5);poly(c,[[hx-f*(r+10),hy+20],[hx+f*(r+8),hy+30],[nk[0]+f*60,nk[1]+70],[nk[0]-f*70,nk[1]+60]],k.warna,INK,5)}
  // telinga di sisi belakang
  if(!G.kerudung)el(c,hx-f*44,hy+4,13,17,G.kulitG,INK,4);
  el(c,hx,hy,r,r*1.05,G.kulit,INK,5);
  c.save();el(c,hx,hy,r,r*1.05,null);c.clip();c.fillStyle=rg(c,hx+f*20,hy-20,10,r*1.4,[[0,'rgba(255,230,200,.25)'],[1,'rgba(90,40,20,.25)']]);c.fillRect(hx-r,hy-r*1.1,2*r,2.2*r);c.restore();
  if(!G.kerudung){// rambut
    c.save();el(c,hx,hy,r+1,r*1.05+1,null);c.clip();poly(c,[[hx-r*1.2,hy-r*1.3],[hx+r*1.2,hy-r*1.3],[hx+r*1.1,hy-r*.25],[hx+f*r*.2,hy-r*.45],[hx-f*r*.5,hy-r*.1],[hx-f*r*1.1,hy+r*.2]],G.rambut);c.restore();el(c,hx,hy,r,r*1.05,null,INK,5)}
  if(G.topi){const T=G.topi;// topi pet, lidah ke depan
    c.save();c.beginPath();c.ellipse(hx-f*2,hy-r*.32,r*1.02,r*.78,0,Math.PI,TAU);c.closePath();c.fillStyle=T.warna;c.fill();c.strokeStyle=INK;c.lineWidth=5;c.stroke();
    poly(c,[[hx+f*r*.4,hy-r*.36],[hx+f*r*1.45,hy-r*.28],[hx+f*r*1.4,hy-r*.18],[hx+f*r*.3,hy-r*.22]],T.gelap,INK,5);el(c,hx-f*4,hy-r*1.08,7,5,T.gelap,INK,3);c.restore()}
  // wajah tiga perempat ke arah f
  const fx=hx+f*r*.32,ey=hy-r*.05,lk=p.look||[0,0],bl=Math.max(0,Math.min(1,p.blink||0));
  for(const[k,dx,s]of[[0,-.42,.82],[1,.34,1]]){const ex=fx+f*dx*r,rx=10*s,ry=13*s*(1-bl*.92);
    if(ry>1.5){el(c,ex,ey,rx,ry,'#fffaf0',INK,3);el(c,ex+lk[0]*4*s+f*2,ey+lk[1]*4*s,6.5*s,Math.min(ry,8.5*s),'#2a1a12');el(c,ex+lk[0]*4*s+f*4,ey+lk[1]*4*s-3,2.2*s,2.2*s,'#fff')}
    else poly(c,[[ex-rx,ey],[ex+rx,ey]],null,INK,3,0);
    const br=p.brow||0;poly(c,[[ex-12*s,ey-22-br*4+(k?0:2)*f*br],[ex+12*s,ey-24-br*6]],null,G.rambut,5,0)}
  // hidung dan pipi
  pth(c,`M${fx+f*r*.22} ${ey+2} q${f*14} 16 ${-f*2} 22`,null,G.kulitG,4);
  c.globalAlpha=.28;el(c,fx+f*r*.5,ey+22,13,8,'#e0665a');el(c,fx-f*r*.36,ey+22,10,7,'#e0665a');c.globalAlpha=1;
  // mulut: senyum + bicara
  const mx=fx+f*r*.06,my=hy+r*.5,ta=Math.max(0,Math.min(1,p.talk||0)),sm=p.smile===undefined?.5:p.smile;
  if(ta>.12){el(c,mx,my+2,12+ta*4,4+ta*12,'#6a2a22',INK,3);el(c,mx,my+6+ta*6,7,3+ta*3,'#d4685e')}
  else pth(c,`M${mx-15} ${my-sm*4} Q${mx} ${my+sm*12} ${mx+15} ${my-sm*4}`,null,INK,4);
  // kumis tipis untuk penjual
  if(G.topi)pth(c,`M${mx-14} ${my-9} q14 -6 28 0`,null,G.rambut,4)}
// posisi sendi untuk pose
function pose(p,t){const f=p.f||1,o={f};
  if(p.mode=='sepeda'){const B=p.bike||SEPEDA;const th=p.crank||0;o.hip=[B.seat[0]*f,B.seat[1]+12];o.sh=[B.seat[0]*f+f*70,B.seat[1]-175+Math.sin(th*2)*2];
    o.fa=[B.bb[0]*f+Math.cos(th)*B.cr*f,B.bb[1]+Math.sin(th)*B.cr];o.fb=[B.bb[0]*f-Math.cos(th)*B.cr*f,B.bb[1]-Math.sin(th)*B.cr];
    o.ha=[B.bar[0]*f-f*6,B.bar[1]+6];o.hb=[B.bar[0]*f-f*20,B.bar[1]+10];if(p.handA)o.ha=p.handA;if(p.handB)o.hb=p.handB;
    if(p.berdiri){o.hip=[B.bb[0]*f-f*30,B.bb[1]-330];o.sh=[o.hip[0]+f*40,o.hip[1]-180]}}
  else if(p.mode=='jalan'){const ph=p.phase||0,st=70;o.hip=[0,-352+Math.abs(Math.sin(ph))*-8];o.sh=[f*10,-530+Math.abs(Math.sin(ph))*-8];
    o.fa=[f*Math.sin(ph)*st,-Math.max(0,Math.cos(ph))*34];o.fb=[-f*Math.sin(ph)*st,-Math.max(0,-Math.cos(ph))*34];
    o.ha=[-f*Math.sin(ph)*55+f*8,-310];o.hb=[f*Math.sin(ph)*55+f*8,-310]}
  else{o.hip=[0,-352];o.sh=[f*6,-530];o.fa=[f*22,0];o.fb=[-f*30,0];o.ha=p.handA||[f*30,-300];o.hb=p.handB||[-f*24,-305]}
  if(p.lean)o.sh=[o.sh[0]+f*p.lean,o.sh[1]+Math.abs(p.lean)*.3];o.nk=[o.sh[0]+f*8,o.sh[1]-14];return o}
// gambar orang ke layar: X,Z di dunia, s skala tambahan. bagian: 'belakang' (kaki dan lengan jauh), 'depan' (sisanya) atau 'semua'
function orang(c,G,X,Z,p,t,bagian='semua',Y=0){const q=P3(X,Y,Z),k=q[2]*(p.s||1);if(q[3]<60)return;const o=pose(p,t),f=o.f;
  c.save();c.translate(q[0],q[1]);c.scale(k,k);
  if(bagian!='depan'){kaki(c,G,o.hip,o.fb,f,1,p.celanaPanjang);lengan(c,G,o.sh,o.hb,f,1,p.bendB||1,p.lenganPanjang)}
  if(bagian!='belakang'){badan(c,G,o.hip,o.sh,f);kaki(c,G,o.hip,o.fa,f,0,p.celanaPanjang);kepala(c,G,o.nk,f,p,t);lengan(c,G,o.sh,o.ha,f,0,p.bendA||1,p.lenganPanjang);
    if(p.pegang)p.pegang(c,o.ha)}
  c.restore()}
function bayang(c,X,Z,rx=120){shade(c,X,Z,rx,34,.3)}
// ------------------------------------------------------------ sepeda kopi keliling (starling)
const SEPEDA={rw:[-205,-118],fw:[215,-118],r:118,bb:[0,-112],cr:52,seat:[-70,-388],bar:[150,-430]};
function sepeda(c,X,Z,f,t,o={}){const q=P3(X,0,Z),k=q[2];if(q[3]<60)return;const B=SEPEDA,roll=o.roll||0;
  c.save();c.translate(q[0],q[1]);c.scale(k,k);
  const P=(p)=>[p[0]*f,p[1]];
  // rak belakang: termos dan kotak es
  const rk=[B.rw[0]*f,B.rw[1]-150];
  rr(c,rk[0]-110,rk[1]-14,220,20,6,'#6c7378',INK,4);
  if(o.listrik){const bx=rk[0];rr(c,bx-100,rk[1]-190,200,176,14,'#f1e3c8',INK,5);rr(c,bx-100,rk[1]-190,200,40,10,'#7a4a2a',INK,4);c.save();c.font='800 34px Baloo';c.fillStyle='#7a4a2a';c.textAlign='center';c.fillText('KOPI',bx,rk[1]-110);c.fillText('SUSU',bx,rk[1]-74);c.restore()}else{
  const te=[rk[0]-f*40,rk[1]-14];rr(c,te[0]-42,te[1]-150,84,150,14,'#c8302c',INK,5);rr(c,te[0]-30,te[1]-170,60,24,6,'#efe4c8',INK,4);rr(c,te[0]-42,te[1]-92,84,16,4,'#f3d24a',INK,3);
  c.save();c.font='800 26px Baloo';c.fillStyle='#fff6dc';c.textAlign='center';c.fillText('PANAS',te[0],te[1]-40);c.restore();
  const es=[rk[0]+f*58,rk[1]-14];rr(c,es[0]-56,es[1]-96,112,96,10,'#eef2f2',INK,5);rr(c,es[0]-60,es[1]-108,120,20,6,'#d6e4e8',INK,4);
  c.save();c.font='800 34px Baloo';c.fillStyle='#3a8fc0';c.textAlign='center';c.fillText('ES',es[0],es[1]-36);c.restore();
  }
  // roda
  for(const w of[B.rw,B.fw]){const W0=P(w);el(c,W0[0],W0[1],B.r,B.r,null,INK,12);el(c,W0[0],W0[1],B.r-4,B.r-4,null,'#3a3a3c',7);
    for(let i=0;i<12;i++){const a=roll+i*TAU/12;poly(c,[[W0[0],W0[1]],[W0[0]+Math.cos(a)*(B.r-8),W0[1]+Math.sin(a)*(B.r-8)]],null,'#b9bec4',2,0)}el(c,W0[0],W0[1],10,10,'#8d949a',INK,3)}
  // rangka
  const bb=P(B.bb),sp=P([B.seat[0]+8,B.seat[1]+30]),hd=P([B.bar[0]-34,B.bar[1]+70]),rw=P(B.rw),fw=P(B.fw);
  for(const[a,b,w]of[[rw,bb,16],[rw,sp,14],[bb,sp,18],[bb,hd,18],[sp,hd,16],[hd,fw,15]]){strokePts(c,[a,b],w,o.listrik?'#2c2f36':'#1f5f7a',4)}
  if(o.listrik){const m=[mix(bb[0],hd[0],.45),mix(bb[1],hd[1],.45)];c.save();c.translate(m[0],m[1]);c.rotate(Math.atan2(hd[1]-bb[1],hd[0]-bb[0]));rr(c,-70,-22,140,44,10,'#3f9a5a',INK,4);c.fillStyle='#e9f7ec';c.fillRect(-50,-6,30,12);c.restore()}
  strokePts(c,[sp,P([B.seat[0],B.seat[1]+6])],12,'#9aa0a6',4);rr(c,P(B.seat)[0]-46,B.seat[1]-10,92,22,10,'#2a2422',INK,4);
  strokePts(c,[hd,P(B.bar)],12,'#9aa0a6',4);strokePts(c,[P(B.bar),P([B.bar[0]-40,B.bar[1]+4])],14,'#2a2422',4);
  // renteng kopi: beberapa untai saset digantung di batang depan setang, bergoyang saat jalan
  if(!o.listrik){const hb=P([B.bar[0]-30,B.bar[1]+40]),hk=P([B.bar[0]-150,B.bar[1]+70]);strokePts(c,[hb,hk],8,'#8d949a',3);
   const cols=[['#c8302c','#f3d24a'],['#1d4f9a','#e9edf2'],['#7a3e1d','#f0c070'],['#2e7d4f','#f7e6b0'],['#c8302c','#f3d24a']];
   for(let i=0;i<5;i++){const u=i/4,ax=mix(hb[0],hk[0],u),ay=mix(hb[1],hk[1],u),sw=Math.sin(t*4.5+i*.9)*(o.ayun===undefined?.1:o.ayun)-(o.lari||0)*.22*f;
    c.save();c.translate(ax,ay);c.rotate(sw);const cl=cols[i];for(let j=0;j<8;j++){const y=6+j*25;rr(c,-15,y,30,23,4,cl[0],INK,2.5);rr(c,-15,y+15,30,5,1,cl[1]);c.fillStyle='rgba(255,255,255,.35)';c.fillRect(-11,y+3,6,10)}c.restore()}}
  // gelas plastik bertumpuk di setang
  const gl=[P(B.bar)[0]-f*10,B.bar[1]-10];for(let j=0;j<4;j++)poly(c,[[gl[0]-18,gl[1]-j*10],[gl[0]+18,gl[1]-j*10],[gl[0]+14,gl[1]-j*10-28],[gl[0]-14,gl[1]-j*10-28]],'rgba(235,245,250,.8)',INK,2);
  // pedal dan engkol
  const th=o.crank||0;for(const s of[1,-1]){const pe=[bb[0]+Math.cos(th)*B.cr*f*s,bb[1]+Math.sin(th)*B.cr*s];strokePts(c,[bb,pe],10,'#8d949a',3);rr(c,pe[0]-22,pe[1]-6,44,12,4,'#2a2422',INK,3)}
  el(c,bb[0],bb[1],22,22,'#8d949a',INK,4);
  // standar
  if(o.standar)strokePts(c,[[bb[0]-f*40,bb[1]],[bb[0]-f*70,-2]],9,'#7c8288',3);
  c.restore()}
