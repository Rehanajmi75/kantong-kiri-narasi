// ===== 2.5D: painted pieces placed in a real perspective space (Y up is negative, ground = 0) =====
const CAM={x:0,y:-640,z:-1300,a:0,hz:820,f:1300,focus:1300,ap:13};
function P3(X,Y,Z){const dx=X-CAM.x,dz=Z-CAM.z,s=Math.sin(CAM.a),c=Math.cos(CAM.a),d=dx*s+dz*c,k=CAM.f/Math.max(d,1);return[540+(dx*c-dz*s)*k,CAM.hz+(Y-CAM.y)*k,k,d]}
function orbit(tx,tz,dist,a){CAM.a=a;CAM.x=tx-dist*Math.sin(a);CAM.z=tz-dist*Math.cos(a)}
const coc=d=>CAM.ap*CAM.f*Math.abs(1/CAM.focus-1/Math.max(d,60));
const MIP={};
function mips(key,img,n=6){const m=[img];for(let i=1;i<n;i++){const p=m[i-1],w=Math.max(2,p.width>>1),h=Math.max(2,p.height>>1),g=cv(w,h),z=g.getContext('2d');z.imageSmoothingQuality='high';z.filter='blur(.7px)';z.drawImage(p,0,0,w,h);m.push(g)}MIP[key]=m;return m}
// sprite standing at a world point; blur comes from a mip chain so focus pulls stay cheap
function spr(c,key,X,Y,Z,ws,ax,ay,o={}){const[x,y,k,d]=P3(X,Y,Z);if(d<90)return;const m=MIP[key],w0=m[0].width,h0=m[0].height,s=ws*k;
  let al=(o.al===undefined?1:o.al)*lin(d,90,260);if(al<=.01||x+w0*s<-100||x-w0*s>W+100)return;
  const L=cl(Math.log2(Math.max(coc(d)/s,1)/1.1),0,m.length-1),i=L|0,f=L-i;c.save();c.translate(x,y);if(o.sk)c.transform(1,0,o.sk,1,0,0);if(o.rot)c.rotate(o.rot);c.scale(s*(o.flip?-1:1)*(o.sx||1),s);c.imageSmoothingQuality='medium';
  c.globalAlpha=al;c.drawImage(m[i],-ax*w0,-ay*h0,w0,h0);if(f>.05&&m[i+1]){c.globalAlpha=al*f;c.drawImage(m[i+1],-ax*w0,-ay*h0,w0,h0)}c.restore()}
let QS=1;const BUF=[];function buf(i,q){const n=i+'_'+q;return BUF[n]||(BUF[n]=cv(W*q,H*q))}
// animated piece: drawn in screen space, defocused by its distance, optionally sunk into haze
function dyn(c,d,fn,haze){const b=coc(d);if(b<1.4&&!haze){fn(c);return}const q=b<1.4?1:b<5?.5:.25,A=buf(0,q),z=A.getContext('2d');z.setTransform(1,0,0,1,0,0);z.globalAlpha=1;z.globalCompositeOperation='source-over';z.clearRect(0,0,A.width,A.height);z.scale(q,q);QS=q;fn(z);QS=1;
  if(haze&&haze[3]>0){z.setTransform(1,0,0,1,0,0);z.globalAlpha=1;z.globalCompositeOperation='source-atop';z.fillStyle=`rgba(${haze.join()})`;z.fillRect(0,0,A.width,A.height);z.globalCompositeOperation='source-over'}
  let S=A;if(b>=1.4){S=buf(1,q);const y=S.getContext('2d');y.clearRect(0,0,S.width,S.height);y.filter=`blur(${(b*q*.55).toFixed(2)}px)`;y.drawImage(A,0,0);y.filter='none'}
  c.save();c.imageSmoothingQuality='high';c.drawImage(S,0,0,W,H);c.restore()}
// true ground plane, one affine strip per few scanlines
const TILE={};function tile(key,img,tp){const w=img.width,h=img.height,g=cv(w*2,h*2),z=g.getContext('2d');for(const[a,b]of[[0,0],[1,0],[0,1],[1,1]]){z.save();z.translate(a?2*w:0,b?2*h:0);z.scale(a?-1:1,b?-1:1);z.drawImage(img,0,0);z.restore()}TILE[key]={m:mips(key,g,6),tp}}
function plane(c,key,x0,z0,far){const T=TILE[key],s=Math.sin(CAM.a),co=Math.cos(CAM.a),Hh=-CAM.y,st=4;
  for(let y=Math.max(0,Math.floor(CAM.hz+Hh*CAM.f/far));y<H;y+=st){const ym=y+st/2,d=Hh*CAM.f/(ym-CAM.hz);if(d<=0)continue;const k=CAM.f/d,v=Hh*CAM.f/(d*d);
    const L=cl(Math.round(Math.log2(Math.max(T.tp/k,coc(d)*T.tp/k/1.6,1))),0,5),im=T.m[L],q=(1<<L)/T.tp;
    c.save();c.beginPath();c.rect(0,y,W,st+.6);c.clip();
    // screen = M*(X,Z)
    c.transform(k*co,-v*s,-k*s,-v*co,540-k*(CAM.x*co-CAM.z*s),ym+v*(d+CAM.x*s+CAM.z*co));
    c.translate(x0,z0);c.scale(q,q);const p=T['p'+L]||(T['p'+L]=c.createPattern(im,'repeat'));c.fillStyle=p;c.fillRect(-9000/q,-9000/q,18000/q,18000/q);c.restore()}}
