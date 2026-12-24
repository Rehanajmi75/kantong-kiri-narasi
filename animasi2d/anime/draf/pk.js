// ===== Gambar kunci Pak Kantong 2.5D: biopori dan lele di ember. Semua dari kode, tanpa gambar AI. =====
init25=async function(){await init0g();buildWorld();buildPak25();const s0=ART.sky;MIP.sky25=[s0];mips('sky25',s0,3);buildG();
  ART.ember=paint(1400,460,c=>{c.fillStyle=lg(c,0,0,0,460,[[0,'#3f8fd0'],[1,'#22609a']]);c.fillRect(0,0,1400,460);for(const y of[30,64,400]){c.fillStyle='rgba(14,50,96,.55)';c.fillRect(0,y,1400,12);c.fillStyle='rgba(180,225,255,.5)';c.fillRect(0,y-9,1400,8)}for(let i=0;i<60;i++){const x=R(1400);pth(c,`M${x} 0 q${R(-10,10)} 230 0 460`,null,i%2?'rgba(16,60,110,.35)':'rgba(170,220,250,.3)',R(4,12))}},{passes:[[14,1.4,12],[7,1,14]],flow:()=>1.57});return 1};
const lok=(X,Y,Z,PX,PZ,S)=>{const q=P3(PX,-345*S,PZ),p=P3(X,Y,Z),s=S*q[2];return{x:(p[0]-q[0])/s,y:(p[1]-q[1])/s}};
const dw=(c,X,Y,Z,f)=>{const q=P3(X,Y,Z);c.save();c.translate(q[0],q[1]);c.scale(q[2],q[2]);f(c);c.restore()};
function genang(c,X,Z,rx,rz,t,sd){const p=[];seed(sd);const o=[...Array(9)].map(()=>R(.82,1.16));for(let i=0;i<54;i++){const a=i/54*TAU,u=i/6,k=mix(o[(u|0)%9],o[((u|0)+1)%9],ss(u%1,0,1));p.push(P3(X+rx*k*Math.cos(a),0,Z+rz*k*Math.sin(a)))}poly(c,p.map(q=>[q[0],q[1]+7]),'rgba(70,46,30,.6)');const y0=Math.min(...p.map(q=>q[1])),y1=Math.max(...p.map(q=>q[1]));poly(c,p,lg(c,0,y0,0,y1,[[0,'#cfeaf0'],[.5,'#86bfd2'],[1,'#4c8aa4']]),'#33596a',5);c.save();poly(c,p,null);c.clip();for(let i=0;i<5;i++){const q=P3(X+(i-2)*rx*.36,0,Z+Math.sin(i*2.1)*rz*.4),u=(t*.7+i*.27)%1;el(c,q[0],q[1],(14+u*64)*q[2],(5+u*20)*q[2],null,`rgba(255,255,255,${.85*(1-u)})`,4)}c.restore()}
function daunK(c,x,y,r,f){c.save();c.translate(x,y);c.rotate(r);pth(c,'M-34 0 Q-6 -26 34 0 Q-6 24 -34 0Z',f,INK,3.5);pth(c,'M-30 0 L28 0',null,'rgba(60,30,14,.6)',3);c.restore()}
const KP={};
KP.biopori=(c,t)=>{CAM.f=1300;CAM.hz=800;CAM.y=-640;CAM.ap=9;CAM.focus=1240;orbit(10,-60,1290,.06);c.fillStyle='#000';c.fillRect(0,0,W,H);skyG(c,t,0,0);bgG(c,t,-100);
  genang(c,-330,120,240,120,t,3);genang(c,330,-250,190,80,t+1,8);genang(c,-380,-360,170,64,t+2,12);
  const HX=-185,HZ=-210,PX=150,PZ=30,S=1.03;
  // gundukan tanah galian
  {const q=P3(HX-190,0,HZ+40);shade(c,HX-190,HZ+20,120,46,.35);c.save();c.translate(q[0],q[1]);c.scale(q[2],q[2]);pth(c,'M-120 6 C-100 -40 -60 -92 -8 -98 C44 -92 86 -40 118 6 Q0 26 -120 6Z',lg(c,-80,-90,60,20,[[0,'#b97f4c'],[.5,'#8a5733'],[1,'#5a3520']]),INK,6);seed(4);for(let i=0;i<30;i++)el(c,R(-90,90),R(-54,4),R(5,13),R(4,9),['#a86e40','#6e4426','#c99560'][i%3]);c.restore()}
  // mulut lubang
  poly(c,ring3(HX,0,HZ,92,40),'#8a5a36',INK,6);poly(c,ring3(HX,-4,HZ,66,40),'#c9c4b8',INK,5);poly(c,ring3(HX,-4,HZ,48,40),'#1f120c',INK,5);
  pakShadow(c,PX,PZ,S);
  // bor tanah: gagang T, batang, ulir
  const TY=-470,a=P3(HX,TY,HZ),b=P3(HX,-8,HZ),k=a[2],gl=(w,f)=>{poly(c,[[a[0],a[1]],[b[0],b[1]]],null,f,w,0)};gl(25*k,INK);gl(15*k,'#c9d2d8');poly(c,[[a[0]-4*k,a[1]],[b[0]-4*k,b[1]]],null,'#fff',4*k,0);
  c.save();c.beginPath();c.rect(0,0,W,b[1]);c.clip();for(let i=0;i<4;i++){const y=b[1]-(20+i*46)*k,h=26*k;pth(c,`M${b[0]-50*k} ${y+h} Q${b[0]} ${y+h*1.8} ${b[0]+50*k} ${y-h*.2} L${b[0]+50*k} ${y-h*.9} Q${b[0]} ${y+h*.9} ${b[0]-50*k} ${y+h*.2}Z`,i%2?'#8c969e':'#aab4bb',INK,4.5*k);el(c,b[0]+(i%2?22:-20)*k,y+4*k,13*k,8*k,'#8a5733',INK,3)}c.restore();
  const G=[P3(HX-120,TY,HZ),P3(HX+120,TY,HZ)];poly(c,G,null,INK,40*k,0);poly(c,G,null,'#c0392b',27*k,0);poly(c,G.map(q=>[q[0],q[1]-6*k]),null,'#f08a72',6*k,0);
  const r=lok(HX+82,TY,HZ,PX,PZ,S),l=lok(HX+8,TY-4,HZ,PX,PZ,S);
  pakW(c,PX,0,PZ,S,{yaw:-.34,pit:.16,tilt:-.07,mouth:.75,brow:1,look:[-.25,.15],blink:0,legs:1,L:{x:236,y:-40,a:.5,p:'open',b:-46,f:-1},R:{x:r.x,y:r.y,a:-1.57,p:'grip',b:26}});
  // keringat dan cipratan
  for(const[x,y,q]of[[.80,.375,1],[.835,.42,.75]])pth(c,`M${W*x} ${H*y} q${22*q} ${34*q} 0 ${46*q} q${-24*q} ${-10*q} 0 ${-46*q}Z`,'#bfe6f5',INK,4);
  // sampah dapur dan daun di keranjang
  {const X=300,Z=-330;shade(c,X,Z,120,50,.35);cyl(c,ART.bark,X,Z,104,-120,0,{Rb:84,ink:6});poly(c,ring3(X,-120,Z,104,40),'#3a2418',INK,6);const q=P3(X,-122,Z);seed(6);for(let i=0;i<26;i++)daunK(c,q[0]+R(-84,84)*q[2],q[1]+R(-62,8)*q[2],R(-1.4,1.4),['#c9782c','#e0a03a','#8a9a3c','#a8542a','#6f9a3f'][i%5]);el(c,q[0]-34*q[2],q[1]-44*q[2],24*q[2],20*q[2],'#e8892c',INK,4);pth(c,`M${q[0]+30*q[2]} ${q[1]-62*q[2]} q46 -30 62 12 q-26 -12 -52 8Z`,'#f2cf3f',INK,4)}
  foreG(c,t,-100);daunK(c,250,1610,.5,'#c9782c');daunK(c,700,1700,-.4,'#e0a03a')};
