// ===== Tokoh anime lukis: seluruh badan digambar dari titik dan sendi tiap frame =====
// Butuh lib.js. Satuan lokal: tinggi orang dewasa 640, asal di tanah di bawah pinggul, ke atas negatif.
// Isi rata + bayangan tegas satu nada (cel), garis tipis berwarna. Semua pose = angka, jadi bisa digerakkan mulus.
const TG={ // gaya tokoh
  bang:{kulit:'#c98a5c',kulitB:'#a3643f',garisK:'#5b2f20',rambut:'#2c2220',rambutT:'#4a3a35',baju:'#c8553d',bajuB:'#983a30',garisB:'#5a221c',
    celemek:'#33515c',celemekB:'#233a47',garisC:'#172832',motif:'#e2b45c',celana:'#8b7a5c',celanaB:'#675a45',garisL:'#40362a',handuk:'#f3ead2',handukB:'#cfbf9f',sandal:'#4b3a30',iris:'#4a2a1b'},
  mas:{kulit:'#c68a5e',kulitB:'#9a5f40',garisK:'#5b2f20',rambut:'#2b2322',rambutT:'#54443c',baju:'#c05a42',bajuB:'#8c3b34',garisB:'#5a221c',
    celemek:'#3d5f66',celemekB:'#28444f',garisC:'#1c323a',motif:'#e0b866',celana:'#8b7a5c',celanaB:'#675a45',garisL:'#40362a',handuk:'#f0e6cc',handukB:'#c6b698',sandal:'#4b3a30',iris:'#4a2c1c',dewasa:1,kepala:.94,lebar:1.12},
  anak:{kulit:'#cf9265',kulitB:'#a96b46',garisK:'#5b2f20',rambut:'#2a2122',rambutT:'#483a3d',baju:'#f7f2e6',bajuB:'#c3c3d0',garisB:'#6b6478',
    celana:'#b83a34',celanaB:'#862a2c',garisL:'#4e1a1c',tas:'#e0a63a',tasB:'#b57a2a',iris:'#4a2a1b',badan:.84,pendek:1,sepatu:'#3a3438',kaus:'#f4f0e6',kepala:1.12}};
// kurva halus lewat titik (Catmull-Rom)
function halus(p,tutup=1,k=.5){const q=new Path2D(),n=p.length,g=i=>tutup?p[(i+n)%n]:p[cl(i,0,n-1)];q.moveTo(...p[0]);
  for(let i=0;i<(tutup?n:n-1);i++){const a=g(i-1),b=g(i),d=g(i+1),e=g(i+2);q.bezierCurveTo(b[0]+(d[0]-a[0])*k/3,b[1]+(d[1]-a[1])*k/3,d[0]-(e[0]-b[0])*k/3,d[1]-(e[1]-b[1])*k/3,d[0],d[1])}if(tutup)q.closePath();return q}
// titik tajam dengan sisi melengkung: [x,y,lengkung]
function runcing(p){const q=new Path2D(),n=p.length;q.moveTo(p[0][0],p[0][1]);for(let i=0;i<n;i++){const a=p[i],b=p[(i+1)%n],m=a[2]||0,mx=(a[0]+b[0])/2,my=(a[1]+b[1])/2;q.quadraticCurveTo(mx+(b[1]-a[1])*m,my-(b[0]-a[0])*m,b[0],b[1])}q.closePath();return q}
// kepala dewasa: rahang lebih panjang, dahi terlihat, rambut pendek disisir
const D0=[[-31,-54],[0,-62],[31,-54],[46,-20],[45,10],[42,36],[27,58],[0,67],[-27,58],[-42,36],[-45,10],[-46,-20]];
const D1=[[-42,-50],[-8,-66],[28,-58],[43,-27],[38.5,2],[41,20],[36,50],[17,66],[-6,59],[-28,39],[-40,10],[-52,-16]];
const RD0=[[-46,16,.03],[-52,-10,.07],[-55,-40,.11],[-42,-68,.08],[-26,-84,-.05],[-16,-79,.09],[8,-91,-.05],[16,-82,.1],[42,-68,.1],[55,-40,.07],[52,-10,.03],[46,16,.02],[43,-8,.04],[40,-24,-.08],[27,-37,-.02],[22,-24,.1],[6,-41,-.05],[-6,-25,.1],[-20,-39,-.04],[-33,-24,.08],[-42,-10,.02]];
const RD1=[[-36,24,.04],[-51,14,.09],[-64,-16,.11],[-60,-50,.1],[-44,-74,-.05],[-34,-73,.09],[-12,-91,-.05],[-4,-83,.1],[30,-77,.11],[49,-52,.09],[47,-28,.03],[43,-16,.02],[38,-29,-.05],[30,-40,-.02],[25,-24,.1],[8,-43,-.05],[-6,-24,.1],[-15,-38,-.03],[-24,-20,.06],[-28,-4,.03],[-31,10,.02]];
const campur=(A,B,k)=>A.map((a,i)=>[mix(a[0],B[i][0],k),mix(a[1],B[i][1],k),a[2]===undefined?0:mix(a[2],B[i][2],k)]);
// isi cel: warna dasar, bayangan di sisi jauh cahaya, garis
const CAHAYA={x:-.8,y:-.6,rim:null};
const cw=(a,b,k)=>{const A=rgb(a),B=rgb(b);return`rgb(${A.map((v,i)=>mix(v,B[i],k)|0).join()})`};
let GARIS=0; // saat LUKIS: angka = garis tepi tokoh terlihat jelas, 1 normal, .8 untuk jarak dekat (pilihan Raihan), 0 = garis sangat tipis
let LUKIS=0; // 1 = arsiran lembut seperti guas dan garis sangat tipis; 0 = cel tegas
const mundur=(c,p,f,dx,dy,r)=>{c.save();c.translate(dx,dy);c.filter=`blur(${r}px)`;c.fillStyle=f;c.fill(p);c.restore()};
function celLukis(c,p,f,b,g,lw,ge,luar){const L=CAHAYA,B=b||cw(f,'#2a1838',.28),k=Math.hypot(c.getTransform().a,c.getTransform().b)||1;
  const tinta=w=>{c.strokeStyle=g;c.lineWidth=w;c.lineJoin=c.lineCap='round';c.stroke(p)};if(g&&GARIS&&luar)tinta(lw*3*GARIS);
  if(g&&!GARIS){c.save();c.globalAlpha*=.8;c.strokeStyle=cw(g.length==7?g:'#4a2f20',B,.3);c.lineWidth=lw*.62;c.lineJoin=c.lineCap='round';c.stroke(p);c.restore()}
  c.save();c.clip(p);c.fillStyle=B;c.fill(p);if(b){mundur(c,p,cw(f,B,.38),L.x*ge*.62,L.y*ge*.62,1.1*k);mundur(c,p,f,L.x*ge*1.12,L.y*ge*1.12,1.5*k);
    if(L.rim){c.save();c.globalAlpha*=.8;mundur(c,p,cw(f,L.rim,.2),L.x*ge*3.4,L.y*ge*3.4,3.4*k);c.restore()}}else{c.fillStyle=f;c.fill(p)}c.restore();if(g&&GARIS&&!luar)tinta(lw*1.5*GARIS)}
