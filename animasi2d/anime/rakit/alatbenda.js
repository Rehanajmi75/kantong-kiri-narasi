// ===== Alat bersama genre benda sehari-hari (v41 sampai v45), di atas alatpk.js =====
const SIAP={},KB={};
// benda lukis: warna lewat paint(), garis tepi digambar terpisah supaya tetap tajam dan tidak tembus benda di depannya
function benda(key,w,h,fn,o={}){
  const mk=(c,ink)=>{const g=(path,f,lw,s)=>{if(ink){if(f){c.globalCompositeOperation='destination-out';path(c,'#000');c.globalCompositeOperation='source-over'}if(lw&&!s)path(c,null,INK,lw)}else{if(f)path(c,f);if(s)path(c,null,s,lw)}};
    return{ink,c,rr:(x,y,w,h,r,f,lw=6,s)=>g((c,F,S,L)=>rr(c,x,y,w,h,r,F,S,L),f,lw,s),el:(x,y,a,b,f,lw=6,s,rot=0)=>g((c,F,S,L)=>el(c,x,y,a,b,F,S,L,rot),f,lw,s),
      pth:(d,f,lw=6,s)=>g((c,F,S,L)=>pth(c,d,F,S,L),f,lw,s),poly:(p,f,lw=6,s,cl=1)=>g((c,F,S,L)=>poly(c,p,F,S,L,cl),f,lw,s),
      pipa:(d,w,f)=>{pth(c,d,null,INK,w+12);pth(c,d,null,f,w)},txt:(s,x,y,px,f,st)=>{if(!ink)return;c.font=`800 ${px}px Baloo`;c.textAlign='center';if(st){c.strokeStyle=st;c.lineWidth=px*.18;c.lineJoin='round';c.strokeText(s,x,y)}c.fillStyle=f;c.fillText(s,x,y)}}};
  const ik=cv(w,h),z=ik.getContext('2d');fn(mk(z,true));seed(o.sd||5);
  const p=paint(w,h,c=>{fn(mk(c,false))},{passes:o.passes||[[11,1.3,11],[5,1,13]],flow:o.flow});p.getContext('2d').drawImage(ik,0,0);ART[key]=p;mips(key,p,4);return p}
const taruh=(c,key,X,Y,Z,s=1,ax=.5,ay=1,o)=>spr(c,key,X,Y,Z,s,ax,ay,o);
const hati=(c,x,y,s,f)=>{c.save();c.translate(x,y);c.scale(s,s);pth(c,'M0 10 C-20 -14 -8 -26 0 -12 C8 -26 20 -14 0 10Z',f,INK,4);c.restore()};
const wavy=(c,x,y,h,f,w,n=1)=>pth(c,`M${x} ${y} q${14*n} ${-h/6} 0 ${-h/3} q${-14*n} ${-h/6} 0 ${-h/3} q${14*n} ${-h/6} 0 ${-h/3}`,null,f,w);


