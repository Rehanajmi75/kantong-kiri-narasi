// Manusia 2.5D versi lukis: bagian tubuh dilukis dengan paint() (butir, bayangan, garis tinta seperti Pak Kantong),
// lalu disusun dengan sendi IK. Pandangan 'depan' (tiga perempat, menghadap kamera) untuk menjelaskan,
// pandangan 'samping' untuk bersepeda dan berjalan. Satuan lokal = satuan dunia, asal di tanah di bawah pinggul.
const KT=2; // resolusi tekstur: 2 piksel per satuan
const GAYA={
  penjual:{kulit:['#e2a77a','#c88556','#9a5a35'],baju:['#f08a5a','#d86438','#a8442a'],celana:['#6f7a5a','#566045','#3a4130'],rambut:'#1f1712',
    topi:['#3f86a8','#2f6f8f','#1d4a60'],handuk:['#f6f1e4','#e2d9c3','#c9473b'],sandal:'#6a4a34',kumis:1},
  kantor:{kulit:['#e8b48a','#cf9466','#a56c45'],baju:['#fbfaf5','#e9e6dc','#c9c3b2'],celana:['#4a5570','#36405a','#232a3d'],rambut:'#191311',
    dasi:'#2f5f9a',tali:'#c93a3a',sepatu:'#2a2220',celanaPanjang:1,lenganPanjang:1},
  barista:{kulit:['#e6ad80','#cb8b5c','#a0623a'],baju:['#3a3d44','#2a2c32','#191a1e'],celana:['#4f6b8f','#3d5576','#283a55'],rambut:'#17110e',
    topi:['#c8a070','#a8804f','#7a5a32'],sepatu:'#f2efe6',celanaPanjang:1},
  ojol:{kulit:['#d99c6c','#bd7f52','#8e5532'],baju:['#7fd06a','#4fae3e','#2f7a28'],celana:['#3b3f48','#2c2f36','#1c1e23'],rambut:'#15110f',
    helm:['#5ec04c','#3f9a30','#2a6a20'],sepatu:'#30302e',celanaPanjang:1,lenganPanjang:1}};
const TEX={};
function cylG(c,w,h,cols){const g=lg(c,0,0,w,0,[[0,cols[1]],[.28,cols[0]],[.62,cols[1]],[1,cols[2]]]);c.fillStyle=g;c.fillRect(0,0,w,h)}
// tekstur anggota badan: silinder dilukis, dipakai dengan drawImage di sepanjang tulang
function texLimb(key,cols,folds){TEX[key]=paint(64*KT,256*KT,c=>{cylG(c,64*KT,256*KT,cols);
    if(folds){c.globalAlpha=.35;for(let i=0;i<folds;i++){const y=(40+i*190/folds)*KT;c.beginPath();c.moveTo(8*KT,y);c.quadraticCurveTo(32*KT,y+14*KT,58*KT,y-4*KT);c.strokeStyle=cols[2];c.lineWidth=5*KT;c.stroke()}c.globalAlpha=1}},
  {passes:[[9,1.6,10],[5,1.1,12],[3,.5,14]],flow:()=>Math.PI/2})}