function cel(c,p,f,b,g,lw,geser=12){if(LUKIS)return celLukis(c,p,f,b,g,lw,geser);const L=CAHAYA;c.fillStyle=b||f;c.fill(p);
  if(b){c.save();c.clip(p);c.translate(L.x*geser,L.y*geser);if(L.rim){c.fillStyle=cw(f,L.rim,.5);c.fill(p);c.clip(p);c.translate(-L.x*(geser+3.2),-L.y*(geser+3.2))}c.fillStyle=f;c.fill(p);c.restore()}
  if(g){c.strokeStyle=g;c.lineWidth=lw;c.lineJoin=c.lineCap='round';c.stroke(p)}}
// garis meruncing
function goresan(c,p,w,f,kuat){if(LUKIS&&!GARIS&&!kuat&&w<3.2){c.save();c.globalAlpha*=.62;goresan(c,p,w*.9,f,1);c.restore();return}const n=p.length-1,m=14,a=[],b=[],s=[];for(let i=0;i<=m;i++){const u=i/m*n,j=Math.min(n-1,u|0),v=u-j,P0=p[Math.max(0,j-1)],A=p[j],B=p[j+1],Q=p[Math.min(n,j+2)];
    const h=k=>.5*(2*A[k]+(B[k]-P0[k])*v+(2*P0[k]-5*A[k]+4*B[k]-Q[k])*v*v+(3*A[k]-P0[k]-3*B[k]+Q[k])*v*v*v);s.push([h(0),h(1)])}
  s.forEach((q,i)=>{const e=s[Math.min(m,i+1)],d=s[Math.max(0,i-1)],L=Math.hypot(e[0]-d[0],e[1]-d[1])||1,r=w/2*Math.pow(Math.sin(Math.PI*(.06+.88*i/m)),.7);a.push([q[0]-(e[1]-d[1])/L*r,q[1]+(e[0]-d[0])/L*r]);b.unshift([q[0]+(e[1]-d[1])/L*r,q[1]-(e[0]-d[0])/L*r])});poly(c,a.concat(b),f)}
