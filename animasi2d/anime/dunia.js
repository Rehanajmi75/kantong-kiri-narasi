// ===== Latar lukis (guas/cat air) dari kode, dipasang sebagai lapisan di ruang 2.5D =====
// Butuh lib.js, world25.js (P3, CAM, mips, spr), tokoh.js. Semua lapisan dilukis sekali saat mulai, lalu digerakkan kamera.
const LX={}; // lapisan jadi
const warna=(a,b,k)=>{const A=rgb(a),B=rgb(b);return`rgb(${A.map((v,i)=>mix(v,B[i],k)|0).join()})`};
const tangga=(P,k)=>{k=cl(k)*(P.length-1);const i=Math.min(P.length-2,k|0);return warna(P[i],P[i+1],k-i)};
// derau halus
const NG=(()=>{seed(91);const g=new Float32Array(65536);for(let i=0;i<65536;i++)g[i]=R();return g})();
function dr(x,y){const X=Math.floor(x),Y=Math.floor(y),u=x-X,v=y-Y,s=u*u*(3-2*u),q=v*v*(3-2*v),G=(a,b)=>NG[((b&255)<<8)|(a&255)];return mix(mix(G(X,Y),G(X+1,Y),s),mix(G(X,Y+1),G(X+1,Y+1),s),q)}
const dr3=(x,y)=>dr(x,y)*.55+dr(x*2.1+7,y*2.1)*.29+dr(x*4.3,y*4.3+9)*.16;
// awan kumulus: gumpalan bola, terang per piksel, dibagi jadi nada guas
function awan(w,h,bola,N,L=[-.55,-.72,.42]){const g=cv(w,h),c=g.getContext('2d'),d=c.createImageData(w,h),D=d.data,C=N.map(rgb);
  for(let y=0;y<h;y++)for(let x=0;x<w;x++){const wx=x+(dr3(x*.022,y*.022)-.5)*40+(dr3(x*.07,y*.07+40)-.5)*10,wy=y+(dr3(x*.022+50,y*.022)-.5)*36+(dr3(x*.07+20,y*.07)-.5)*10;let z=-1,n=null;
    for(const b of bola){const a=(wx-b[0])/b[2],e=(wy-b[1])/b[2],q=a*a+e*e;if(q<1){const s=Math.sqrt(1-q)*b[2]+(b[3]||0);if(s>z){z=s;n=[a,e,Math.sqrt(1-q)]}}}
    if(!n)continue;let k=(n[0]*L[0]+n[1]*L[1]+n[2]*L[2])*.5+.5;k+=(dr3(x*.02+9,y*.02)-.5)*.22;k-=ss(y,h*.45,h)*.32;k=cl(k);
    const T=C.length-1,f=k*T,i=Math.min(T-1,f|0),v=ss(f-i,.2,.8),o=(y*w+x)*4,te=(dr(x*.12,y*.3)-.5)*5;for(let j=0;j<3;j++)D[o+j]=mix(C[i][j],C[i+1][j],v)+te;D[o+3]=255*cl(n[2]*5)*(1-ss(y,h*.8,h*.99))}
  c.putImageData(d,0,0);return g}
function gumpal(x,y,w,h,n,sd){seed(sd);const b=[];for(let i=0;i<n;i++){const u=R(-1,1),p=1-u*u,r=R(.13,.3)*h*(0.45+p*.75);b.push([x+u*w/2,y-R(0,1)*p*h*.72,r,R(0,30)])}for(let i=0;i<n*1.6;i++){const q=b[R(n)|0],a=R(-2.9,-.2);b.push([q[0]+Math.cos(a)*q[2]*.8,q[1]+Math.sin(a)*q[2]*.8,q[2]*R(.3,.55),q[3]+q[2]*.35])}return b}
// sapuan daun: titik daun kecil bernada, terang dari kiri atas
function daunDab(c,x,y,s,a,f){c.save();c.translate(x,y);c.rotate(a);c.fillStyle=f;c.beginPath();c.moveTo(-s,0);c.quadraticCurveTo(-s*.1,-s*1.05,s,0);c.quadraticCurveTo(-s*.1,s*.95,-s,0);c.fill();c.restore()}
// tiap gumpal punya sisi terang (kiri atas) dan sisi teduh; gumpal belakang dilukis dulu
function rimbun(c,bola,P,s,rapat=1,o={}){const L=o.L||[-.55,-.8],N=P.length*2-1;
  for(const b of bola){c.fillStyle=tangga(P,cl(.12+(b[4]||0)));c.beginPath();c.arc(b[0],b[1],b[2]*.84,0,TAU);c.fill()}
  for(const b of bola){const n=b[2]*b[2]/(s*s)*1.9*rapat,D=[],g=R(-.09,.09)+(b[4]||0);
    for(let i=0;i<n;i++){const a=R(TAU),r=Math.pow(R(),.55)*(R()<.1?1.13:1),nx=Math.cos(a)*r,ny=Math.sin(a)*r,z=Math.sqrt(Math.max(0,1-r*r));const k=.3+(nx*L[0]+ny*L[1])*.62+z*.1+g+(dr3((b[0]+nx*b[2])*.035,(b[1]+ny*b[2])*.035)-.5)*.34;D.push([b[0]+nx*b[2],b[1]+ny*b[2]*.92,k,R(.6,1.2)*s,R(-.7,.7)+nx*.9])}
    D.sort((a,b)=>a[2]-b[2]);for(const q of D)daunDab(c,q[0],q[1],q[3],q[4],tangga(P,Math.round(cl(q[2])*N)/N))}}