// badan depan: kaos atau kemeja dengan lipatan, kerah, saku
function texTorso(key,G,side){const W0=240,H0=230;TEX[key]=paint(W0*KT,H0*KT,c=>{c.scale(KT,KT);const cx=W0/2,sw=side?58:92,ww=side?60:72;
    const pth0=()=>{c.beginPath();c.moveTo(cx-24,12);c.quadraticCurveTo(cx-sw*.75,14,cx-sw,46);c.quadraticCurveTo(cx-sw-10,74,cx-sw+2,104);c.quadraticCurveTo(cx-ww-6,160,cx-ww,196);c.quadraticCurveTo(cx-ww-4,212,cx-ww+2,222);
      c.lineTo(cx+ww-2,222);c.quadraticCurveTo(cx+ww+4,212,cx+ww,190);c.quadraticCurveTo(cx+ww+6,160,cx+sw-2,104);c.quadraticCurveTo(cx+sw+10,74,cx+sw,46);c.quadraticCurveTo(cx+sw*.75,14,cx+24,12);c.quadraticCurveTo(cx,28,cx-24,12);c.closePath()};
    pth0();c.save();c.clip();c.fillStyle=rg(c,cx-50,50,10,260,[[0,G.baju[0]],[.45,G.baju[1]],[1,G.baju[2]]]);c.fillRect(0,0,W0,H0);
    // lipatan dari ketiak dan perut
    c.globalAlpha=.4;c.strokeStyle=G.baju[2];c.lineWidth=5;for(const[a,b,x2,y2]of[[cx-sw+14,96,cx-20,140],[cx+sw-14,98,cx+22,146],[cx-ww+10,186,cx-6,176],[cx+ww-10,180,cx+10,196]]){c.beginPath();c.moveTo(a,b);c.quadraticCurveTo((a+x2)/2,(b+y2)/2+14,x2,y2);c.stroke()}
    c.globalAlpha=.25;c.strokeStyle=G.baju[0];c.lineWidth=7;c.beginPath();c.moveTo(cx-sw+20,48);c.quadraticCurveTo(cx-40,40,cx-30,90);c.stroke();c.globalAlpha=1;
    if(G.dasi&&!side){pth(c,`M${cx-10} 26 L${cx+10} 26 L${cx+14} 150 L${cx} 172 L${cx-14} 150Z`,G.dasi);for(let i=0;i<6;i++)poly(c,[[cx-12,50+i*22],[cx+12,40+i*22]],null,'rgba(255,255,255,.25)',4,0)}
    if(G.dasi){poly(c,[[cx,28],[cx,222]],null,G.baju[2],3,0);for(let i=0;i<4;i++)el(c,cx+5,70+i*40,3,3,G.baju[2])}
    if(!G.dasi&&!side)rr(c,cx+30,70,34,40,6,G.baju[1]);
    c.restore()},
  {passes:[[12,1.6,10],[6,1.2,12],[3,.5,14]],flow:(x,y)=>1.4+Math.sin(x*.01)*.4,ink:c=>{c.scale(KT,KT);const cx=W0/2,sw=side?58:92,ww=side?60:72;
    c.beginPath();c.moveTo(cx-24,12);c.quadraticCurveTo(cx-sw*.75,14,cx-sw,46);c.quadraticCurveTo(cx-sw-10,74,cx-sw+2,104);c.quadraticCurveTo(cx-ww-6,160,cx-ww,196);c.quadraticCurveTo(cx-ww-4,212,cx-ww+2,222);
    c.lineTo(cx+ww-2,222);c.quadraticCurveTo(cx+ww+4,212,cx+ww,190);c.quadraticCurveTo(cx+ww+6,160,cx+sw-2,104);c.quadraticCurveTo(cx+sw+10,74,cx+sw,46);c.quadraticCurveTo(cx+sw*.75,14,cx+24,12);P(c,null,INK,5);
    c.beginPath();c.moveTo(cx-24,12);c.quadraticCurveTo(cx,30,cx+24,12);P(c,null,INK,4);
    if(G.dasi){c.beginPath();c.moveTo(cx-24,12);c.lineTo(cx-4,40);c.lineTo(cx-2,22);P(c,null,INK,3);c.beginPath();c.moveTo(cx+24,12);c.lineTo(cx+4,40);c.lineTo(cx+2,22);P(c,null,INK,3)}}})}