function kangkung(c,s,t,sd){seed(sd);for(let i=0;i<7;i++){const x=R(-30,30),l=R(120,210),b=R(-80,80);taper(c,[x*.5,0],[x+b*.3,-l*.6],[x+b,-l],8,5,'#7fb04c',3);for(let j=0;j<3;j++){const u=.5+j*.25;leaf(c,mix(x*.5,x+b,u),-l*u,R(58,88),(j%2?-.5:-2.6)+b*.004+Math.sin(t*1.5+i)*.05,(j%2?1:-1)*.7,20,['#4f9a3f','#76ba4a','#3c7f3a'][(i+j)%3],'#c2e08a')}}}
KP.ember=(c,t)=>{CAM.f=1300;CAM.hz=800;CAM.y=-640;CAM.ap=9;CAM.focus=1230;orbit(0,-60,1290,-.05);skyG(c,t,0,0);bgG(c,t,-100);
  const EX=-150,EZ=-130,RA=190,HT=330,PX=250,PZ=90,S=.98;pakShadow(c,PX,PZ,S);
  pakW(c,PX,0,PZ,S,{yaw:-.2,pit:.1,tilt:.06,mouth:1,brow:1.2,look:[-.55,-.35],blink:0,legs:1,L:{x:238,y:-150,a:.35,p:'open',b:-60,f:-1},R:{x:-214,y:-92,a:-.35,p:'open',b:50}});
  shade(c,EX,EZ,250,110,.42);const T=cyl(c,ART.ember,EX,EZ,RA,-HT,0,{Rb:150,ink:7});
  // jendela tembus: air dan lele di dalam
  {const vw=viewA(EX,EZ),FX=EX+RA*Math.sin(vw),FZ=EZ-RA*Math.cos(vw),q=P3(FX,-HT/2-6,FZ),k=q[2]*.92;c.save();rr(c,q[0]-128*k,q[1]-92*k,256*k,214*k,40*k,'#17556e',INK,7);c.clip();c.fillStyle=lg(c,0,q[1]-92*k,0,q[1]+122*k,[[0,'#8fd6de'],[.35,'#3f9fb4'],[1,'#175a74']]);c.fillRect(q[0]-140*k,q[1]-70*k,280*k,220*k);const z0=FZ-4;CAM.focus=1040;fish3(c,'big',{X:FX-2,Y:-196,Z:z0,s:.2,yaw:.12,ph:2,amp:50});fish3(c,'small',{X:FX+16,Y:-122,Z:z0,s:.19,yaw:3.0,ph:4,amp:50});fish3(c,'big',{X:FX-16,Y:-74,Z:z0,s:.17,yaw:-.1,ph:5.4,amp:50});seed(5);for(let i=0;i<14;i++)el(c,q[0]+R(-116,116)*k,q[1]+R(-60,100)*k,R(4,9),R(4,9),'rgba(255,255,255,.25)','rgba(235,250,255,.8)',2.5);c.restore();rr(c,q[0]-128*k,q[1]-92*k,256*k,214*k,40*k,null,'#dff2fa',8);rr(c,q[0]-134*k,q[1]-98*k,268*k,226*k,46*k,null,INK,5)}
  // tutup ember dan gelas kangkung
  cyl(c,ART.ember,EX,EZ,RA+14,-HT-22,-HT+8,{ink:6});poly(c,ring3(EX,-HT-22,EZ,RA+14,60),'#4f9fdc',INK,7);
  const G=[[-116,40],[-10,92],[108,44],[-66,-78],[62,-82]].sort((p,q)=>q[1]-p[1]);G.forEach(([x,z],i)=>dw(c,EX+x,-HT-22,EZ+z,c=>{el(c,0,2,40,13,'rgba(14,40,80,.55)');pth(c,'M-32 -56 L32 -56 L25 2 Q0 10 -25 2Z','rgba(240,248,250,.92)',INK,5);seed(i+3);for(let j=0;j<16;j++)el(c,R(-22,22),R(-48,-10),6,5,'#33303a');el(c,0,-56,32,9,'#2c2a32',INK,4);c.save();c.translate(0,-58);c.scale(.92,.92);kangkung(c,1,t,i*7+2);c.restore()}));
  // lele melompat
  splash3(c,EX-150,-HT-20,EZ-120,t,t-.3,.62,9);fish3(c,'big',{X:EX+60,Y:-HT-430,Z:EZ-60,s:.38,yaw:.15,ph:1.2,amp:90,rot:-.62,open:.7});
  seed(19);for(let i=0;i<14;i++){const q=P3(EX+R(-190,120),-HT-R(200,560),EZ-60);pth(c,`M${q[0]} ${q[1]} q10 18 0 26 q-14 -6 0 -26Z`,'#c9ecf7',INK,3.5)}
  foreG(c,t,-100)};