// tekstur cat air: pigmen menggenang + serat kertas, dikalikan di atas isi
function basah(c,w,h,k=.1,sk=.006){const q=4,g=cv(w/q|0,h/q|0),z=g.getContext('2d'),d=z.createImageData(g.width,g.height),D=d.data,ox=R(200),oy=R(200);for(let y=0;y<g.height;y++)for(let x=0;x<g.width;x++){const n=dr3(x*q*sk+ox,y*q*sk+oy),e=Math.abs(n-.5)<.018?.35:0,v=(n-.5)*2+e*.6,o=(y*g.width+x)*4;D[o]=v>0?60:255;D[o+1]=v>0?44:244;D[o+2]=v>0?70:214;D[o+3]=255*cl(Math.abs(v)*k*2.2)}z.putImageData(d,0,0);c.save();c.globalCompositeOperation='source-atop';c.imageSmoothingQuality='high';c.drawImage(g,0,0,w,h);c.restore()}
// sapuan kuas lebar mengikuti arah, untuk dinding, tanah, atap
function kuas(c,x0,y0,x1,y1,P,n,pj,lb,ar=0,al=.5){for(let i=0;i<n;i++){const x=R(x0,x1),y=R(y0,y1),a=ar+R(-.09,.09),l=pj*R(.5,1.4),f=P[R(P.length)|0];c.globalAlpha=al*R(.4,1);c.strokeStyle=f;c.lineWidth=lb*R(.4,1.2);c.lineCap='round';c.beginPath();c.moveTo(x-Math.cos(a)*l/2,y-Math.sin(a)*l/2);c.quadraticCurveTo(x+R(-4,4),y+R(-4,4),x+Math.cos(a)*l/2,y+Math.sin(a)*l/2);c.stroke()}c.globalAlpha=1}
function genteng(c,p,P,baris){ // p: kiri-atas, kanan-atas, kanan-bawah, kiri-bawah
  const pt=(u,v)=>{const a=[mix(p[0][0],p[1][0],u),mix(p[0][1],p[1][1],u)],b=[mix(p[3][0],p[2][0],u),mix(p[3][1],p[2][1],u)];return[mix(a[0],b[0],v),mix(a[1],b[1],v)]};
  poly(c,p,P[1]);const W0=Math.hypot(p[2][0]-p[3][0],p[2][1]-p[3][1]),k=Math.round(W0/20);
  for(let r=0;r<baris;r++)for(let i=0;i<k;i++){const v=r/baris,v2=(r+1)/baris,u=i/k,u2=(i+1)/k,a=pt(u,v),b=pt(u2,v),d=pt(u2,v2),e=pt(u,v2),n=dr3(i*.35+r*2.1,r*.5)+R(-.12,.12);c.fillStyle=tangga(P,cl(n*1.1));c.beginPath();c.moveTo(...a);c.lineTo(...b);c.lineTo(d[0],d[1]);c.quadraticCurveTo((d[0]+e[0])/2,(d[1]+e[1])/2+6,e[0],e[1]);c.fill();c.strokeStyle='rgba(84,30,26,.38)';c.lineWidth=1.6;c.beginPath();c.moveTo(d[0],d[1]);c.quadraticCurveTo((d[0]+e[0])/2,(d[1]+e[1])/2+6,e[0],e[1]);c.stroke()}}
function rumput(c,x0,x1,y,h,P,n){for(let i=0;i<n;i++){const x=R(x0,x1),hh=h*R(.4,1.15),b=R(-.5,.5)*hh;c.strokeStyle=P[R(P.length)|0];c.lineWidth=R(1.6,4.2);c.lineCap='round';c.beginPath();c.moveTo(x,y+R(-3,5));c.quadraticCurveTo(x+b*.2,y-hh*.6,x+b,y-hh);c.stroke()}}
function pisang(c,x,y,s,sd,P=['#2f5f3a','#4f8a3f','#86b34c','#c9d86a']){seed(sd);for(let i=0;i<3;i++){c.strokeStyle=['#6d7a45','#8b9a55','#a6b06a'][i];c.lineWidth=(30-i*9)*s;c.lineCap='round';c.beginPath();c.moveTo(x-i*3*s,y);c.quadraticCurveTo(x+6*s,y-140*s,x+4*s,y-270*s);c.stroke()}
  const n=9;for(let i=0;i<n;i++){const a=-2.75+i*(2.4/(n-1))+R(-.12,.12);leaf(c,x+4*s,y-262*s,R(210,300)*s,a,(a>-1.57?1:-1)*R(.8,1.5),R(30,40)*s,tangga(P,R(.15,.85)),i%2?'#d5e08a':'#a9c066')}}