// kepala tanpa wajah (wajah digambar tiap frame): bentuk bulat dengan rahang, telinga, rambut, topi/helm
function texHead(key,G,side){const W0=200,H0=220;TEX[key]=paint(W0*KT,H0*KT,c=>{c.scale(KT,KT);const cx=100,cy=120;
    if(!side){el(c,cx-70,cy+8,13,19,G.kulit[1]);el(c,cx+70,cy+8,13,19,G.kulit[1])}else el(c,cx-30,cy+6,13,18,G.kulit[1]);
    pth(c,`M${cx-66} ${cy-10} C${cx-68} ${cy-80} ${cx+68} ${cy-80} ${cx+66} ${cy-10} C${cx+64} ${cy+48} ${cx+34} ${cy+82} ${cx} ${cy+84} C${cx-34} ${cy+82} ${cx-64} ${cy+48} ${cx-66} ${cy-10}Z`,
      rg(c,cx-22,cy-26,8,120,[[0,G.kulit[0]],[.6,G.kulit[1]],[1,G.kulit[2]]]));
    c.fillStyle='rgba(225,110,90,.25)';el(c,cx-38,cy+30,18,11,c.fillStyle);el(c,cx+38,cy+30,18,11,c.fillStyle);
    // rambut di bawah topi / di samping
    pth(c,`M${cx-66} ${cy-6} C${cx-70} ${cy-60} ${cx-30} ${cy-78} ${cx} ${cy-78} C${cx+30} ${cy-78} ${cx+70} ${cy-60} ${cx+66} ${cy-6} C${cx+58} ${cy-30} ${cx+40} ${cy-44} ${cx} ${cy-44} C${cx-40} ${cy-44} ${cx-58} ${cy-30} ${cx-66} ${cy-6}Z`,G.rambut);
    if(G.topi){pth(c,`M${cx-70} ${cy-30} C${cx-72} ${cy-104} ${cx+72} ${cy-104} ${cx+70} ${cy-30} Q${cx} ${cy-44} ${cx-70} ${cy-30}Z`,rg(c,cx-20,cy-80,6,120,[[0,G.topi[0]],[.6,G.topi[1]],[1,G.topi[2]]]));
      pth(c,`M${cx-62} ${cy-34} Q${cx} ${cy-50} ${cx+62} ${cy-34} Q${cx+40} ${cy-14} ${cx} ${cy-16} Q${cx-40} ${cy-14} ${cx-62} ${cy-34}Z`,G.topi[2]);el(c,cx,cy-96,8,5,G.topi[2])}
    if(G.helm){pth(c,`M${cx-76} ${cy-6} C${cx-80} ${cy-110} ${cx+80} ${cy-110} ${cx+76} ${cy-6} Q${cx} ${cy-30} ${cx-76} ${cy-6}Z`,rg(c,cx-20,cy-80,6,140,[[0,G.helm[0]],[.6,G.helm[1]],[1,G.helm[2]]]))}
  },{passes:[[10,1.6,9],[5,1.2,11],[3,.5,12]],flow:(x)=>1.2+(x-200)*.004,ink:c=>{c.scale(KT,KT);const cx=100,cy=120;
    pth(c,`M${cx-66} ${cy-10} C${cx-68} ${cy-80} ${cx+68} ${cy-80} ${cx+66} ${cy-10} C${cx+64} ${cy+48} ${cx+34} ${cy+82} ${cx} ${cy+84} C${cx-34} ${cy+82} ${cx-64} ${cy+48} ${cx-66} ${cy-10}Z`,null,INK,5);
    if(!side){el(c,cx-70,cy+8,13,19,null,INK,4);el(c,cx+70,cy+8,13,19,null,INK,4)}
    if(G.topi){pth(c,`M${cx-70} ${cy-30} C${cx-72} ${cy-104} ${cx+72} ${cy-104} ${cx+70} ${cy-30}`,null,INK,5);pth(c,`M${cx-62} ${cy-34} Q${cx} ${cy-50} ${cx+62} ${cy-34} Q${cx+40} ${cy-14} ${cx} ${cy-16} Q${cx-40} ${cy-14} ${cx-62} ${cy-34}Z`,null,INK,4)}
    if(G.helm)pth(c,`M${cx-76} ${cy-6} C${cx-80} ${cy-110} ${cx+80} ${cy-110} ${cx+76} ${cy-6} Q${cx} ${cy-30} ${cx-76} ${cy-6}Z`,null,INK,5)}})}
