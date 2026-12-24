// Foto profil TikTok Kantong Kiri. Pak Kantong asli dari animasi2d/world25.js (pak25), semua dari kode.
const S0=1080;
const siluet=(src,r,col)=>{const g=cv(S0,S0),z=g.getContext('2d');for(let i=0;i<48;i++){const a=i/48*TAU;z.drawImage(src,r*Math.cos(a),r*Math.sin(a))}z.globalCompositeOperation='source-in';z.fillStyle=col;z.fillRect(0,0,S0,S0);return g};
const lapis=f=>{const g=cv(S0,S0);f(g.getContext('2d'));return g};
function sinar(c,x,y,a,b,ray,n=14,rot=.1){c.fillStyle=rg(c,x,y,60,820,[[0,a],[1,b]]);c.fillRect(0,0,S0,S0);c.fillStyle=ray;for(let i=0;i<n;i++){const t=i/n*TAU+rot,w=TAU/n/4;c.beginPath();c.moveTo(x,y);c.lineTo(x+1300*Math.cos(t-w),y+1300*Math.sin(t-w));c.lineTo(x+1300*Math.cos(t+w),y+1300*Math.sin(t+w));c.fill()}}
function stiker(c,L,r=16,sh=1){if(sh){c.save();c.globalAlpha=.28;c.drawImage(siluet(L,r,'#3a1208'),10,22);c.restore()}c.drawImage(siluet(L,r,'#fffaf0'),0,0);c.drawImage(L,0,0)}
function koin(c,x,y,r,s,rot=0){c.save();c.translate(x,y);c.rotate(rot);el(c,0,0,r,r,lg(c,-r,-r,r,r,[[0,'#ffe36a'],[.5,'#f7b82a'],[1,'#d9861a']]),INK,r*.07);el(c,0,0,r*.76,r*.76,lg(c,-r,-r,r,r,[[0,'#f2a51f'],[1,'#ffd34a']]),'#b86a12',r*.045);
  c.font=`800 ${r*1.35}px Baloo`;c.textAlign='center';c.lineJoin='round';c.strokeStyle='#fff6d8';c.lineWidth=r*.2;c.strokeStyle='#8a3d08';c.strokeText(s,0,r*.46);c.fillStyle='#fffaf0';c.fillText(s,0,r*.46);
  c.beginPath();c.arc(0,0,r*.88,Math.PI*1.08,Math.PI*1.42);P(c,null,'rgba(255,255,255,.85)',r*.07);c.restore()}
// garis tepi sabuk di sprite asli sedikit keluar badan (di video tertutup lengan); rapikan
function rapi(){const c=ART.b25.getContext('2d');c.save();c.setTransform(1,0,0,1,0,0);c.globalCompositeOperation='destination-in';c.translate(480,580);c.scale(2,2);egg(c,3.2);c.fillStyle='#000';c.fill();c.restore()}
const muka={pit:.12,blink:0};
const egg0=(z,x,y,k)=>{z.beginPath();for(let i=0;i<=90;i++){const a=i/90*TAU,yn=Math.sin(a);z.lineTo(x+k*192*(1+.09*yn)*Math.cos(a),y+k*240*yn)}z.closePath()};
const FP={
 A(c){sinar(c,540,560,'#ff8a4a','#ee3f2c','rgba(255,220,120,.20)');
  stiker(c,lapis(z=>pak25(z,{...muka,x:540,y:800,s:2.0,psi:-.1,tilt:-.04,mouth:.75,brow:.7,look:[.05,-.05]})),18)},
 B(c){sinar(c,540,500,'#7fe0d2','#1fa79c','rgba(255,255,255,.16)');
  stiker(c,lapis(z=>{pak25(z,{...muka,x:540,y:626,s:1.5,psi:.2,tilt:.02,mouth:.22,brow:.7,look:[0,0]});
   // saku merah: bibir saku di bawah mulut, ujung bawah keluar lingkaran supaya terasa besar
   z.save();egg0(z,540,626,1.5);z.clip();z.globalAlpha=.32;pth(z,'M200 712 Q540 772 880 712 L880 676 Q540 728 200 676Z','#5a2508');z.restore();
   pth(z,'M190 706 Q540 772 890 706 L872 1140 L208 1140Z',lg(z,240,720,840,1100,[[0,'#ff5a45'],[.5,'#e23a2c'],[1,'#b5241f']]),INK,13);
   pth(z,'M190 706 Q540 772 890 706 L887 770 Q540 836 193 770Z','#ff6e55',INK,11);
   z.setLineDash([26,17]);pth(z,'M228 808 Q540 864 852 808',null,'#ffe2b8',8);z.setLineDash([]);
   z.font='800 180px Baloo';z.textAlign='center';z.lineJoin='round';z.strokeStyle='#7c1410';z.lineWidth=26;z.strokeText('KK',540,1000);z.fillStyle='#fffaf0';z.fillText('KK',540,1000);
   for(const s of[-1,1]){z.save();z.translate(540+s*(s>0?182:182),728);z.scale(1.55,1.55);hand(z,0,0,Math.PI+s*.1,'grip',s);z.restore()}
  }),16)},
 C(c){sinar(c,540,560,'#ffb347','#f4701f','rgba(255,240,170,.22)',14,.3);
  stiker(c,lapis(z=>{pak25(z,{...muka,x:418,y:742,s:1.66,psi:.2,tilt:-.05,mouth:.45,round:1,brow:1,look:[.75,.05]});
   koin(z,822,690,178,'?',.1);z.save();z.translate(782,872);z.scale(1.65,1.65);hand(z,0,0,.1,'grip',-1);z.restore()}),17)}
};