function kelapa(c,x,y,s,sd,P=['#2f5f4a','#4c8353','#7fae5a','#b9cf72']){seed(sd);c.strokeStyle='#8a7460';c.lineCap='round';c.lineWidth=17*s;c.beginPath();c.moveTo(x,y);c.quadraticCurveTo(x+22*s,y-300*s,x+70*s,y-560*s);c.stroke();c.strokeStyle='rgba(255,226,180,.4)';c.lineWidth=5*s;c.beginPath();c.moveTo(x-5*s,y);c.quadraticCurveTo(x+16*s,y-300*s,x+65*s,y-560*s);c.stroke();
  for(let i=0;i<12;i++){const a=-3.3+i*.31+R(-.1,.1),L=R(190,250)*s,dr0=(a>-1.57?1:-1)*R(1.1,1.7),f=tangga(P,R());let px=x+70*s,py=y-560*s,an=a;for(let j=0;j<44;j++){const u=j/44,w=62*s*Math.sin(Math.PI*Math.pow(u,.6))+4;for(const d of[-1,1]){c.strokeStyle=f;c.lineWidth=4.2*s;c.beginPath();c.moveTo(px,py);c.quadraticCurveTo(px+Math.cos(an+d*.9)*w*.6,py+Math.sin(an+d*.9)*w*.6,px+Math.cos(an+d*.7)*w,py+Math.sin(an+d*.7)*w+w*.35);c.stroke()}px+=Math.cos(an)*L/44;py+=Math.sin(an)*L/44;an+=dr0/44}}}
// ---------- bahan bersama
const HIJAU=['#1f4a3c','#2c6446','#468a48','#76ad4c','#b4cf5c','#e6e88a'],HIJAUJ=['#5b9a86','#74b08c','#98c594','#c2dba0'];
function langit(P,A,sd,opt={}){const w=1500,h=1500,g=cv(w,h),c=g.getContext('2d');c.fillStyle=lg(c,0,0,0,h,P);c.fillRect(0,0,w,h);seed(sd);kuas(c,0,0,w,h*.9,opt.k||['#fff','#2f7fc0','#8fd0e8'],240,360,46,-.04,.05);
  // awan tipis
  kuas(c,0,h*.12,w,h*.5,[opt.tipis||'#ffffff'],60,300,16,-.1,.13);basah(c,w,h,.03,.004);return g}
// aspal/tanah sebagai ubin, dipasang plane() milik world25
function ubinTanah(P,sd,o={}){seed(sd);const Q=1600,g=cv(Q,Q),c=g.getContext('2d');c.fillStyle=P[1];c.fillRect(0,0,Q,Q);kuas(c,0,0,Q,Q,P,2600,150,26,0,.3);for(let i=0;i<700;i++)el(c,R(Q),R(Q),R(1.5,6),R(1,3.4),P[R(P.length)|0]);
  if(o.teduh){const q=4,n=Q/q,m=cv(n,n),z=m.getContext('2d'),D=z.createImageData(n,n),f=rgb(o.teduh);for(let y=0;y<n;y++)for(let x=0;x<n;x++){const a=dr3(x*.011,y*.02),b=dr3(x*.045+9,y*.07+3),v=ss(a+(b-.5)*.75,.47,.53),i=(y*n+x)*4;D.data[i]=f[0];D.data[i+1]=f[1];D.data[i+2]=f[2];D.data[i+3]=255*v*(o.pekat||.4)}z.putImageData(D,0,0);c.imageSmoothingQuality='high';c.drawImage(m,0,0,Q,Q)}
  basah(c,Q,Q,.05,.01);return g}
// bayangan daun berbintik di tanah, bergerak pelan
function bintik(c,t,Z0,Z1,X0,X1,n,f,sd){seed(sd);for(let i=0;i<n;i++){const X=R(X0,X1)+Math.sin(t*.9+i)*5,Z=R(Z0,Z1),r=R(14,58),q=P3(X,0,Z);if(q[3]<100)continue;c.fillStyle=f;c.beginPath();c.ellipse(q[0],q[1],r*q[2]*1.25,r*q[2]*.26,R(-.1,.1),0,TAU);c.fill()}}
// kertas: serat halus di seluruh layar
let KERTAS=null;function kertas(c,k=1){if(!KERTAS){const g=cv(W,H),z=g.getContext('2d'),d=z.createImageData(W,H),D=d.data;for(let y=0;y<H;y++)for(let x=0;x<W;x++){const n=(dr(x*.55,y*.55)-.5)*.7+(dr(x*.16+30,y*.19)-.5)*.5,o=(y*W+x)*4;const v=n>0;D[o]=v?255:50;D[o+1]=v?248:34;D[o+2]=v?226:44;D[o+3]=Math.abs(n)*62}z.putImageData(d,0,0);KERTAS=g}c.globalAlpha=k;c.drawImage(KERTAS,0,0);c.globalAlpha=1}