function buildOrang(){seed(55);for(const[k,G]of Object.entries(GAYA)){texTorso(k+'_t',G,0);texTorso(k+'_ts',G,1);texHead(k+'_h',G,0);texHead(k+'_hs',G,1);
  texLimb(k+'_kulit',G.kulit,0);texLimb(k+'_baju',G.baju,G.lenganPanjang?3:1);texLimb(k+'_celana',G.celana,2)}}
// ---------------------------------------------------------------- menggambar
function ik(a,b,l1,l2,bend){let dx=b[0]-a[0],dy=b[1]-a[1],d=Math.hypot(dx,dy);const m=l1+l2-.5;if(d>m){dx*=m/d;dy*=m/d;d=m}
  const k=Math.acos(cl((l1*l1+d*d-l2*l2)/(2*l1*Math.max(d,1e-3)),-1,1)),an=Math.atan2(dy,dx)+bend*k;return[[a[0]+Math.cos(an)*l1,a[1]+Math.sin(an)*l1],[a[0]+dx,a[1]+dy]]}
function capsule(c,a,b,r){const an=Math.atan2(b[1]-a[1],b[0]-a[0]),nx=-Math.sin(an)*r,ny=Math.cos(an)*r;c.beginPath();c.moveTo(a[0]+nx,a[1]+ny);c.lineTo(b[0]+nx,b[1]+ny);c.arc(b[0],b[1],r,an+Math.PI/2,an-Math.PI/2,true);c.lineTo(a[0]-nx,a[1]-ny);c.arc(a[0],a[1],r,an-Math.PI/2,an+Math.PI/2,true);c.closePath()}
// segmen bertekstur: tinta dulu (lewat inkSeg), lalu isi tekstur dengan bayangan arah cahaya
function segFill(c,tex,a,b,r0,r1){const L=Math.hypot(b[0]-a[0],b[1]-a[1]),an=Math.atan2(b[1]-a[1],b[0]-a[0]);c.save();c.translate(a[0],a[1]);c.rotate(an-Math.PI/2);
  c.beginPath();c.moveTo(-r0,0);c.lineTo(-r1,L);c.arc(0,L,r1,Math.PI,0,true);c.lineTo(r0,0);c.arc(0,0,r0,0,Math.PI,true);c.closePath();c.clip();
  const flip=Math.cos(an)<0;if(flip){c.scale(-1,1)}c.drawImage(tex,-Math.max(r0,r1),-r0,2*Math.max(r0,r1),L+r0+r1);c.restore()}
function segInk(c,a,b,r0,r1,w=5){const L=Math.hypot(b[0]-a[0],b[1]-a[1]),an=Math.atan2(b[1]-a[1],b[0]-a[0]);c.save();c.translate(a[0],a[1]);c.rotate(an-Math.PI/2);
  c.beginPath();c.moveTo(-r0-w,0);c.lineTo(-r1-w,L);c.arc(0,L,r1+w,Math.PI,0,true);c.lineTo(r0+w,0);c.arc(0,0,r0+w,0,Math.PI,true);c.closePath();c.fillStyle=INK;c.fill();c.restore()}