function ring3(X,Y,Z,R,n=64,a0=0,a1=TAU){const r=[];for(let i=0;i<=n;i++){const a=mix(a0,a1,i/n);r.push(P3(X+R*Math.sin(a),Y,Z-R*Math.cos(a)))}return r}
function slice(c,im,sx,sw,A,B,C){ // map source column to parallelogram A(top-left) B(top-right) C(bottom-left)
  const h=im.height;c.save();c.transform((B[0]-A[0])/sw,(B[1]-A[1])/sw,(C[0]-A[0])/h,(C[1]-A[1])/h,A[0],A[1]);c.drawImage(im,sx,0,Math.min(sw+2,im.width-sx),h,0,0,Math.min(sw+2,im.width-sx),h);c.restore()}
function quad3(c,im,X0,Z0,X1,Z1,Y0,Y1,n=36){const sw=im.width/n;for(let i=0;i<n;i++){const u=i/n,v=(i+1)/n,a=[mix(X0,X1,u),mix(Z0,Z1,u)],b=[mix(X0,X1,v),mix(Z0,Z1,v)];slice(c,im,i*sw,sw,P3(a[0],Y0,a[1]),P3(b[0],Y0,b[1]),P3(a[0],Y1,a[1]))}}
const viewA=(X,Z)=>Math.atan2(CAM.x-X,-(CAM.z-Z));
function cyl(c,im,X,Z,R,Y0,Y1,o={}){const n=QS<.5?36:o.n||72,Rb=o.Rb||R,sw=im.width/n,pt=(a,r,Y)=>P3(X+r*Math.sin(a),Y,Z-r*Math.cos(a));
  const view=Math.atan2(CAM.x-X,-(CAM.z-Z)),vis=[];for(let i=0;i<n;i++){const a=i/n*TAU,b=(i+1)/n*TAU,m=(a+b)/2,f=(CAM.x-X-R*Math.sin(m))*Math.sin(m)-(CAM.z-Z+R*Math.cos(m))*Math.cos(m);if(f>-20)vis.push([a,b,i,Math.atan2(Math.sin(m-view),Math.cos(m-view)),m])}
  vis.sort((p,q)=>Math.abs(q[3])-Math.abs(p[3]));for(const[a,b,i,r,m]of vis){const A=pt(a,R,Y0),B=pt(b,R,Y0),C=pt(a,Rb,Y1),D=pt(b,Rb,Y1);slice(c,im,i*sw,sw,A,B,C);
    const l=Math.sin(m)*-.55+Math.cos(m)*.25;poly(c,[[A[0]-.5,A[1]],[B[0]+.5,B[1]],[D[0]+.5,D[1]+1],[C[0]-.5,C[1]+1]],l>0?`rgba(255,240,190,${l*.42})`:`rgba(18,18,50,${-l*.85})`)}
  const T=ring3(X,Y0,Z,R),Bm=ring3(X,Y1,Z,Rb),ex=(q,s)=>q.reduce((p,v)=>s*v[0]>s*p[0]?v:p);
  if(o.lines!==0){const lt=ex(T,-1),lb=ex(Bm,-1),rt=ex(T,1),rb=ex(Bm,1),w=o.ink||6;poly(c,[lt,lb],null,INK,w,0);poly(c,[rt,rb],null,INK,w,0);poly(c,ring3(X,Y1,Z,Rb,40,view-1.4,view+1.4),null,INK,w,0)}
  return T}
function shade(c,X,Z,rx,rz,al=.38){const p=[];for(let i=0;i<40;i++){const a=i/40*TAU;p.push(P3(X+rx*Math.cos(a),0,Z+rz*Math.sin(a)))}poly(c,p,`rgba(35,34,24,${al})`)}
function tank(c,X,Z,R,h,t,fn){const k=P3(X,-h,Z)[2],T=cyl(c,ART.wall,X,Z,R,-h,0,{ink:5*k});poly(c,T,'#12425c',INK,16*k);poly(c,T,null,'#8fd3e6',9*k);
  const q=ring3(X,-h+20,Z,R-9);const xs=q.map(p=>p[0]),ys=q.map(p=>p[1]),x0=Math.min(...xs),x1=Math.max(...xs),y0=Math.min(...ys),y1=Math.max(...ys);
  c.save();poly(c,T,null);c.clip();poly(c,q,null);c.clip();c.drawImage(ART.water,x0-60+Math.sin(t*.8)*30-CAM.a*200,y0-10,x1-x0+120,y1-y0+20);c.globalAlpha=.42;c.drawImage(ART.water,x0-100-Math.sin(t*.6)*50+CAM.a*260,y0-30+Math.sin(t)*7,x1-x0+200,y1-y0+80);c.globalAlpha=1;
  c.fillStyle=lg(c,0,y0,0,mix(y0,y1,.55),[[0,'rgba(8,38,52,.72)'],[1,'rgba(8,38,52,0)']]);c.fillRect(x0,y0,x1-x0,y1-y0);
  for(let i=0;i<11;i++){const a=i*2.4,u=Math.sin(t*1.4+i*1.9),p=P3(X+Math.cos(a)*R*.68,-h+20,Z+Math.sin(a)*R*.62);c.globalAlpha=.35+.35*u;el(c,p[0],p[1],(R*.07+u*R*.03)*p[2],3*p[2],'#fff3c4')}c.globalAlpha=1;if(fn)fn(c);c.restore();
  // front lip over the water
  const vw=viewA(X,Z),F=ring3(X,-h,Z,R,40,vw-1.5,vw+1.5);poly(c,F,null,INK,17*k,0);poly(c,F,null,'#a5dfee',10*k,0);poly(c,F.map(p=>[p[0],p[1]-2*k]),null,'rgba(255,255,255,.55)',3*k,0)}