const zum=(c,x,y,k,f)=>{c.save();c.translate(540,1000);c.scale(k,k);c.translate(-x,-y);f(c);c.restore()};
// Pak Kantong tanpa bayangan panjang, untuk lantai dalam ruangan atau potongan tanah
function pki(c,t,X,Z,S,o={}){const m=env(t+MULAI[NS]);shade(c,X+16,Z-10,190*S*(1-(o.lift||0)/600),54*S,.36);pakW(c,X,-(o.lift||0),Z,S,{legs:1,blink:kdp(t),yaw:-.1,pit:.12+goy(t,1.6)*.02,tilt:goy(t,1.3)*.015,brow:.5+m*.4,look:o.bicara?[0,.05]:[-.4,.4],...o,mouth:o.bicara?Math.max(.08,m):(o.mouth===undefined?.12:o.mouth)})}
const kR=(x,y,a=.5,p='open',b=46)=>({x,y,a,p,b}),kL=(x,y,a=-.5,p='open',b=-56)=>({x,y,a,p,b,f:-1});
const lambai=(t,y=-110)=>kL(234,y+goy(t,8)*12,-.5+goy(t,8)*.25);
function halus(c,p){c.beginPath();c.moveTo(...p[0]);for(let i=1;i<p.length-1;i++){const q=p[i],r=p[i+1];c.quadraticCurveTo(q[0],q[1],(q[0]+r[0])/2,(q[1]+r[1])/2)}c.lineTo(...p[p.length-1])}
function garis(c,p,f,l,cap='round'){c.strokeStyle=f;c.lineWidth=l;c.lineCap=cap;c.lineJoin='round';halus(c,p);c.stroke()}
const lerpP=(a,b,u)=>a.map((q,i)=>[mix(q[0],b[i][0],u),mix(q[1],b[i][1],u)]);
function sepanjang(p,v){const L=[0];for(let i=1;i<p.length;i++)L.push(L[i-1]+Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]));const d=cl(v)*L[L.length-1];let i=1;while(i<L.length-1&&L[i]<d)i++;const u=(d-L[i-1])/Math.max(1e-6,L[i]-L[i-1]);return[mix(p[i-1][0],p[i][0],u),mix(p[i-1][1],p[i][1],u)]}
function bauA(c,x,y,h,t,i=0,al=1,l=11){const v=(t*.55+i*.37)%1;c.save();c.globalAlpha=al*Math.sin(Math.PI*v);wavy(c,x+goy(t,2,i)*8,y-v*h*.55,h,INK,l+7,i%2?1:-1);wavy(c,x+goy(t,2,i)*8,y-v*h*.55,h,'#9fd35a',l,i%2?1:-1);c.restore()}
function konfeti(c,t,a,n=60){const v=t-a;if(v<0||v>3)return;seed(41);for(let i=0;i<n;i++){const s=i%2?-1:1,x=540+s*R(420,560)-s*R(80,820)*(1-Math.exp(-v*2.2)),y=1250-R(500,1250)*(1-Math.exp(-v*2.6))+240*v*v;c.save();c.translate(x,y);c.rotate(v*R(-8,8)+i);rr(c,-13,-8,26,16,4,['#f2694f','#ffd23c','#4fae9a','#7fb8e0','#fffaf0'][i%5],INK,3);c.restore()}}
function panah(c,x,y,r,s,f='#ffd23c'){if(s<=.01)return;c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);pth(c,'M-90 -26 L20 -26 L20 -66 L96 0 L20 66 L20 26 L-90 26Z',f,INK,9);c.restore()}
function ukuran(c,A,B,s,f='#ffd23c'){if(s<=.01)return;const e=[mix(A[0],B[0],s),mix(A[1],B[1],s)];for(const[k,l]of[[INK,24],[f,12]]){c.strokeStyle=k;c.lineWidth=l;c.lineCap='round';c.beginPath();c.moveTo(...A);c.lineTo(...e);for(const q of[A,e]){c.moveTo(q[0],q[1]-30);c.lineTo(q[0],q[1]+30)}c.stroke()}}
const nama=(c,t,a,B,x=540,y=480,o={})=>kar(c,x,y,pop(t,a-.08)*(1+.018*goy(t,5)),o.r===undefined?-.03:o.r,B,{f:'#ffe9a8',...o});
function timAB(c,t,A,B,o={}){const a=w('A'),b=w('B');lenc(c,o.xa||215,o.y||1110,pop(t,a-.03),'A','#c8483a');lenc(c,o.xb||870,o.y||1110,pop(t,b-.03),'B','#2f7f78');if(t>a)kar(c,o.xa||225,(o.y||1110)+165,pop(t,a+.05),0,[[A,58,M_]]);if(t>b)kar(c,o.xb||855,(o.y||1110)+165,pop(t,b+.05),0,[[B,58,H_]])}
function ikut(c,t,y=470,gy=520){const f=w('Follow');gelembung(c,330,gy,pop(t,.1)*(1-ss(t,f-.1,f+.1)),c=>{hrf(c,'A',-132,42,120,'#c8483a');hrf(c,'atau',-24,18,46,'#8a6a58');hrf(c,'B?',106,42,120,'#2f7f78')});kar(c,540,y,pop(t,f)*(1+.02*goy(t,6)),-.03,[['FOLLOW',60,C_],['Kantong Kiri',104,M_]],{f:'#ffe9a8'})}
init25=async function(){await init0g();buildWorld();buildPak25();const s0=ART.sky;MIP.sky25=[s0];mips('sky25',s0,3);buildG();return 1};
let LP25;function lapisan(c,al,fn){LP25=LP25||cv(W,H);const g=LP25.getContext('2d');g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.clearRect(0,0,W,H);g.setTransform(c.getTransform());fn(g);c.save();c.setTransform(1,0,0,1,0,0);c.globalAlpha=al;c.drawImage(LP25,0,0);c.restore()} // gambar satu lapis utuh, baru ditembuspandangkan