// tabung lentur: anggota badan dengan siku membulat. r = jari-jari per titik
const celT=(c,p,f,b,g,lw,ge)=>{if(LUKIS)return celLukis(c,p,f,b,g,lw,ge,1);c.strokeStyle=g;c.lineWidth=lw*2;c.lineJoin='round';c.stroke(p);cel(c,p,f,b,null,0,ge)};
function tabung(P,r,bulat=1){const s=[],n=P.length-1;for(let i=0;i<n;i++)for(let j=0;j<8;j++){const v=j/8,A=P[i],B=P[i+1],a=P[Math.max(0,i-1)],b=P[Math.min(n,i+2)],T=.55,h=k=>{const m0=(B[k]-a[k])*T/ (i?1:1.0),m1=(b[k]-A[k])*T,v2=v*v,v3=v2*v;return(2*v3-3*v2+1)*A[k]+(v3-2*v2+v)*m0+(-2*v3+3*v2)*B[k]+(v3-v2)*m1};s.push([h(0),h(1),mix(r[i],r[i+1],v*v*(3-2*v))])}
  s.push([...P[n],r[n]]);const a=[],b=[];s.forEach((q,i)=>{const e=s[Math.min(s.length-1,i+1)],d=s[Math.max(0,i-1)],L=Math.hypot(e[0]-d[0],e[1]-d[1])||1,nx=-(e[1]-d[1])/L,ny=(e[0]-d[0])/L;a.push([q[0]+nx*q[2],q[1]+ny*q[2]]);b.unshift([q[0]-nx*q[2],q[1]-ny*q[2]])});
  const p=new Path2D(),an=(u,v)=>Math.atan2(v[1]-u[1],v[0]-u[0]);p.moveTo(...a[0]);a.slice(1).forEach(q=>p.lineTo(...q));const m=s.length-1;
  if(bulat){const g=an(s[m-1],s[m]);p.arc(s[m][0],s[m][1],s[m][2],g+Math.PI/2,g-Math.PI/2,true)}b.forEach(q=>p.lineTo(...q));if(bulat){const g=an(s[0],s[1]);p.arc(s[0][0],s[0][1],s[0][2],g-Math.PI/2,g+Math.PI/2,true)}p.closePath();return p}
function sendi2(a,b,l1,l2,arah){let dx=b[0]-a[0],dy=b[1]-a[1],d=Math.hypot(dx,dy);const m=(l1+l2)*.995;if(d>m){dx*=m/d;dy*=m/d;d=m}
  const k=Math.acos(cl((l1*l1+d*d-l2*l2)/(2*l1*Math.max(d,1)),-1,1)),an=Math.atan2(dy,dx)+arah*k;return[[a[0]+Math.cos(an)*l1,a[1]+Math.sin(an)*l1],[a[0]+dx,a[1]+dy]]}
// ---- tangan: telapak + lima jari dari titik; +x searah lengan bawah. Garis luar menyatu.
const JARI={
  buka:{t:[[2,-10],[22,-13],[27,0],[22,12],[2,10]],j:[[[18,-9],[31,-12],[42,-13]],[[22,-3],[36,-4],[47,-4]],[[21,4],[35,5],[45,6]],[[17,9],[28,13],[36,16]]],i:[[8,-9],[15,-20],[24,-26]]},
  santai:{t:[[2,-10],[20,-12],[25,0],[21,11],[2,10]],j:[[[18,-8],[30,-8],[38,-2]],[[21,-2],[34,0],[41,7]],[[20,4],[31,8],[36,15]],[[16,8],[25,14],[29,20]]],i:[[8,-8],[18,-15],[27,-14]]},
  genggam:{t:[[2,-10],[16,-14],[22,-6],[20,10],[2,11]],j:[[[15,-12],[25,-17],[31,-12]],[[18,-5],[29,-8],[34,-3]],[[18,2],[29,1],[33,6]],[[15,9],[25,9],[28,13]]],i:[[7,-9],[14,-21],[24,-24]]},
  jepit:{t:[[2,-10],[19,-13],[24,-2],[19,11],[2,10]],j:[[[17,-9],[31,-13],[38,-6]],[[21,-2],[31,1],[30,9]],[[19,4],[27,8],[25,14]],[[15,9],[22,14],[19,18]]],i:[[8,-9],[20,-19],[35,-14]]},
  tunjuk:{t:[[2,-10],[18,-13],[23,-3],[19,11],[2,10]],j:[[[17,-9],[33,-11],[48,-12]],[[20,-2],[29,0],[26,8]],[[19,4],[27,7],[23,13]],[[15,9],[22,13],[17,17]]],i:[[8,-8],[17,-3],[26,2]]},
  dagu:{t:[[2,-11],[20,-13],[25,0],[20,12],[2,11]],j:[[[17,-9],[27,-15],[30,-25]],[[20,-3],[30,-9],[33,-19]],[[20,3],[30,-2],[32,-11]],[[16,9],[25,6],[27,-1]]],i:[[6,-9],[8,-22],[14,-33]]}};
function tangan2(c,G,p,an,pose,cermin,s=1){const J=JARI[pose];c.save();c.translate(...p);c.rotate(an);c.scale(s,s*cermin);const jr=[...J.j.map((q,i)=>tabung(q,[5.6,5.2,4.4-(i==3?.5:0)])),tabung(J.i,[6.2,5.6,4.6])],t=halus(J.t);
  const gK=LUKIS&&!GARIS?cw(G.garisK,G.kulitB,.45):G.garisK;c.strokeStyle=gK;c.lineWidth=LUKIS&&!GARIS?2.6:4.6;c.lineJoin='round';for(const q of[t,...jr])c.stroke(q);c.fillStyle=G.kulit;c.fill(t);
  for(let i=3;i>=0;i--){c.strokeStyle=gK;c.lineWidth=LUKIS&&!GARIS?1.5:2.1;c.stroke(jr[i]);c.fillStyle=G.kulit;c.fill(jr[i])}c.fillStyle=G.kulit;c.fill(halus(J.t.map(q=>[q[0]*.93,q[1]*.9])));
  c.save();c.clip(t);c.fillStyle=G.kulitB;c.globalAlpha=.55;c.fill(halus([[0,4],[14,6],[22,7],[20,16],[0,16]]));c.restore();
  c.fillStyle=G.kulit;c.fill(jr[4]);goresan(c,[J.i[0],[mix(J.i[0][0],J.i[1][0],.5)+3,mix(J.i[0][1],J.i[1][1],.5)+4],[J.i[1][0]+5,J.i[1][1]+5],[J.i[2][0]+2,J.i[2][1]+5]],2.2,G.garisK);c.restore()}