function rings3(c,X,Y,Z,t,t0,s=1){for(let i=0;i<3;i++){const u=lin(t,t0+i*.12,t0+i*.12+.95);if(u>0&&u<1)poly(c,ring3(X,Y,Z,(20+u*190)*s,36),null,`rgba(255,246,216,${(1-u)*.85})`,7*(1-u)+1)}}
function splash3(c,X,Y,Z,t,t0,s,sd){const p=P3(X,Y,Z);c.save();c.translate(p[0],p[1]);c.scale(p[2],p[2]);splash(c,0,0,t,t0,s,sd);c.restore()}
// ---- painted pieces ----
const haze=(img,col,a)=>{const z=img.getContext('2d');z.save();z.setTransform(1,0,0,1,0,0);z.globalCompositeOperation='source-atop';z.globalAlpha=a;z.fillStyle=col;z.fillRect(0,0,img.width,img.height);z.restore();return img};
function buildWorld(){seed(51);
  // house alone (front elevation), ground line at y=760, wall x 90..930
  mips('house',haze(paint(1040,800,c=>{c.translate(-520,-360);
    poly(c,[[610,690],[1450,690],[1450,1120],[610,1120]],lg(c,610,0,1450,0,[[0,'#ffe8b8'],[.5,'#f3d2a0'],[1,'#d9ab80']]));for(let i=0;i<17;i++)for(let j=0;j<4;j++)rr(c,608+i*50+(j%2)*22,1024+j*24,44,19,3,['#c56f52','#a95541','#cf7f5c'][R(3)|0]);poly(c,[[610,690],[1450,690],[1450,742],[610,730]],'rgba(105,55,50,.55)');
    pth(c,'M530 712 L690 480 L1400 480 L1540 712Z','#c4553a');for(let r=0;r<10;r++){const y=486+r*23,x0=684-r*16.5,x1=1404+r*14;for(let x=x0;x<x1;x+=30)pth(c,`M${x} ${y} h28 v15 q-14 14 -28 0Z`,['#d3623f','#b94a35','#e17a4d','#a94434'][R(4)|0])}rr(c,524,706,1020,20,4,'#7a4a33');
    rr(c,860,800,150,320,6,'#6b3f2c');rr(c,872,812,126,308,4,'#3f7f73');for(const[x,y,h]of[[888,832,120],[942,832,120]])rr(c,x,y,42,h,3,'#2d6258');rr(c,888,970,96,130,3,'#347064');el(c,984,975,6,6,'#f0c65a');
    for(const x of[672,1070,1270]){rr(c,x,800,140,140,5,'#6b3f2c');rr(c,x+12,812,116,116,3,'#ffdf8f');poly(c,[[x+70,812],[x+70,928]],null,'#6b3f2c',8);poly(c,[[x+12,870],[x+128,870]],null,'#6b3f2c',8);poly(c,[[x-32,796],[x-2,800],[x-2,940],[x-32,948]],'#3f8a7a');poly(c,[[x+172,796],[x+142,800],[x+142,940],[x+172,948]],'#357566')}
  },{passes:[[18,1.4,15],[9,1.2,17],[4,.5,18]]}),'#ffcf96',.16));
  ART.side=haze(paint(500,430,c=>{c.fillStyle='#c78d66';c.fillRect(0,0,500,430);c.fillStyle='#9c5241';c.fillRect(0,330,500,100);rr(c,180,110,130,140,5,'#6b3f2c');rr(c,192,122,106,116,3,'#e8b968')},{passes:[[18,1.4,14],[9,1,16]]}),'#ffcf96',.14);
  mips('tree',haze(paint(700,760,c=>{pth(c,'M330 750 C340 600 320 520 330 420 L380 420 C380 520 376 620 396 750Z','#7a5a3c');for(let i=0;i<46;i++){const a=R(TAU),r=Math.sqrt(R())*250;el(c,350+Math.cos(a)*r,280+Math.sin(a)*r*.8,R(50,90),R(40,70),['#5f8a48','#7da04d','#4b7644','#a0b355'][R(4)|0])}for(let i=0;i<18;i++)el(c,R(150,420),R(60,260),R(26,50),R(18,32),'#c6c866')},{passes:[[24,1.5,18],[12,1.2,20],[6,.5,20]]}),'#ffd59c',.2));
  mips('pot',paint(200,240,c=>{for(let i=0;i<34;i++)el(c,100+R(-62,62),92+R(-70,26),R(14,26),R(10,18),['#4f7f42','#74a04e','#3f6c3d'][R(3)|0]);for(let i=0;i<13;i++)el(c,100+R(-56,56),86+R(-66,10),11,10,['#ef6a55','#f6c445','#f08a9a'][R(3)|0]);poly(c,[[52,120],[148,120],[132,234],[68,234]],'#b8573a');rr(c,46,112,108,22,5,'#cf6c48')},{passes:[[9,1.5,16],[5,1,18]]}));
  mips('post',paint(70,420,c=>{rr(c,16,10,38,400,10,'#b58440');rr(c,20,12,11,396,5,'#ecc67a');for(let j=0;j<4;j++)poly(c,[[16,80+j*95],[54,80+j*95]],null,'#75532a',6,0)},{passes:[[7,1.6,14]],flow:()=>1.57,ink:c=>rr(c,16,10,38,400,10,null,INK,4)}));
  for(let k=0;k<4;k++)mips('tuft'+k,paint(220,190,c=>{for(let i=0;i<46;i++){const x=R(60,160),l=R(70,170),b=R(-60,60);taper(c,[x,186],[x+b*.2,186-l*.6],[x+b,186-l],9,1.5,['#7da042','#a9b84f','#4d7a3c','#c9c663','#5f8a3f'][R(5)|0])}if(k>1)for(let i=0;i<8;i++){const x=R(40,180),y=R(26,110),f=['#f2694f','#ffd35a','#fff3df','#f08fa5'][(k+i)%4];for(let j=0;j<5;j++)el(c,x+Math.cos(j*1.257)*8,y+Math.sin(j*1.257)*7,6.5,6,f);el(c,x,y,4.5,4.5,'#e89a35')}},{passes:[[4,.8,16]],flow:()=>1.5}));
  buildBananaWarm();mips('fgleaf',ART.fgleaf);
  // lawn seen from above: 2000x3000 px = 2700x4000 units
  tile('lawn',paint(1500,2200,c=>{c.fillStyle='#8aa24a';c.fillRect(0,0,1500,2200);for(let i=0;i<260;i++)el(c,R(1500),R(2200),R(30,120),R(20,70),['#7b9945','#9dae52','#6a8c40','#b3b659'][R(4)|0]);
    pth(c,'M640 0 C760 500 560 900 700 1300 C800 1700 640 1900 700 2200 L980 2200 C940 1900 1060 1600 960 1200 C860 900 1040 500 900 0Z','#d9b177');for(let i=0;i<120;i++)el(c,R(690,930),R(2200),R(8,26),R(5,16),['#c79a60','#e8c88e','#b98c58'][R(3)|0]);
    for(let i=0;i<380;i++){const x=R(1500);if(x>620&&x<1000)continue;el(c,x,R(2200),R(2,6),R(2,6),['#f2694f','#ffd35a','#fff3df','#f08fa5'][R(4)|0])}},{passes:[[16,1.2,15],[8,1,18],[4,.35,20]],flow:(x,y)=>Math.sin(x*.01)*1.5}),.62);
  ART.wall=paint(2600,440,c=>{c.fillStyle='#3488bb';c.fillRect(0,0,2600,440);for(let i=0;i<120;i++){const x=R(2600);pth(c,`M${x} 0 q${R(-16,16)} 200 ${R(-8,8)} 440`,null,i%2?'rgba(16,60,105,.5)':'rgba(150,215,235,.45)',R(4,12))}c.fillStyle=lg(c,0,0,0,440,[[0,'rgba(255,255,255,.12)'],[.5,'rgba(0,0,0,0)'],[1,'rgba(12,30,50,.5)']]);c.fillRect(0,0,2600,440);
    for(const y of[130,300]){rr(c,-5,y,2610,26,2,'#8b6331');rr(c,-5,y+3,2610,10,2,'#d9ab5c')}for(let i=0;i<20;i++){const x=20+i*130;rr(c,x,-10,34,460,8,'#a97a3a');rr(c,x+5,-10,10,460,5,'#edc57c');for(let j=0;j<4;j++)poly(c,[[x,50+j*110],[x+34,50+j*110]],null,'#6d4c25',5,0);for(const y of[130,300])poly(c,[[x-3,y-6],[x+37,y+32],[x+37,y-6],[x-3,y+32]],null,'#e8dcb8',5,0)}},{passes:[[12,1.4,13],[6,1.1,16],[3.5,.35,18]],flow:()=>1.55});
  ART.buck=paint(900,260,c=>{c.fillStyle='#f07c3a';c.fillRect(0,0,900,260);c.fillStyle='#d9622b';c.fillRect(0,54,900,16);c.fillRect(0,214,900,46);c.fillStyle='#ffa765';c.fillRect(0,0,900,18)},{passes:[[12,1.5,11],[6,1,13]],flow:()=>0});
  ART.bark=paint(1200,220,c=>{c.fillStyle='#8a5c37';c.fillRect(0,0,1200,220);for(let i=0;i<150;i++){const x=R(1200);pth(c,`M${x} 0 q${R(-10,10)} 110 ${R(-12,12)} 220`,null,['#6b4427','#a9764a','#543520'][R(3)|0],R(4,10))}},{passes:[[9,1.4,14]],flow:()=>1.57});
  mips('coin',(()=>{const g=cv(120,120),z=g.getContext('2d');el(z,60,60,48,48,rg(z,44,40,4,70,[[0,'#ffe98a'],[.5,'#f5bf38'],[1,'#c98420']]),INK,6);el(z,60,60,36,36,null,'#c98420',4);z.fillStyle='#8a5510';z.font='800 40px Baloo';z.textAlign='center';z.fillText('Rp',60,74);return g})());
  mips('dot',(()=>{const g=cv(64,64),z=g.getContext('2d');el(z,32,32,30,30,rg(z,32,32,1,30,[[0,'rgba(255,248,205,1)'],[.35,'rgba(255,240,170,.7)'],[1,'rgba(255,230,140,0)']]));return g})(),3);
  // underwater
  tile('sand',paint(1300,1300,c=>{c.fillStyle='#8f9560';c.fillRect(0,0,1300,1300);for(let i=0;i<190;i++)el(c,R(1300),R(1300),R(30,130),R(12,40),['#a8a468','#7c8a5a','#69805a','#bcb274'][R(4)|0]);for(let i=0;i<150;i++){const x=R(1300),y=R(1300),r=R(6,26);el(c,x+3,y+4,r,r*.8,'rgba(20,50,50,.5)');el(c,x,y,r,r*.8,['#a9ab8e','#7b8a78','#c7bd92'][R(3)|0])}},{passes:[[16,1.2,14],[8,1,16]],flow:(x,y)=>Math.sin(y*.012)*.3}),.7);
  for(let k=0;k<5;k++)mips('weed'+k,paint(420,820,c=>{const n=9+k*2;for(let i=0;i<n;i++){const x=R(70,350),l=R(260,790),b=R(-120,120),w=R(17,34);taper(c,[x,816],[x-b*.7,816-l*.55],[x+b*.8,816-l],w,3,['#4f8c4c','#7ba64c','#2f6f4f','#a8b858','#3f7d55'][R(5)|0]);taper(c,[x+3,816],[x-b*.7+5,816-l*.55],[x+b*.8,816-l],w*.25,1,'rgba(225,235,150,.55)')}},{passes:[[9,1.4,16],[5,.8,18]],flow:()=>1.5,ink:c=>{c.globalCompositeOperation='destination-out';c.fillStyle=lg(c,0,730,0,816,[[0,'rgba(0,0,0,0)'],[1,'#000']]);c.fillRect(0,730,420,90);c.globalCompositeOperation='source-over'}}));
  for(let k=0;k<3;k++)mips('rock'+k,paint(420,280,c=>{pth(c,['M20 274 C10 170 90 60 190 40 C300 20 400 130 404 274Z','M16 274 C30 120 140 130 190 60 C270 20 390 150 408 274Z','M10 274 C40 200 80 90 220 90 C330 90 380 190 410 274Z'][k],lg(c,40,30,360,274,[[0,'#b9b98c'],[.45,'#6f8370'],[1,'#2f4a48']]));for(let i=0;i<40;i++)el(c,R(70,340),R(120,260),R(8,30),R(5,14),['#8a977a','#4f6a5c','#7fa05c'][R(3)|0])},{passes:[[14,1.6,15],[7,1.1,17]],ink:c=>pth(c,['M20 274 C10 170 90 60 190 40 C300 20 400 130 404 274','M16 274 C30 120 140 130 190 60 C270 20 390 150 408 274','M10 274 C40 200 80 90 220 90 C330 90 380 190 410 274'][k],null,INK,5)}));
  // scatter
  seed(66);ART.tufts=[];for(let i=0;i<210;i++){const Z=-620+R()*2600,X=R(-1300,1500);if(Math.abs(X-40)<190||(Math.abs(X)<560&&Z<330))continue;ART.tufts.push([X,Z,R(4)|0,R(.5,1.15),R(9)])}
  ART.weeds=[];for(let i=0;i<95;i++)ART.weeds.push([R(4400),R(3600),R()>.28?'weed'+(R(5)|0):'rock'+(R(3)|0),R(.45,1.15),R(9)])}
