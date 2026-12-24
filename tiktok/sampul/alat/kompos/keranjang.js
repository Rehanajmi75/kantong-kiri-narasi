// garis tepi sabuk di sprite asli sedikit keluar badan; rapikan (dari profil.js)
function rapi(){const c=ART.b25.getContext('2d');c.save();c.setTransform(1,0,0,1,0,0);c.globalCompositeOperation='destination-in';c.translate(480,580);c.scale(2,2);egg(c,3.2);c.fillStyle='#000';c.fill();c.restore()}
// Keranjang Takakura berisi kompos dan sisa dapur. x,y = tengah bibir; W lebar; H tinggi
function keranjang(c,x,y,W,H){
 const w=W/2,b=w*.82,r=w*.2,rb=r*.72;c.save();c.translate(x,y);
 el(c,0,0,w,r,'#b9a988',INK,9);
 // gundukan kompos
 const G=`M${-w+16} 4 C${-w*.82} ${-r*1.05} ${-w*.42} ${-r*1.7} 0 ${-r*1.75} C${w*.42} ${-r*1.7} ${w*.82} ${-r*1.05} ${w-16} 4 Q${w*.6} ${r*.95} 0 ${r*.95} Q${-w*.6} ${r*.95} ${-w+16} 4Z`;
 pth(c,G,lg(c,0,-r*1.7,0,r,[[0,'#8a5732'],[.5,'#5f3720'],[1,'#371d11']]),INK,8);
 c.save();c.clip(new Path2D(G));seed(11);
 for(let i=0;i<150;i++){const px=R(-w,w),py=R(-r*1.7,r),k=R(4,13);el(c,px,py,k,k*.7,['#a06a3e','#43241480','#2f1a10','#7a4a2a','#c08a55'][Math.floor(R(0,4.99))],null,0,R(0,3))}c.restore();
 // sisa dapur: wortel, kulit telur, daun, kulit pisang, potongan tomat
 c.save();c.translate(-w*.46,-r*1.2);c.rotate(-.5);pth(c,'M-16 -44 Q0 -58 18 -44 L8 46 Q0 56 -8 46Z',lg(c,-18,0,18,0,[[0,'#ffa648'],[1,'#e06a1c']]),INK,7);pth(c,'M-9 -20 h12 M-6 4 h12',null,'#b94f12',4);
  for(const a of[-.5,0,.5]){c.save();c.translate(0,-48);c.rotate(a);pth(c,'M0 0 Q-13 -26 0 -46 Q13 -26 0 0Z','#5fae45',INK,5);c.restore()}c.restore();
 c.save();c.translate(-w*.05,-r*1.62);c.rotate(.15);pth(c,'M-44 2 L-30 -14 L-16 2 L0 -16 L15 1 L30 -13 L44 2 Q42 46 0 48 Q-42 46 -44 2Z',lg(c,-40,0,44,40,[[0,'#fffdf4'],[1,'#e4cfae']]),INK,7);c.restore();
 c.save();c.translate(w*.4,-r*1.35);c.rotate(.55);pth(c,'M-62 14 Q-30 -44 62 -20 Q36 40 -62 14Z',lg(c,-60,-30,50,30,[[0,'#9bd45c'],[1,'#3f8f3a']]),INK,7);pth(c,'M-54 12 Q0 0 54 -17 M-20 6 L-12 -18 M8 0 L20 -24 M-4 4 L10 18',null,'#2d6b2c',4);c.restore();
 c.save();c.translate(w*.7,-r*.5);c.rotate(-.2);pth(c,'M-34 0 A34 34 0 0 0 34 0Z','#e8412f',INK,7);pth(c,'M-24 5 A24 24 0 0 0 24 5Z','#ff8a6a');el(c,-9,13,3,5,'#ffe3a0');el(c,9,13,3,5,'#ffe3a0');c.restore();
 c.save();c.translate(-w*.76,-r*.55);c.rotate(.35);pth(c,'M-30 14 Q-26 -30 30 -26 Q34 -12 20 -6 Q-6 -4 -8 18 Q-20 26 -30 14Z','#ffd94a',INK,7);c.restore();
 // dinding depan
 const D=`M${-w} 0 A${w} ${r} 0 0 0 ${w} 0 L${b} ${H} A${b} ${rb} 0 0 1 ${-b} ${H}Z`;
 pth(c,D,lg(c,-w,0,w,0,[[0,'#fffdf5'],[.45,'#f6ecd8'],[1,'#c9b590']]),INK,10);
 c.save();c.clip(new Path2D(D));
 const n=9,m=4;for(let j=0;j<m;j++)for(let i=0;i<n;i++){const u0=-1+2*(i+.24)/n,u1=-1+2*(i+.76)/n,v0=.3+j*.165,v1=v0+.105;
  const p=(u,v)=>{const a=u*1.35,W0=mix(w,b,v),rr0=mix(r,rb,v);return[W0*Math.sin(a)/Math.sin(1.35),H*v+rr0*Math.cos(a)]};
  poly(c,[p(u0,v0),p((u0+u1)/2,v0),p(u1,v0),p(u1,v1),p((u0+u1)/2,v1),p(u0,v1)],j<1?'#6b4023':'#4a2918',INK,5)}
 c.fillStyle=lg(c,0,H*.8,0,H+rb,[[0,'rgba(90,45,20,0)'],[1,'rgba(90,45,20,.35)']]);c.fillRect(-w,0,2*w,H+rb);c.restore();
 // bibir keranjang
 const T=56,L=`M${-w-8} -6 A${w+8} ${r+4} 0 0 0 ${w+8} -6 L${w+2} ${T-14} A${w+2} ${r+4} 0 0 1 ${-w-2} ${T-14}Z`;
 pth(c,L,lg(c,-w,0,w,0,[[0,'#ffffff'],[.5,'#fbf3e2'],[1,'#d6c4a2']]),INK,10);
 c.beginPath();c.ellipse(0,2,w-10,r+2,0,Math.PI*.62,Math.PI*.9);P(c,null,'rgba(255,255,255,.95)',8);
 c.restore()}
function sampulKompos(c,o){const s=o.s,x=o.x,y=o.y,ky=o.ky,w=o.w;
 pak25(c,{pit:.12,psi:0,tilt:0,x,y,s,mouth:.75,brow:.9,look:[0,.25],legs:0,
  R:{x:(-w/2+4)/s,y:(ky-y+18)/s,b:34,p:'rest'},L:{x:(w/2-4)/s,y:(ky-y+18)/s,b:-34,p:'rest'}});
 keranjang(c,x,ky,w,o.h);
 for(const k of[-1,1]){c.save();c.translate(x+k*(w/2+2),ky+14);c.scale(s,s);hand(c,0,0,Math.PI+k*.75,'grip',k);c.restore()}}