// ---- kepala: yaw -1..1 (0 = depan, 1 = tiga perempat ke kanan)
const K0=[[-31,-54],[0,-62],[31,-54],[47,-20],[45,8],[39,31],[21,50],[0,58],[-21,50],[-39,31],[-45,8],[-47,-20]];
const K1=[[-42,-50],[-8,-66],[28,-58],[43,-26],[38,2],[41,21],[31,44],[13,57],[-8,50],[-28,34],[-40,10],[-52,-16]];
const RL0=[[-50,16,.02],[-55,-8,.08],[-57,-40,.12],[-40,-68,.1],[-22,-86,-.05],[-14,-78,.1],[6,-90,-.05],[12,-80,.12],[40,-68,.12],[57,-38,.1],[55,-6,.02],[49,16,.05],[45,-4,-.1],[41,-20,.05],[34,-34,.08],[27,-14,-.12],[15,-37,.1],[3,-15,-.12],[-9,-38,.1],[-24,-13,-.12],[-31,-34,.08],[-42,-14,-.05]];
const RL1=[[-36,24,.04],[-52,18,.1],[-64,-14,.12],[-60,-50,.12],[-40,-78,-.05],[-30,-74,.1],[-8,-93,-.05],[-2,-82,.12],[30,-74,.12],[50,-48,.1],[49,-22,.02],[44,-10,.05],[41,-22,-.1],[36,-32,.05],[33,-36,.08],[27,-14,-.12],[17,-37,.1],[4,-13,-.12],[-7,-37,.1],[-19,-8,-.12],[-24,-24,.08],[-30,-2,-.05]];
function kepala(c,G,p){const y=p.yaw||0,f=y<0?-1:1,k=cl(Math.abs(y)),t=p.t||0;c.save();c.scale(f,1);const lx=CAHAYA.x;CAHAYA.x*=f;const lk=[(p.look?p.look[0]:0)*f,p.look?p.look[1]:0];
  const dw=G.dewasa,rambut=runcing(dw?campur(RD0,RD1,k):campur(...(G.rl||[RL0,RL1]),k)),muka=halus((dw?campur(D0,D1,k):campur(K0,K1,k)).map(q=>[q[0]*(G.mx||1),q[1]*(q[1]>0?G.my||1:1)]),1,.6);
  if(G.belakang)G.belakang(c,k,t);
  // rambut belakang dan telinga
  if(G.kuncir)for(const s of k>.6?[-1]:[-1,1]){const sw=Math.sin(t*2.2+s)*4;cel(c,runcing([[s*mix(44,54,k),-20,.1*s],[s*78,-26,.2*s],[s*92+sw,20,.25*s],[s*80+sw,52,.1*s],[s*66+sw,24,.1*s]]),G.rambut,null,G.garisK,1.87);el(c,s*mix(50,58,k),-20,8,9,'#c8453c',G.garisK,2)}
  const tel=(x,s)=>{cel(c,halus([[x-7*s,-6],[x+7*s,-5],[x+9*s,8],[x+3*s,23],[x-6*s,22]]),G.kulit,G.kulitB,G.garisK,1.87,4);goresan(c,[[x+4*s,0],[x+1*s,7],[x+3*s,14]],2,G.kulitB)};
  if(k<.55)tel(mix(46,40,k),1);if(k<.55)tel(-46,-1);
  cel(c,muka,G.kulit,G.kulitB,G.garisK,2.18,k>.3?9:7);
  c.save();c.clip(muka);c.fillStyle=G.kulitB;c.globalAlpha=LUKIS?.5:.62;c.translate(0,7);if(LUKIS)c.filter='blur(5px)';c.fill(rambut);c.restore();
  if(k>=.55)tel(mix(-46,-34,k),-1);
  // pipi hangat
  c.save();c.clip(muka);for(const s of[-1,1]){const x=mix(s*27,s<0?-6:35,k);c.fillStyle=rg(c,x,27,1,15,[[0,'rgba(214,84,62,.3)'],[1,'rgba(214,84,62,0)']]);c.fillRect(x-20,8,40,40)}c.restore();
  const bl=cl(p.blink||0),br=p.brow||0,sd=p.sedih||0;
  for(const s of[-1,1]){const x=mix(s*21,s<0?-2.5:29.5,k),ek=(dw?.93:1)*(G.mt||1),w=mix(11.6,s<0?11.6:8.3,k)*ek,h=12.6*(G.mt||1)*(dw?.8:1)*(1-.92*bl)*(1-.22*sd),e=dw?8:7;
    const m=new Path2D();m.moveTo(x-w,e+1);m.quadraticCurveTo(x-w*.75,e-h,x,e-h);m.quadraticCurveTo(x+w*.85,e-h,x+w,e+1);m.quadraticCurveTo(x+w*.6,e+h*.62,x,e+h*.64);m.quadraticCurveTo(x-w*.6,e+h*.62,x-w,e+1);
    if(bl<.8){c.fillStyle='#fdf8ee';c.fill(m);c.save();c.clip(m);c.fillStyle='rgba(120,90,110,.28)';c.fillRect(x-w,e-h,2*w,h*.42);
      const ix=x+lk[0]*w*.3+mix(0,1.5,k),iy=e-1+lk[1]*4,rx=w*.68,ry=dw?8.4:9.4;el(c,ix,iy,rx,ry,lg(c,0,iy-ry,0,iy+ry,[[0,'#22120e'],[.45,G.iris],[1,'#a86a3c']]),'#24130e',1.6);el(c,ix,iy-.5,rx*.45,ry*.48,'#170b09');el(c,ix-rx*.38,iy-ry*.42,rx*.36,ry*.27,'#fffdf6');el(c,ix+rx*.35,iy+ry*.45,rx*.18,ry*.13,'rgba(255,240,210,.85)');c.restore()}
    const lash=bl<.8?[[x-w-1.5,e+1],[x-w*.7,e-h*.78],[x,e-h-.6],[x+w*.75,e-h*.74],[x+w+1.5,e]]:[[x-w,e+1],[x,e+5],[x+w,e+1]];goresan(c,lash,4,'#2a1714');
    if(bl<.8){goresan(c,[[x-w*.5,e+h*.62],[x,e+h*.68],[x+w*.5,e+h*.6]],1.7,G.garisK);goresan(c,[[x-w*.7,e-h-4],[x,e-h-6],[x+w*.7,e-h-4.4]],1.5,G.garisK)}
    const by=e-h-(dw?11:13)-br*4;goresan(c,[[x-w-1,by+3+(s<0?1:-1)*sd*4.5+ (s>0?-1:1)*0],[x,by-2.5-br],[x+w+1,by+2.5+(s<0?-1:1)*sd*4.5]],(dw?6.4:5.2)*(G.al||1),G.alisF||G.rambut);}
  // hidung kecil
  const nx=mix(0,24,k);if(dw){goresan(c,[[nx-mix(1,2,k),13],[nx+mix(1.5,5.5,k),22],[nx+mix(.5,3,k),26.5],[nx-mix(5,4,k),27]],2.6,G.garisK,1);
    c.save();c.clip(muka);c.fillStyle='rgba(60,40,44,.10)';c.filter='blur(5px)';c.fill(halus([[-40,36],[-20,38],[mix(0,17,k),35],[34,36],[46,34],[36,66],[0,74],[-34,62]]));c.restore();
    goresan(c,[[mix(-17,-1,k),33],[mix(-20.5,-4,k),40],[mix(-19.5,-3,k),45]],1.7,G.kulitB)}
  else goresan(c,[[nx-1,18],[nx+mix(1.5,5,k),23],[nx-mix(2,1,k),25.5]],2.3,G.garisK);
  // mulut
  const mx=mix(0,17,k),my=dw?46:38,mw=mix(12,9.5,k)*(dw?1.15:1),ta=cl(p.talk||0),sm=p.smile===undefined?.6:p.smile;
  if(ta>.08){const h=(dw?6:4)+ta*11,q=new Path2D();q.moveTo(mx-mw,my-2);q.quadraticCurveTo(mx,my-1+sm,mx+mw,my-2.5);q.quadraticCurveTo(mx+mw*.7,my+h,mx,my+h);q.quadraticCurveTo(mx-mw*.7,my+h,mx-mw,my-2);c.fillStyle='#7a2a26';c.fill(q);c.save();c.clip(q);el(c,mx,my+h+1,mw*.7,h*.42,'#dd7a6a');c.fillStyle='#fffaf0';c.fillRect(mx-mw,my-4,2*mw,4.6);c.restore();c.strokeStyle=G.garisK;c.lineWidth=2.3;c.stroke(q)}
  else if(dw)goresan(c,[[mx-mw*1.2,my-sm*2],[mx-mw*.45,my+3.5+sm],[mx+mw*.45,my+3.5+sm],[mx+mw*1.15,my-sm*2.4]],3,G.garisK,1);else goresan(c,[[mx-mw,my-sm*3.4],[mx-mw*.3,my+sm*2.6],[mx+mw*.4,my+sm*2.4],[mx+mw,my-sm*3.8]],3,G.garisK)
  if(dw){const q=halus([[mx-mw*1.2,my-5],[mx-mw*.7,my-9],[mx-1.5,my-9.6],[mx+1.5,my-9.6],[mx+mw*.7,my-9.2],[mx+mw*1.15,my-5.6],[mx+mw*.55,my-4.4],[mx,my-5],[mx-mw*.6,my-4.2]],1,.5);c.fillStyle=G.rambut;c.globalAlpha=.9;c.fill(q);c.globalAlpha=1}
  if(p.keringat){const u=(t*.6)%1;c.fillStyle='rgba(200,235,250,.95)';const q=runcing([[mix(-36,-22,k),-18+u*16,.0],[mix(-31,-17,k),-6+u*16,.5],[mix(-41,-27,k),-6+u*16,.5]]);c.fill(q);c.strokeStyle='#5d8ba6';c.lineWidth=1.6;c.stroke(q)}
  // rambut depan
  cel(c,rambut,G.rambut,null,'#1a1211',2);c.save();c.clip(rambut);c.fillStyle=G.rambutT;
  if(LUKIS){c.save();c.filter='blur(5px)';c.globalAlpha=.85;c.beginPath();c.ellipse(-12,-60,32,8,-.15,0,TAU);c.fill();c.restore()}else for(const[a,b,w]of[[-40,-14,8],[-8,14,10],[20,40,7]]){const o=mix(0,-6,k),y=x=>-46-17*Math.cos(x/46*1.25);c.fill(runcing([[a+o,y(a)+2,.06],[(a+b)/2+o,y((a+b)/2)-w*.5,.06],[b+o,y(b)+2,.05],[b-4+o,y(b)+w*.9,-.06],[(a+b)/2+2+o,y((a+b)/2)+w*.35,-.06],[a+5+o,y(a)+w,.05]]))}
  c.strokeStyle='rgba(20,12,12,.8)';for(const q of[[[-20,-78],[-34,-56],[-34,-34]],[[4,-84],[-4,-60],[-9,-40]],[[16,-80],[20,-60],[15,-39]],[[34,-68],[38,-52],[35,-35]]].map((q,i)=>dw?[[[-30,-74],[-44,-48],[-46,-22]],[[-14,-80],[-28,-58],[-30,-42]],[[6,-82],[4,-62],[-8,-44]],[[22,-80],[26,-62],[20,-46]]][i]:q))goresan(c,q.map(v=>[v[0]+mix(0,-6,k),v[1]]),2.2,'#171010');c.restore();
  CAHAYA.x=lx;c.restore()}