function buildBananaWarm(){mips('banana',ART.banana)}
// ---- turning mascot ----
function buildPak25(){seed(21);const K=2;
  ART.b25=paint(960,1160,c=>{c.translate(480,580);c.scale(K,K);egg(c);c.save();c.clip();
    c.fillStyle=rg(c,-60,-90,10,420,[[0,'#ffe45e'],[.4,'#f9d03a'],[.72,'#e6a52a'],[1,'#b96f22']]);c.fillRect(-260,-260,520,520);
    c.beginPath();c.moveTo(-260,150);c.quadraticCurveTo(0,192,260,150);c.lineTo(260,300);c.lineTo(-260,300);c.closePath();c.fillStyle=lg(c,-190,0,190,0,[[0,'#4c62b4'],[.4,'#2f3f8c'],[1,'#18204f']]);c.fill();
    c.beginPath();c.moveTo(-260,132);c.quadraticCurveTo(0,176,260,132);P(c,null,'#6a3d22',27);c.beginPath();c.moveTo(-260,127);c.quadraticCurveTo(0,171,260,127);P(c,null,'#9a6236',8);
    c.fillStyle=rg(c,215,60,20,210,[[0,'rgba(110,40,40,.5)'],[1,'rgba(120,50,30,0)']]);c.fillRect(0,-260,260,520);c.fillStyle=lg(c,0,-150,0,-85,[[0,'rgba(120,50,20,.6)'],[1,'rgba(130,60,20,0)']]);c.fillRect(-260,-190,520,110);c.restore()},{passes:[[15,1.7,11],[8,1.2,13],[4,.5,16]],flow:(x)=>.9+Math.sin(x*.01)*.4,ink:c=>{c.translate(480,580);c.scale(K,K);egg(c);P(c,null,INK,6);c.beginPath();c.moveTo(-186,121);c.quadraticCurveTo(0,163,186,121);P(c,null,INK,3);c.beginPath();c.moveTo(-172,150);c.quadraticCurveTo(0,190,172,150);P(c,null,INK,3)}});
  ART.pock=paint(320,260,c=>{c.scale(K,K);c.translate(-5,-5);el(c,98,38,29,29,'#f2b632');el(c,98,38,21,21,'#d8921f');pth(c,POCK,lg(c,34,36,140,126,[[0,'#f0624f'],[1,'#b73329']]))},{passes:[[10,1.5,12],[5,1,14]],ink:c=>{c.scale(K,K);c.translate(-5,-5);pth(c,POCK,null,INK,4.5);c.setLineDash([8,7]);pth(c,'M45 52 Q86 59 125 50 L123 96 Q120 114 102 114 L66 115 Q48 113 47 96Z',null,'#ffd9b0',2.6);c.setLineDash([]);c.beginPath();c.arc(98,38,30,Math.PI*1.02,-.05);P(c,null,INK,4);c.fillStyle='#8a5510';c.font='800 22px Baloo';c.textAlign='center';c.fillText('Rp',98,34)}});
  ART.dome=paint(960,640,c=>{c.translate(480,400);c.scale(K,K);pth(c,'M-170 8 C-176 -118 -92 -164 0 -164 C92 -164 176 -118 170 8 Q0 50 -170 8Z',rg(c,-70,-110,10,300,[[0,'#6079d2'],[.4,'#33479c'],[1,'#161d50']]))},{passes:[[14,1.7,10],[7,1.2,12],[4,.4,14]],flow:(x)=>1.5-(x-480)*.002,ink:c=>{c.translate(480,400);c.scale(K,K);pth(c,'M-170 8 C-176 -118 -92 -164 0 -164 C92 -164 176 -118 170 8 Q0 50 -170 8Z',null,INK,6)}})}