// tangan: telapak bulat dengan ibu jari, pose 'buka', 'genggam', 'tunjuk'
function tangan(c,G,p,an,pose,f,s=1){c.save();c.translate(p[0],p[1]);c.rotate(an);c.scale(s,s*f);const sk=rg(c,-6,-6,2,34,[[0,G.kulit[0]],[.7,G.kulit[1]],[1,G.kulit[2]]]);
  if(pose=='tunjuk'){rr(c,-4,-16,30,30,12,sk,INK,4);pth(c,'M20 -10 L52 -8 Q58 -4 52 0 L22 2',sk,INK,4);pth(c,'M6 12 Q14 24 24 14',sk,INK,4)}
  else if(pose=='genggam'){el(c,10,0,20,18,sk,INK,4);pth(c,'M2 -10 Q16 -22 26 -8',null,INK,3);pth(c,'M8 14 Q18 22 26 10',null,G.kulit[2],3)}
  else{pth(c,'M-4 -16 Q20 -26 40 -14 Q50 -6 44 4 Q46 14 36 18 Q20 24 -4 16Z',sk,INK,4);for(const y of[-8,0,8])pth(c,`M28 ${y} L40 ${y+1}`,null,G.kulit[2],2.5);pth(c,'M6 -14 Q12 -30 24 -26',sk,INK,4)}
  c.restore()}
// wajah di atas tekstur kepala: mata besar agar terbaca di layar ponsel
function wajah(c,G,hx,hy,p,side,f){const lk=p.look||[0,0],bl=cl(p.blink||0,0,1),br=p.brow===undefined?.3:p.brow,ta=cl(p.talk||0,0,1),sm=p.smile===undefined?.6:p.smile;
  const yaw=side?f*.55:(p.yaw||0);const ox=yaw*34;
  for(const s of side?[1]:[-1,1]){const ex=hx+ox+s*26*(1-Math.abs(yaw)*.35)+(side?f*14:0),ey=hy+4,sc=side?.95:1-s*yaw*.18,rx=15*sc,ry=19*sc*(1-bl*.9);
    if(ry>2){el(c,ex,ey,rx,ry,'#fffdf6',INK,3.5);const ix=ex+lk[0]*6+ox*.12,iy=ey+lk[1]*6+2;el(c,ix,iy,10*sc,Math.min(12*sc,ry),'#3a2414');el(c,ix,iy,5.5*sc,Math.min(6.5*sc,ry),'#120a06');el(c,ix+3.5,iy-4,3.2,3.2,'#fff');el(c,ix-3,iy+3,1.6,1.6,'rgba(255,255,255,.8)')}
    else pth(c,`M${ex-rx} ${ey} Q${ex} ${ey+6} ${ex+rx} ${ey}`,null,INK,4);
    pth(c,`M${ex-16*sc} ${ey-24-br*5+s*br*2} Q${ex} ${ey-32-br*8} ${ex+16*sc} ${ey-25-br*4-s*br*2}`,null,G.rambut,7)}
  // hidung
  pth(c,`M${hx+ox*1.2-2} ${hy+14} Q${hx+ox*1.2+8} ${hy+30} ${hx+ox*1.2-4} ${hy+34}`,null,G.kulit[2],4);
  // kumis
  const mx=hx+ox*1.1,my=hy+50;if(G.kumis)pth(c,`M${mx-22} ${my-6} Q${mx-10} ${my-14} ${mx} ${my-9} Q${mx+10} ${my-14} ${mx+22} ${my-6} Q${mx+10} ${my-2} ${mx} ${my-6} Q${mx-10} ${my-2} ${mx-22} ${my-6}Z`,'#2a1d16',INK,2);
  if(ta>.1){const h=6+ta*14;pth(c,`M${mx-16} ${my} Q${mx} ${my-4} ${mx+16} ${my} Q${mx+10} ${my+h} ${mx} ${my+h+2} Q${mx-10} ${my+h} ${mx-16} ${my}Z`,'#6a2a22',INK,3.5);el(c,mx,my+h-3,8,3+ta*2,'#d86a60');rr(c,mx-10,my-1,20,4,2,'#fffaf0')}
  else pth(c,`M${mx-18} ${my-2-sm*3} Q${mx} ${my+sm*16} ${mx+18} ${my-2-sm*3}`,null,INK,4.5);
  if(G.helm&&!side){pth(c,`M${hx-62} ${hy-36} Q${hx} ${hy-58} ${hx+62} ${hy-36}`,null,'rgba(200,240,255,.7)',8)}}