// ---- badan lengkap
function rangka(p,sk=1){const H=p.hip||[0,-310*sk],ln=p.lean||0,by=p.by===undefined?(p.yaw||0)*.6:p.by,r=ln*.004+(p.miring||0);
  const T=(x,y)=>{y*=sk;const X=x*sk*(p.lebar||1)*1.04*(1-.2*Math.abs(by)),c=Math.cos(r),s=Math.sin(r);return[H[0]+X*c-y*s,H[1]+X*s+y*c]};
  return{H,T,by,r,bL:T(-45+by*8,-157),bR:T(45+by*8,-157),leher:T(by*7,-176)}}
function lengan(c,G,b,h,arah,pose,cermin,o){const lb=G.lebar||1;const[e,w]=o.sendi||sendi2(b,h,98*(o.sk||1),90*(o.sk||1),arah),an=(o.putar||0)+Math.atan2(w[1]-e[1],w[0]-e[0]);
  celT(c,tabung([[mix(b[0],e[0],.3),mix(b[1],e[1],.3)],e,w],G.panjang?[18*lb,17*lb,14.5*lb]:[15.5*lb,14*lb,10.3*lb]),G.panjang?G.baju:G.kulit,G.panjang?G.bajuB:G.kulitB,G.panjang?G.garisB:G.garisK,2.1,8);
  if(o.pegangBawah)o.pegangBawah(c,w,an);
  tangan2(c,G,[w[0]+Math.cos(an)*3,w[1]+Math.sin(an)*3],an,pose,cermin,(o.st||1)*(G.lebar?1.08:1));
  if(o.pegangAtas)o.pegangAtas(c,w,an);
  // lengan baju pendek
  const u=.62,m=[mix(b[0],e[0],u),mix(b[1],e[1],u)],Lu=Math.hypot(e[0]-b[0],e[1]-b[1])||1,ax=(e[0]-b[0])/Lu,ay=(e[1]-b[1])/Lu,nx=-ay,ny=ax,gy=Math.sin((o.t||0)*1.7+b[0])*1.2;
  const q=halus([[b[0]-ax*13,b[1]-ay*13],[b[0]+nx*15-ax*4,b[1]+ny*15-ay*4],[b[0]+nx*20+ax*16,b[1]+ny*20+ay*16],[m[0]+nx*22+gy,m[1]+ny*22],[m[0]+ax*4,m[1]+ay*4],[m[0]-nx*22+gy,m[1]-ny*22],[b[0]-nx*20+ax*16,b[1]-ny*20+ay*16],[b[0]-nx*15-ax*4,b[1]-ny*15-ay*4]],1,.8);
  cel(c,q,G.baju,G.bajuB,G.garisB,2.18,10);goresan(c,[[m[0]+nx*19-ax*7,m[1]+ny*19-ay*7],[m[0]-ax*3,m[1]-ay*3],[m[0]-nx*19-ax*7,m[1]-ny*19-ay*7]],1.8,G.garisB)}