function pak25(c,p){const psi=cl(p.psi||0,-.62,.62),pit=p.pit||0;c.save();c.translate(p.x,p.y);c.scale(p.s,p.s);
  const S=Math.sin(psi);
  if(p.legs)for(const s of[S>0?1:-1,S>0?-1:1]){const lx=s*72*Math.cos(psi),kx=S*30;pth(c,`M${lx} 205 Q${lx+s*8} 260 ${lx} 312`,null,INK,45);pth(c,`M${lx} 205 Q${lx+s*8} 260 ${lx} 312`,null,'#2c3a82',34);pth(c,`M${lx-9} 215 Q${lx+s*8-9} 260 ${lx-9} 305`,null,'rgba(140,165,235,.5)',6);
    pth(c,`M${lx-46+Math.min(kx,0)} 338 q-6 -44 40 -46 q${34+kx} 0 ${50+Math.abs(kx)} 24 q22 10 20 26 q-54 12 ${-110-Math.abs(kx)} -4Z`,'#e85a48',INK,6);pth(c,`M${lx-46+Math.min(kx,0)} 338 q56 16 ${110+Math.abs(kx)} 4`,null,'#ffe6cf',9)}
  c.rotate(p.tilt||0);const q=p.sq||0;c.translate(0,240);c.scale(1+q*.6,1-q);c.translate(0,-240);
  const A=(h,s)=>{const sx=184*Math.sin(s*1.42+psi),a=arm(c,sx,40,h.x,h.y,h.b===undefined?-s*40:h.b);hand(c,h.x,h.y,h.a===undefined?a:h.a,h.p||'rest',h.f||-s)},far=S>.12?1:S<-.12?-1:0;
  if(far==1&&p.L)A(p.L,1);if(far==-1&&p.R)A(p.R,-1);
  c.drawImage(ART.b25,-240,-290,480,580);
  // moving light: rim and sheen react to the turn
  c.save();egg(c,-3);c.clip();c.globalCompositeOperation='screen';egg(c,-5);c.strokeStyle=lg(c,-205,-90,-60+S*60,60,[[0,'rgba(255,238,165,.95)'],[1,'rgba(255,240,170,0)']]);c.lineWidth=26-S*16;c.stroke();el(c,-92-S*70,-30,46,120,rg(c,-92-S*70,-30,4,110,[[0,'rgba(255,250,200,.42)'],[1,'rgba(255,250,200,0)']]),null,0,.12);c.restore();
  // place a feature on the egg surface and turn it
  const on=(x0,y0,dz,fn)=>{const yn=y0/240,Ry=192*(1+.09*yn)*Math.sqrt(Math.max(.08,1-yn*yn)),t0=Math.asin(cl(x0/Ry,-.98,.98)),th=t0+psi,X=(Ry+dz)*Math.sin(th),sx=Math.cos(th)/Math.cos(t0);if(Math.cos(th)<.06)return;c.save();c.translate(X,pit*(34+dz*.5));c.scale(Math.max(sx,.12),1);c.translate(-x0,0);fn(sx);c.restore()};
  for(const s of[-1,1])on(s*108,-14,0,()=>el(c,s*108,-14,27,17,rg(c,s*108,-14,2,27,[[0,'rgba(244,120,90,.75)'],[1,'rgba(244,120,90,0)']])));
  on(86,80,6,()=>{c.save();c.globalAlpha=.3;pth(c,'M42 46 Q92 56 146 46 L142 106 Q138 134 110 134 L72 136 Q46 134 44 106Z','#6b2a10');c.restore();c.drawImage(ART.pock,5,5,160,130)});
  on(0,151,6,()=>{rr(c,-21,136,42,30,6,'#f4c548',INK,3.5);rr(c,-11,144,22,14,3,'#6a3d22')});on(0,205,0,()=>pth(c,'M0 180 Q3 210 0 234',null,'rgba(12,14,40,.7)',3));
  const lx=(p.look||[0,0])[0],ly=(p.look||[0,0])[1],bl=p.blink||0,br=p.brow||0,m=p.mouth||0;
  for(const s of S>0?[1,-1]:[-1,1])on(s*60,-80,2,()=>{const x=s*60,y=-80,wk=(s==1&&p.wink)?1:bl;
    if(wk<=.75){c.save();el(c,x+4,y+7,47,55*(1-.9*wk),'rgba(120,55,15,.3)');el(c,x,y,46,55*(1-.9*wk)+2,INK);c.beginPath();c.ellipse(x,y,41,50*(1-.94*wk)+.5,0,0,TAU);c.fillStyle='#fffaf0';c.fill();c.clip();c.fillStyle='rgba(120,90,120,.25)';c.fillRect(x-50,y-56,100,26);
      const px=x+lx*15-s*5,py=y+ly*18+4;el(c,px,py,25,30,'#5a2f1a');el(c,px,py+6,18,20,'#8d5426');el(c,px,py,15,18,'#160d10');el(c,px-8-S*6,py-12,8,9,'#fff');el(c,px+8,py+11,4,4,'rgba(255,255,255,.8)');c.restore()}
    else pth(c,`M${x-40} ${y+2} q40 ${s==1&&p.wink?-26:16} 80 0`,null,INK,9)});
  on(0,40,4,()=>{const mh=8+m*46,mw=40+m*6-(p.round||0)*14;c.save();c.beginPath();c.moveTo(-mw,24);c.quadraticCurveTo(0,34,mw,24);c.quadraticCurveTo(mw*.8,26+mh*1.25,0,28+mh*1.25);c.quadraticCurveTo(-mw*.8,26+mh*1.25,-mw,24);c.closePath();c.fillStyle='#5a1420';c.fill();c.save();c.clip();el(c,-S*8,38+mh*1.15,28,18,'#ee7d78');rr(c,-30,18,60,15,5,'#fff8ea');c.restore();P(c,null,INK,5);c.restore()});
  const mu=m*5,M=`M0 -10 C22 -26 60 -22 78 ${2-mu} C90 ${14-mu} 104 ${6-mu} 108 ${-8-mu} C112 ${18-mu} 88 ${36-mu} 62 30 C38 30 14 24 0 10Z`;
  for(const s of S>0?[1,-1]:[-1,1])on(0,6,12,()=>{const e=Math.cos(s*.5+psi)/Math.cos(.5);c.scale(s*cl(e,.4,1.25)/Math.max(Math.cos(psi),.5),1);c.translate(0,-mu*.4);c.save();c.translate(3,12);pth(c,M,'rgba(110,45,10,.32)');c.restore();pth(c,M,lg(c,0,-20,0,34,[[0,'#8a5430'],[1,'#4d2816']]),INK,4.5);for(let i=0;i<5;i++)pth(c,`M${8+i*13} ${-8-i} q14 12 26 ${18-i*1.5}`,null,i%2?'rgba(210,150,95,.55)':'rgba(50,22,12,.5)',2.6)});
  on(0,-34,30,()=>{el(c,5,-24,30,25,'rgba(110,45,10,.28)');el(c,0,-34,31,27,rg(c,-8-S*14,-42,2,40,[[0,'#ffd08a'],[.4,'#f0a04a'],[1,'#c26a2c']]),INK,5);el(c,-9-S*12,-44,8,5,'rgba(255,255,255,.85)')});
  // cap: dome, wrapped seams and logo, brim swinging forward
  c.save();c.translate(S*7,-206+(p.cap||0)+pit*22);c.rotate((p.capr||0)-.02+S*.05);c.scale(.93,.9);
  const by=pit*14;c.save();c.globalAlpha=.28;pth(c,`M-160 22 Q${S*60} 70 160 22 Q170 ${88+by} ${S*70} ${92+by} Q-170 ${88+by} -160 22Z`,'#5a2508');c.restore();
  c.drawImage(ART.dome,-240,-200,480,320);el(c,S*-4,-166,17,12,'#e0483a',INK,4.5);
  for(const a of[-1.15,-.4,.4,1.15]){const x=170*Math.sin(a+psi*1.05),xc=x*.98;if(Math.cos(a+psi)>.05)pth(c,`M0 -160 C${xc*.75} -150 ${xc} -80 ${x} ${26-Math.abs(x)*.1}`,null,'rgba(18,24,70,.85)',4)}
  {const th=psi*1.05,x=168*Math.sin(th),sx=Math.cos(th);c.save();c.translate(x,-28);c.transform(sx,S*.06,0,1,0,0);c.fillStyle='#ffdc5e';c.strokeStyle=INK;c.lineWidth=9;c.lineJoin='round';c.font='800 92px Baloo';c.textAlign='center';c.strokeText('Rp',3,4);c.strokeText('Rp',0,0);c.fillText('Rp',0,0);c.restore()}
  {const f=S*78;pth(c,`M-168 2 Q${f*.5} 46 168 2 C${182+f*.35} 26 ${150+f*.8} ${64+by} ${f} ${70+by} C${-150+f*.8} ${64+by} ${-182+f*.35} 26 -168 2Z`,lg(c,-160,0,160,40,[[0,'#5068c0'],[.5,'#2a3a82'],[1,'#141c48']]),INK,5.5);pth(c,`M${-140+f*.4} 30 Q${-50+f} ${54+by} ${40+f} ${56+by}`,null,'rgba(170,190,250,.6)',5)}
  pth(c,'M-150 -40 C-146 -100 -110 -134 -72 -146',null,`rgba(200,218,255,${.7-S*.4})`,7);c.restore();
  for(const s of[-1,1])on(s*60,-120,16,()=>{const x=s*60,y=-140-br*16;pth(c,`M${x-38} ${y+(s<0?5:0)} Q${x} ${y-22-br*8} ${x+38} ${y+(s>0?5:0)}`,null,INK,17);pth(c,`M${x-30} ${y-1} Q${x} ${y-20-br*8} ${x+20} ${y-5}`,null,'#6b4128',5)});
  if(far!=-1&&p.R)A(p.R,-1);if(far!=1&&p.L)A(p.L,1);c.restore()}