// pose -> sendi
function sendi(p){const f=p.f||1,front=p.view!='samping';const o={f,front};
  if(p.mode=='sepeda'){const B=p.bike||SEPEDA,th=p.crank||0;o.hip=[B.seat[0]*f,B.seat[1]+14];o.sh=[o.hip[0]+f*62,o.hip[1]-165];
    o.fa=[B.bb[0]*f+Math.cos(th)*B.cr*f,B.bb[1]+Math.sin(th)*B.cr];o.fb=[B.bb[0]*f-Math.cos(th)*B.cr*f,B.bb[1]-Math.sin(th)*B.cr];
    o.ha=[B.bar[0]*f-f*8,B.bar[1]+8];o.hb=[B.bar[0]*f-f*22,B.bar[1]+12];o.front=false}
  else if(p.mode=='jalan'){const ph=p.phase||0;o.hip=[0,-284-Math.abs(Math.sin(ph))*8];o.sh=[f*8,o.hip[1]-178];o.fa=[f*Math.sin(ph)*72,-Math.max(0,Math.cos(ph))*30];o.fb=[-f*Math.sin(ph)*72,-Math.max(0,-Math.cos(ph))*30];
    o.ha=[-f*Math.sin(ph)*46+f*6,-180];o.hb=[f*Math.sin(ph)*46+f*6,-180];o.front=false}
  else{const sw=Math.sin((p.t||0)*1.6)*3;o.hip=[4,-284];o.sh=[0,-462+sw*.3];o.fa=front?[-52,0]:[f*22,0];o.fb=front?[60,-4]:[-f*30,0];o.ha=p.handA||(front?[-136,-246]:[f*20,-230]);o.hb=p.handB||(front?[140,-240]:[-f*20,-232])}
  if(p.lean)o.sh=[o.sh[0]+f*p.lean,o.sh[1]+Math.abs(p.lean)*.25];return o}