function kaki(c,G,h,f,arah,o){const L=(o.duduk?[128,150]:[152,146]).map(v=>v*(o.sk||1)),[k,a]=sendi2(h,f,L[0],L[1],arah),d=o.hadap||0;
  const z=d<0?-1:1,D=Math.abs(d)*30,tel=[[-13,-4],[-15,10],[D*.5,14],[D+12,13],[D+12,6],[12,-8]].map(q=>[a[0]+z*q[0],a[1]+q[1]]);
  if(G.pendek){celT(c,tabung([h,k,a],[24,17,11]),G.kulit,G.kulitB,G.garisK,2.11,8);cel(c,tabung([[mix(k[0],a[0],.62),mix(k[1],a[1],.62)],a],[13,12]),G.kaus,'#c9c6cc',G.garisB,1.87,6);
    cel(c,halus(tel.map(q=>[q[0]*1,q[1]+1]),1,.9),G.sepatu,'#211c22','#171216',2.6,5);const m=[mix(h[0],k[0],.82),mix(h[1],k[1],.82)];cel(c,tabung([h,m],[29,30],0),G.celana,G.celanaB,G.garisL,2.18,11);return}
  cel(c,halus(tel,1,.9),G.kulit,G.kulitB,G.garisK,2.03,5);cel(c,tabung([[mix(k[0],a[0],.6),mix(k[1],a[1],.6)],a],[12,10]),G.kulit,G.kulitB,G.garisK,2.03,6);c.fillStyle=G.kulit;c.fill(halus(tel.map(q=>[mix(a[0]+d*8,q[0],.84),mix(a[1]+4,q[1],.76)]),1,.9));
  cel(c,halus([[-19,12],[D+16,12],[D+16,19],[-19,19]].map(q=>[a[0]+z*q[0],a[1]+q[1]]),1,.6),G.sandal,null,'#231912',2.2);
  goresan(c,[[a[0]-10+d*10,a[1]+11],[a[0]+d*15+z*2,a[1]+2],[a[0]+11+d*16,a[1]+11]],5.5,G.sandal);
  const m=[mix(k[0],a[0],.7),mix(k[1],a[1],.7)],dx=(a[0]-k[0])/L[1],dy=(a[1]-k[1])/L[1];celT(c,tabung([h,k,m],[31,25,22],0),G.celana,G.celanaB,G.garisL,2.26,12);
  cel(c,tabung([[m[0]-dx*13,m[1]-dy*13],m],[23.5,23.5],0),G.celana,G.celanaB,G.garisL,2.03,9);
  goresan(c,[[k[0]-20,k[1]-8],[k[0]-4,k[1]-1],[k[0]+10,k[1]-6]],2,G.garisL);goresan(c,[[k[0]+19,k[1]+8],[k[0]+4,k[1]+12],[k[0]-8,k[1]+7]],1.8,G.garisL)}