function pakW(c,X,Y,Z,s,p){const q=P3(X,Y-345*s,Z),phi=Math.atan2(X-CAM.x,Z-CAM.z);dyn(c,q[3],c=>pak25(c,{...p,x:q[0],y:q[1],s:s*q[2],psi:(p.yaw||0)+phi,pit:p.pit===undefined?.12:p.pit}))}
function pakShadow(c,X,Z,s,lift=0){ // sun is low behind-left, so the shadow falls toward the lens
  const f=(x,y)=>P3(X+x*s+(y+lift)*.42,0,Z-(y+lift)*.62),p=[];for(let i=0;i<40;i++){const a=i/40*TAU;p.push(f(192*Math.cos(a),(345-240*Math.sin(a))*s))}c.fillStyle='rgba(38,36,22,.36)';c.beginPath();p.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));c.closePath();for(const e of[-1,1]){const l=[f(e*70-22,170*s),f(e*70+22,170*s),f(e*70+34,-6),f(e*70-34,-6)];l.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));c.closePath()}c.fill('nonzero')}
// ---- catfish on a 3D spine: undulates sideways in depth like the real animal ----
function fish3(c,k,p){const F=ART[k],o=F.o,op=p.open||0,s=p.s,yw=p.yaw||0,cy=Math.cos(yw),sy=Math.sin(yw),ph=p.ph||0,am=(p.amp===undefined?60:p.amp);
  const pt=xl=>{const u=cl(xl/1000,-.12,1.12),l=(xl-600)*s,w=am*s*Math.pow(1-cl(u),1.4)*Math.sin(ph-u*5)+am*.12*s*Math.sin(ph-u*5);return P3(p.X+l*cy-w*sy,p.Y+(p.bob||0)*Math.pow(1-cl(u),1.5)*Math.sin(ph-u*5)*s,p.Z+l*sy+w*cy)};
  const o0=P3(p.X,p.Y,p.Z),A0=pt(100),A1=pt(1000),left=A1[0]<A0[0];c.save();c.translate(o0[0],o0[1]);c.rotate((p.rot||0)*(left?-1:1));c.translate(-o0[0],-o0[1]);
  const at=(xa,xb,fn)=>{const a=pt(xa),b=pt(xb);let q=(b[0]-a[0])/(xb-xa);if(Math.abs(q)<.02)q=.02;const kk=a[2]*s;c.save();c.transform(q,(b[1]-a[1])/(xb-xa),0,kk,a[0],a[1]);c.translate(-xa,0);fn(Math.abs(q)/kk);c.restore()};
  const bar=(x,y,dx,dy,l,w,i)=>{const sw=Math.sin(ph*.8+i*1.3);taper(c,[x,y],[x+dx*l*.5+sw*8,y+dy*l*.3-20],[x+dx*l-Math.abs(dy)*30,y+dy*l+sw*26],w,2,o.bar,3)};
  at(850,1000,()=>{bar(972,-26,.35,-1,150,13,0);
    if(op>.02){const a=op*.72;c.save();c.beginPath();c.moveTo(846,22);c.lineTo(984,-14);c.lineTo(850+Math.cos(a-.2)*136,28+Math.sin(a-.2)*136);c.lineTo(840,70);c.closePath();c.fillStyle='#4a0f1a';c.fill();c.clip();el(c,900,28+op*62,52,18,'#d9606a',null,0,a*.7);c.restore();for(let i=0;i<9;i++){const x=882+i*11;poly(c,[[x,20-i*3.6],[x+9,17-i*3.6],[x+4,32-i*3]],'#fff3d8')}}
    c.save();c.translate(850,28);c.rotate(op*.72);c.drawImage(F.j,-120,-90);if(op>.02)for(let i=0;i<8;i++)poly(c,[[40+i*11,-6-i*3],[49+i*11,-9-i*3],[44+i*11,-22-i*3]],'#fff3d8');taper(c,[112,18],[120,70],[96+Math.sin(ph)*18,130],10,2,o.bar,3);taper(c,[70,44],[70,90],[40+Math.sin(ph+1)*16,140],9,2,o.bar,3);c.restore()});
  const n=cl(Math.ceil(3200/(Math.abs(A1[0]-A0[0])*QS+1)),8,44),sp=F.s,N=Math.floor(sp.width/n),tailFar=A0[3]>A1[3];for(let j=0;j<N;j++){const i=tailFar?j:N-1-j,x=i*n,a=pt(x-F.M),b=pt(x+n-F.M),u=(x-F.M)/1000,B=p.bul?1+p.bul*Math.exp(-Math.pow((u-p.bp)/.09,2)):1,kk=a[2]*s*B,w=Math.min(n+2,sp.width-x);
    c.save();c.transform((b[0]-a[0])/n,(b[1]-a[1])/n,0,kk,a[0],a[1]);c.drawImage(sp,x,0,w,sp.height,0,-F.cy,w,sp.height);c.restore()}
  at(735,860,()=>{c.translate(735,82);c.rotate(.5+Math.sin(ph*.7)*.35);pth(c,'M0 -14 C-60 -10 -130 30 -150 76 C-90 90 -20 60 12 16Z',o.fin,INK,5);for(let i=0;i<5;i++)pth(c,`M-8 ${i*4} L${-120+i*18} ${52+i*7}`,null,'rgba(20,15,15,.4)',3)});
  at(850,1000,()=>{bar(945,6,.1,1,210,14,2);const e=o.eye,ex=872,ey=-50;el(c,ex,ey,24*e,24*e,INK);el(c,ex,ey,19*e,19*e,o.iris);const lk=p.look||[.3,0],z=(p.scare?6:10)*e;el(c,ex+lk[0]*8*e,ey+lk[1]*8*e,z,z,'#140c0c');el(c,ex-5*e+lk[0]*5,ey-6*e,4*e,4*e,'#fff');if(o.angry)pth(c,`M${ex-30} ${ey-34} L${ex+30} ${ey-12}`,null,INK,13);else if(p.scare)pth(c,`M${ex-34} ${ey-40} Q${ex} ${ey-66} ${ex+28} ${ey-52}`,null,INK,8)});
  c.restore()}