// orang2(c,key,X,Z,p,t,bagian): key = nama GAYA. Untuk sepeda: 'belakang' dulu, sepeda, lalu 'depan'
function orang2(c,key,X,Z,p,t,bagian='semua',Y=0){const G=GAYA[key];const q=P3(X,Y,Z);if(q[3]<60)return;const k=q[2]*(p.s||1),o=sendi(Object.assign({t},p)),f=o.f,front=o.front;
  c.save();c.translate(q[0],q[1]);c.scale(k,k);
  const shw=front?102:30;// lebar bahu
  const SA=[o.sh[0]+(front?-shw:-f*10),o.sh[1]+(front?44:34)],SB=[o.sh[0]+(front?shw:f*12),o.sh[1]+(front?44:34)];// bahu dekat (A) dan jauh (B)
  const HA=[o.hip[0]+(front?-38:f*6),o.hip[1]+6],HB=[o.hip[0]+(front?40:-f*6),o.hip[1]+2];
  const limb=(sh,hand,bend,lp,seg)=>{const[e,h]=ik(sh,hand,104,98,bend);const sl=lp?e:[mix(sh[0],e[0],.5),mix(sh[1],e[1],.5)];
    // satu bentuk lengan: semua garis tinta dulu, lalu semua isi, jadi tidak ada garis di sambungan
    if(seg=='ink'){segInk(c,sh,e,24,21);segInk(c,e,h,lp?20:19,15);segInk(c,sh,sl,26,lp?22:25);return[e,h]}
    segFill(c,TEX[key+'_kulit'],sh,e,24,21);segFill(c,lp?TEX[key+'_baju']:TEX[key+'_kulit'],e,h,lp?20:19,15);segFill(c,TEX[key+'_baju'],sh,sl,26,lp?22:25);
    // keliman lengan: garis warna kain, bukan garis tinta
    {const an=Math.atan2(sl[1]-sh[1],sl[0]-sh[0]),r=lp?19:23;c.save();c.strokeStyle=G.baju[2];c.globalAlpha=.7;c.lineWidth=5;c.lineCap='round';c.beginPath();c.moveTo(sl[0]-Math.sin(an)*r,sl[1]+Math.cos(an)*r);c.lineTo(sl[0]+Math.sin(an)*r,sl[1]-Math.cos(an)*r);c.stroke();c.restore()}
    return[e,h]};
  const leg=(hp,foot,bend,seg)=>{let kn,an;if(front){an=foot;kn=[mix(hp[0],foot[0],.5)+(hp[0]<o.hip[0]?-5:5),mix(hp[1],foot[1],.5)]}else[kn,an]=ik(hp,foot,150,140,bend*.6);const panjang=G.celanaPanjang;
    if(seg=='ink'){segInk(c,hp,kn,36,27);segInk(c,kn,an,27,19);return}
    segFill(c,TEX[key+(panjang?'_celana':'_kulit')],kn,an,27,19);segFill(c,TEX[key+'_celana'],hp,kn,40,panjang?27:33);
    if(!panjang){c.save();c.strokeStyle=INK;c.lineWidth=4;const a2=Math.atan2(kn[1]-hp[1],kn[0]-hp[0]);c.beginPath();c.moveTo(kn[0]-Math.sin(a2)*30,kn[1]+Math.cos(a2)*30);c.lineTo(kn[0]+Math.sin(a2)*30,kn[1]-Math.cos(a2)*30);c.stroke();c.restore()}
    // kaki: sandal atau sepatu
    const fx=front?0:f;const toe=[an[0]+fx*44,an[1]+4];c.save();
    if(G.sepatu){if(front){el(c,an[0]+(hp[0]<o.hip[0]?-8:8),an[1]+6,30,17,G.sepatu,INK,4)}else{capsule(c,[an[0]-fx*12,an[1]+2],toe,18);P(c,G.sepatu,INK,4)}}
    else{const sd=hp[0]<o.hip[0]?-1:1;if(front){el(c,an[0]+sd*8,an[1]+14,32,11,G.sandal,INK,3);el(c,an[0]+sd*6,an[1]+2,24,15,G.kulit[1],INK,4);for(let k=0;k<4;k++)el(c,an[0]+sd*6-12+k*8,an[1]+12,3.4,3,G.kulit[0])}else{capsule(c,[an[0]-fx*12,an[1]],toe,15);P(c,G.kulit[1],INK,4);capsule(c,[an[0]-fx*20,an[1]+12],[toe[0]+fx*8,toe[1]+10],9);P(c,G.sandal,INK,3)}}
    c.restore()};
  const handPose=(h,e,pose,fl)=>tangan(c,G,h,Math.atan2(h[1]-e[1],h[0]-e[0]),pose,fl,1);
  if(bagian!='depan'){// bagian jauh: kaki dan lengan B
    leg(HB,o.fb,front?1:-f,'ink');leg(HB,o.fb,front?1:-f);
    if(!(front)){const[e,h]=limb(SB,o.hb,f,G.lenganPanjang,'ink');limb(SB,o.hb,f,G.lenganPanjang);handPose(h,e,p.poseB||'genggam',1)}}
  if(bagian!='belakang'){
    leg(HA,o.fa,front?-1:-f,'ink');leg(HA,o.fa,front?-1:-f);
    // depan: lengan atas digambar di belakang badan supaya bahu menyatu
    const armsF=front?[[SB,o.hb,1,p.poseB||'buka'],[SA,o.ha,-1,p.poseA||'buka']]:[];
    // tampak depan: lengan utuh di belakang badan (menyambung ke bahu baju); bagian yang menyilang di depan dada digambar lagi di atas badan
    for(const[sh,hn,bd]of armsF){limb(sh,hn,bd,G.lenganPanjang,'ink');limb(sh,hn,bd,G.lenganPanjang)}
    // leher dan badan
    const nk=[o.sh[0]+(front?0:f*8),o.sh[1]+4];segInk(c,[nk[0],nk[1]+20],[nk[0],nk[1]-24],21,21);segFill(c,TEX[key+'_kulit'],[nk[0],nk[1]+20],[nk[0],nk[1]-24],21,21);
    const tor=TEX[key+(front?'_t':'_ts')],an=Math.atan2(o.sh[0]-o.hip[0],-(o.sh[1]-o.hip[1]));c.save();c.translate(o.hip[0],o.hip[1]+40);c.rotate(an);if(!front&&f<0)c.scale(-1,1);
    const Ht=Math.hypot(o.sh[0]-o.hip[0],o.sh[1]-o.hip[1])+54,sc=Ht/210;c.drawImage(tor,-120,-Ht-12*sc,240,230*sc);c.restore();
    // handuk kecil di leher penjual
    if(G.handuk){c.save();c.translate(nk[0],nk[1]+16);const hf=front?1:f,sw=Math.sin(t*4)*4,wd=front?1:.45;c.lineCap='round';c.lineJoin='round';
      const kal=()=>{c.beginPath();c.moveTo(-36*wd,-2);c.quadraticCurveTo(0,26,36*wd,-2)};kal();c.strokeStyle=INK;c.lineWidth=30;c.stroke();kal();c.strokeStyle=G.handuk[0];c.lineWidth=22;c.stroke();
      const uj=()=>{c.beginPath();c.moveTo(hf*30*wd,6);c.quadraticCurveTo(hf*(44*wd+6)+sw*.5,44,hf*(34*wd+4)+sw,84)};uj();c.strokeStyle=INK;c.lineWidth=28;c.stroke();uj();c.strokeStyle=G.handuk[1];c.lineWidth=20;c.stroke();
      c.strokeStyle=G.handuk[2];c.lineWidth=5;c.beginPath();c.moveTo(hf*(34*wd+4)+sw-9,72);c.lineTo(hf*(34*wd+4)+sw+9,74);c.stroke();c.restore()}
    if(G.tali&&front){poly(c,[[o.sh[0]-30,o.sh[1]-4],[o.sh[0],o.sh[1]+120],[o.sh[0]+30,o.sh[1]-4]],null,G.tali,6,0);rr(c,o.sh[0]-18,o.sh[1]+116,36,46,5,'#f4f6f8',INK,3)}
    // kepala
    const HS=1.22,hd=TEX[key+(front?'_h':'_hs')],hx=nk[0]+(front?0:f*10),hy=nk[1]-96+(p.nod||0)*5;c.save();c.translate(hx,hy);c.rotate((p.tilt||0));c.scale(HS,HS);if(!front&&f<0)c.scale(-1,1);c.drawImage(hd,-100,-120,200,220);c.restore();
    c.save();c.translate(hx,hy);c.rotate(p.tilt||0);c.scale(HS,HS);wajah(c,G,0,0,p,!front,f);c.restore();
    // lengan: depan (keduanya), samping (lengan dekat)
    if(front){for(const[sh,hn,bd,pose]of armsF){const[e,h]=ik(sh,hn,104,98,bd);const lp=G.lenganPanjang;
      if(Math.abs(h[0]-o.sh[0])<84&&h[1]>o.sh[1]+30&&h[1]<o.hip[1]+40){c.save();c.beginPath();c.rect(o.sh[0]-74,o.sh[1]+40,148,o.hip[1]-o.sh[1]+30);c.clip();
        segInk(c,e,h,lp?20:19,15);segFill(c,lp?TEX[key+'_baju']:TEX[key+'_kulit'],e,h,lp?20:19,15);c.restore()}
      handPose(h,e,pose,sh===SA?-1:1)}}
    else{const[e,h]=limb(SA,o.ha,f,G.lenganPanjang,'ink');limb(SA,o.ha,f,G.lenganPanjang);handPose(h,e,p.poseA||'genggam',1)}
    if(p.pegang)p.pegang(c,o)}
  c.restore()}