// p: yaw, tilt, nod, lean, hip, kakiL/R, tanganL/R [x,y], sikuL/R (+-1), poseL/R, depanL/R (lengan di depan badan)
function orang(c,gaya,p){const G=TG[gaya],SK=G.badan||1,S=rangka({...p,lebar:G.lebar},SK),T=S.T,t=p.t||0,n=Math.sin(t*1.9)*1.6;
  const lg_=s=>{const h=T(s*21,2),f=(s<0?p.kakiL:p.kakiR)||[s*26,-20];kaki(c,G,h,f,s<0?(p.lututL||.0001):(p.lututR||.0001),{hadap:p.hadapKaki===undefined?s*.25:p.hadapKaki,duduk:p.duduk,sk:SK})};
  const lr=s=>{const L=s<0;lengan(c,G,L?S.bL:S.bR,L?p.tanganL||T(-60,34):p.tanganR||T(60,34),L?(p.sikuL||1):(p.sikuR||-1),(L?p.poseL:p.poseR)||'santai',(L?p.cerminL:p.cerminR)||(L?-1:1),{t,sk:SK,sendi:L?p.sendiL:p.sendiR,putar:L?p.putarL:p.putarR,pegangBawah:L?p.bawahL:p.bawahR,pegangAtas:L?p.atasL:p.atasR})};
  if(G.tas&&p.tas!==0){const s=S.by<0?1:-1;const q=[[s*26,-160],[s*60,-158],[s*78,-120],[s*78,-50],[s*62,-30],[s*26,-34]].map(v=>T(...v));cel(c,halus(q,1,.8),G.tas,G.tasB,'#5e3a18',2.8,11);const r=[[s*52,-86],[s*78,-84],[s*77,-50],[s*54,-46]].map(v=>T(...v));cel(c,halus(r,1,.7),G.tas,G.tasB,'#5e3a18',2.2,6)}
  if(!p.depanL&&p.lenganBelakang!=='R')lr(-1);if(!p.depanR)lr(1);
  if(!p.kakiDepan){lg_(S.by>=0?1:-1);lg_(S.by>=0?-1:1)}
  // leher
  const le=S.leher;cel(c,tabung([[le[0],le[1]+22],[le[0]+(p.yaw||0)*3,le[1]-24]],[16.5,15]),G.kulit,G.kulitB,G.garisK,2.11,9);
  // baju
  const sg=.5+.5*S.by,B=[[-19,-181],[-38,-174+n*.4],[-55,-157+n*.4],[-52,-122],[-46,-62],[-50,8],[-24,15],[0,16],[24,15],[50,8],[46,-62],[52,-122],[55,-157+n*.4],[38,-174+n*.4],[19,-181],[S.by*7,-166]].map(v=>T(...v)),bj=halus(B,1,.92);cel(c,bj,G.baju,G.bajuB,G.garisB,2.26,17);
  goresan(c,[T(-52,-118),T(-34,-104),T(-22,-86)],2.2,G.garisB);goresan(c,[T(52,-118),T(36,-100),T(26,-80)],2.2,G.garisB);
  goresan(c,[T(-19,-180),T(S.by*7-6,-164),T(S.by*7+6,-164),T(19,-180)],6.5,G.bajuB);goresan(c,[T(-19,-181),T(S.by*7-6,-166),T(S.by*7+6,-166),T(19,-181)],2.4,G.garisB);
  if(gaya=='anak'){goresan(c,[T(S.by*9,-164),T(S.by*10,-90),T(S.by*8,8)],2,G.garisB);for(let i=0;i<4;i++)el(c,...T(S.by*10+5,-140+i*36),2.4,2.4,G.garisB);cel(c,runcing([[...T(S.by*9-6,-166),0],[...T(S.by*9+6,-166),0],[...T(S.by*9+9,-108),0],[...T(S.by*9,-92),0],[...T(S.by*9-9,-108),0]]),G.celana,G.celanaB,G.garisL,2.2,5);
    for(const s of[-1,1])goresan(c,[T(s*34,-176),T(s*36,-120),T(s*46,-70)],9,G.tasB)}
  if(p.kakiDepan){lg_(-1);lg_(1)}
  if(G.celemek){const w=Math.sin(t*1.3)*2.5,dd=p.duduk?-96:0,C=[[-28+S.by*5,-134],[28+S.by*5,-134],[36,-92],[47,-60],[50,4],[52+w,104+dd],[26+w,112+dd],[-26+w,112+dd],[-52+w,104+dd],[-50,4],[-47,-60],[-36,-92]].map(v=>T(...v)),ce=halus(C,1,.55);
    if(!p.tanpaBawah||1){cel(c,ce,G.celemek,G.celemekB,G.garisC,2.26,14);c.save();c.clip(ce);
      if(!p.duduk){c.strokeStyle=G.motif;c.lineWidth=2.4;for(const yy of[78,102])goresan(c,[T(-54+w,yy),T(0+w,yy+6),T(54+w,yy)],3,G.motif);for(let i=-3;i<4;i++){const q=T(i*15+w,91+(3-Math.abs(i))*1.5);for(const a of[.785,2.356])el(c,q[0],q[1],6.2,2.6,G.motif,null,0,a)}}
      goresan(c,[T(-16,6),T(-20,40),T(-18+w,74)],2.2,G.garisC);goresan(c,[T(20,2),T(24,38),T(20+w,70)],2.2,G.garisC);c.restore();
      goresan(c,[T(-50,-54),T(0,-49),T(50,-54)],5,G.celemekB);goresan(c,[T(-50,-54),T(0,-49),T(50,-54)],2,G.garisC);
      const sk=halus([[-20,-36],[22,-36],[21,-4],[0,0],[-19,-4]].map(v=>T(v[0]+S.by*5,v[1])),1,.4);cel(c,sk,G.celemek,null,G.garisC,2.2);
      for(const s of[-1,1]){goresan(c,[T(s*26+S.by*5,-133),T(s*27+S.by*3,-158),T(s*23,-179)],9,G.garisC);goresan(c,[T(s*26+S.by*5,-133),T(s*27+S.by*3,-158),T(s*23,-179)],5.6,G.celemek)}}}
  if(G.handuk){const u=Math.sin(t*2.1)*2,s=S.by>=0?-1:1;
    cel(c,tabung([T(-27,-178),T(-14+S.by*6,-160),T(14+S.by*6,-160),T(27,-178)],[9,10,10,9]),G.handuk,G.handukB,'#6a5a44',2.4,6);
    const q=halus([[s*22,-176],[s*40,-168],[s*43+u*.5,-130],[s*42+u,-98],[s*20+u,-96],[s*19+u*.5,-130]].map(v=>T(...v)),1,.7);cel(c,q,G.handuk,G.handukB,'#6a5a44',2.4,7);for(const y of[-112,-105])goresan(c,[T(s*21+u,y),T(s*31+u,y+1),T(s*42+u,y)],3,'#c8553d')}
  // kepala
  const hs=G.kepala||1,hx=le[0]+(p.yaw||0)*6+(p.maju||0),hy=le[1]-70*hs+4+(p.nod||0)*7+n*.5;
  const kp=()=>{c.save();c.translate(hx,hy);c.rotate((p.tilt||0)+S.r*.5);c.scale(hs,hs);kepala(c,G,p);c.restore()};
  if(p.tanganDiMuka){kp()}else kp();
  if(p.depanL||p.lenganBelakang==='R')lr(-1);if(p.depanR)lr(1);return S}
