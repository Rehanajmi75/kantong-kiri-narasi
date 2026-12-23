// ===== Adegan sampel cerita pentol, gaya anime lukis dari kode =====
let LAMPU={}; 
const AW_SIANG=['#8fa6cf','#b4c3e0','#dfe3ee','#fdf6ea','#fffdf8'],AW_SORE=['#8a6f9c','#c98a94','#f0a985','#fcd29a','#fff0c8'];
function lapSekolah(){seed(411);
  LX.langit=langit([[0,'#2f86cf'],[.35,'#5fb0e0'],[.7,'#a9dbe8'],[1,'#e9f3dc']],0,5);mips('langit',LX.langit,3);
  mips('awan1',awan(760,560,gumpal(380,430,640,430,22,17),AW_SIANG),3);mips('awan2',awan(560,300,gumpal(280,230,480,210,16,29),AW_SIANG),3);
  // bukit dan pohon jauh
  {const g=cv(1800,420),c=g.getContext('2d');seed(8);c.fillStyle=lg(c,0,60,0,420,[[0,'#8fc0cf'],[1,'#bfe0d2']]);c.beginPath();c.moveTo(0,260);for(let x=0;x<=1800;x+=30)c.lineTo(x,190+Math.sin(x*.004+1)*60+dr3(x*.01,3)*70);c.lineTo(1800,420);c.lineTo(0,420);c.fill();const b=[];for(let i=0;i<60;i++)b.push([i*31+R(-10,10),350+R(-34,26),R(34,64)]);rimbun(c,b,HIJAUJ,11,.7);basah(c,1800,420,.05);mips('jauh',g,3)}
  // gedung SD: atap genteng, dinding krem, kusen biru, tiang bendera terpisah
  {const g=cv(1500,640),c=g.getContext('2d');seed(77);const X0=60,X1=1440;
    c.fillStyle=lg(c,0,230,0,620,[[0,'#d9cbb0'],[.18,'#f7ecd0'],[1,'#efdcb4']]);c.fillRect(X0+40,220,X1-X0-80,400);kuas(c,X0+60,250,X1-60,600,['#fff8e2','#e4cfa4','#f3dfb8','#d9c6a6'],340,120,16,0,.35);
    c.fillStyle='#8fa9a2';c.fillRect(X0+40,520,X1-X0-80,100);kuas(c,X0+50,530,X1-50,612,['#7d9a94','#a6bdb0','#6f8d8c'],120,120,14,0,.4);
    c.fillStyle='rgba(74,60,104,.34)';c.fillRect(X0+40,220,X1-X0-80,62);
    for(let i=0;i<6;i++){const x=150+i*212;if(i==2){c.fillStyle='#5f7f97';c.fillRect(x,310,104,310);c.fillStyle='#486a86';c.fillRect(x+8,318,42,296);c.fillRect(x+54,318,42,296);c.strokeStyle='#35506a';c.lineWidth=3;c.strokeRect(x,310,104,310);el(c,x+46,470,4,4,'#e6d28a');continue}
      c.fillStyle='#f7f2e4';c.fillRect(x-8,322,146,146);for(let k=0;k<3;k++){const xx=x+k*44;c.fillStyle=lg(c,xx,330,xx+40,460,[[0,'#3e5f78'],[.5,'#6d9db0'],[1,'#a9d0cf']]);c.fillRect(xx,330,40,130);c.fillStyle='rgba(255,255,255,.35)';poly(c,[[xx+4,452],[xx+26,334],[xx+36,334],[xx+14,452]],'rgba(255,255,255,.28)');c.strokeStyle='#4f7a93';c.lineWidth=4;c.strokeRect(xx,330,40,130);c.beginPath();c.moveTo(xx,392);c.lineTo(xx+40,392);c.stroke()}c.fillStyle='rgba(80,60,90,.25)';c.fillRect(x-8,468,146,9)}
    for(let i=0;i<7;i++){const x=112+i*212;c.fillStyle='#fbf3dc';c.fillRect(x,232,17,388);c.fillStyle='rgba(110,86,120,.35)';c.fillRect(x+11,232,6,388)}
    genteng(c,[[150,40],[1350,40],[1480,236],[20,236]],['#9c4230','#bd5a3a','#d67a4c','#eba06a'],13);kuas(c,150,40,1350,220,['#6b3f3c','#ffd0a0','#7a8f5a'],50,90,9,.0,.2);
    c.fillStyle='#8a3d2f';c.fillRect(140,30,1220,14);c.fillStyle='#f2e6cc';c.fillRect(20,236,1460,11);c.fillStyle='rgba(60,40,70,.4)';c.fillRect(20,247,1460,5);basah(c,1500,640,.055);mips('sd',g,4)}
  // pagar tembok putih-merah dengan rumput
  {const g=cv(1500,330),c=g.getContext('2d');seed(13);c.fillStyle='#f4ead2';c.fillRect(0,70,1500,220);kuas(c,0,90,1500,280,['#fff9e8','#dccdb0','#e9dcc0','#cfc2b4'],420,130,16,0,.35);c.fillStyle='#c9553f';c.fillRect(0,214,1500,76);kuas(c,0,222,1500,284,['#b5473a','#db7558','#a5403a'],130,120,14,0,.4);
    c.fillStyle='#fff8e6';c.fillRect(0,56,1500,20);c.fillStyle='rgba(90,70,110,.35)';c.fillRect(0,76,1500,8);for(let i=0;i<8;i++){const x=40+i*200;c.fillStyle='#fbf1da';c.fillRect(x,36,40,254);c.fillStyle='#c9553f';c.fillRect(x,214,40,76);c.fillStyle='#d9694e';c.fillRect(x-5,26,50,14);c.fillStyle='rgba(90,70,110,.28)';c.fillRect(x+29,40,11,250)}
    basah(c,1500,330,.07);rumput(c,0,1500,296,46,['#3f7a45','#6fa64a','#a7c95c','#2f6242'],900);const b=[];for(let i=0;i<26;i++)b.push([R(1500),280+R(-8,14),R(12,30)]);rimbun(c,b,HIJAU,7,.8);for(let i=0;i<70;i++){const x=R(1500),y=268+R(-26,16);for(let k=0;k<4;k++)el(c,x+Math.cos(k*1.57)*3.4,y+Math.sin(k*1.57)*3.4,3,3,['#fff6e0','#f7b7a0','#ffe07a'][i%3]);el(c,x,y,1.8,1.8,'#e0913a')}mips('pagar',g,4)}
  // pohon besar
  {const g=cv(1300,1500),c=g.getContext('2d');seed(31);const bt=(p,w0,w1,f)=>{for(let i=0;i<40;i++){const u=i/39,q=u*(p.length-1),j=Math.min(p.length-2,q|0),v=q-j;el(c,mix(p[j][0],p[j+1][0],v),mix(p[j][1],p[j+1][1],v),mix(w0,w1,u),mix(w0,w1,u)*1.3,f)}};
    bt([[880,1490],[870,1200],[840,980],[800,760]],76,44,'#5d4a42');bt([[850,1000],[640,800],[470,660]],40,20,'#5d4a42');bt([[850,960],[1010,760],[1120,600]],38,18,'#544038');
    for(const s of[-1,1]){c.fillStyle='#5d4a42';c.beginPath();c.moveTo(880+s*40,1380);c.quadraticCurveTo(880+s*80,1470,880+s*150,1494);c.lineTo(880,1494);c.fill()}
    c.save();c.globalCompositeOperation='source-atop';kuas(c,760,600,980,1490,['#7d675a','#40322f','#96806c','#6a5a48'],340,120,9,1.5,.5);kuas(c,790,700,860,1490,['#c9ac84','#b39a72'],90,90,8,1.52,.5);c.restore();
    const b=[];for(let i=0;i<104;i++){const a=R(TAU),r=Math.sqrt(R());b.push([640+Math.cos(a)*r*560,440+Math.sin(a)*r*350,R(62,118),0,(-Math.sin(a)*r)*.16-.02])}b.sort((p,q)=>q[1]-p[1]+(q[4]-p[4]));rimbun(c,b,HIJAU,11,.95);basah(c,1300,1500,.05);rumput(c,700,1080,1494,60,['#3f7a45','#6fa64a','#a7c95c'],150);mips('pohon',g,4)}
  // dahan depan (kabur)
  {const g=cv(900,560),c=g.getContext('2d');seed(66);c.strokeStyle='#4a3a34';c.lineWidth=15;c.lineCap='round';c.beginPath();c.moveTo(900,40);c.quadraticCurveTo(560,70,230,240);c.stroke();const b=[];for(let i=0;i<20;i++){const u=i/19;b.push([mix(880,190,u)+R(-40,40),mix(60,250,u*u)+R(-40,80),R(46,86)])}rimbun(c,b,['#17403a','#245a44','#3f8048','#6ea64c','#a8c95a'],22,.55);mips('dahan',g,5)}
  tile('jalan',ubinTanah(['#d9bf8e','#ecd4a2','#f6e4b8','#cfb181','#e2c792'],3,{teduh:'#8b7a96',pekat:.55}),1.0)}
// ---- benda cerita (digambar tiap frame)
function cup(c,x,y,s,isi=1,ro=0){c.save();c.translate(x,y);c.rotate(ro);c.scale(s,s);
  if(isi){const P=[[-13,-34,-.28],[1,-40,-.03],[14,-33,.25]];for(const[a,b,r]of P){c.save();c.translate(a,b+6);c.rotate(r);c.fillStyle='#d9b27a';c.strokeStyle='#6a4526';c.lineWidth=1.4;c.beginPath();c.rect(-1.6,-46,3.2,56);c.fill();c.stroke();for(const y of[-30,-10]){el(c,0,y,11,10.4,rg(c,-4,y-4,1,15,[[0,'#e2b48c'],[.55,'#bf8560'],[1,'#8d5a42']]),'#5b3324',1.8);el(c,-3.6,y-4,3,2.1,'rgba(255,246,226,.85)')}c.restore()}
    c.fillStyle='#b8402c';c.beginPath();c.moveTo(-21,-26);c.quadraticCurveTo(-12,-37,-3,-29);c.quadraticCurveTo(6,-38,21,-26);c.closePath();c.fill()}
  const p=new Path2D('M-23 -27 L23 -27 L16 30 Q0 35 -16 30 Z');cel(c,p,'#fbf2dd','#d9c7b0','#6b4a35',2,8);c.save();c.clip(p);c.fillStyle='#d4553c';c.fillRect(-30,-8,60,20);c.fillStyle='rgba(120,40,40,.35)';c.fillRect(8,-8,30,20);c.restore();c.strokeStyle='#6b4a35';c.lineWidth=2;c.stroke(p);el(c,0,-27,23,4.6,null,'#6b4a35',1.8);
  if(isi){c.beginPath();c.ellipse(0,-27,22,4,0,0,Math.PI);c.fillStyle='#fffaf0';c.fill();c.stroke()}else el(c,0,-27,21,3.6,'#b9a690');c.restore()}
function uap(c,x,y,s,t,al=.5,n=5){for(let i=0;i<n;i++){const u=(t*.28+i/n)%1,X=x+Math.sin(u*5+i*1.7+t*.6)*22*s*(0.3+u)+(i-n/2)*13*s,Y=y-u*210*s,r=(16+u*44)*s;c.fillStyle=rg(c,X,Y,0,r,[[0,`rgba(255,252,240,${al*Math.sin(Math.PI*u)})`],[1,'rgba(255,252,240,0)']]);c.fillRect(X-r,Y-r,2*r,2*r)}}
// segi empat dunia
const q4=(c,p,f,s,lw)=>{const d=p.map(v=>P3(...v).slice(0,2));poly(c,d,f,s,lw)};
const GR={x0:-345,x1:96,z0:0,z1:170,top:-292,bw:-78,atap:-700};
let PANEL=null,KANVAS=null;
function buatGerobak(){seed(202);{const g=cv(1100,520),c=g.getContext('2d');c.fillStyle='#3f8f86';c.fillRect(0,0,1100,520);for(let i=0;i<6;i++){c.fillStyle=['#3f8f86','#46988c','#3a877f'][i%3];c.fillRect(0,i*87,1100,87);c.strokeStyle='rgba(18,58,60,.55)';c.lineWidth=3;c.beginPath();c.moveTo(0,i*87);c.lineTo(1100,i*87);c.stroke()}
    kuas(c,0,0,1100,520,['#5cb0a0','#2f7470','#6dbca6','#357f78'],420,170,12,0,.32);c.strokeStyle='#f4e7c4';c.lineWidth=8;c.strokeRect(34,34,1032,452);
    c.textAlign='center';c.lineJoin='round';c.font='800 230px Baloo';c.strokeStyle='#7a2c22';c.lineWidth=26;c.strokeText('PENTOL',550,246);c.fillStyle='#ffd65a';c.fillText('PENTOL',550,240);c.save();c.globalCompositeOperation='source-atop';c.restore();c.font='800 104px Baloo';c.fillStyle='#fff5dc';c.fillText('Rp5.000',550,390);basah(c,1100,520,.09,.008);PANEL=g}
  {const g=cv(1100,260),c=g.getContext('2d');for(let i=0;i<11;i++){c.fillStyle=i%2?'#fbf0d6':'#e2843f';c.fillRect(i*100,0,100,260)}kuas(c,0,0,1100,260,['#fff','#b8602f','#f6c58a'],160,120,12,1.57,.2);basah(c,1100,260,.09,.01);KANVAS=g}}
function gambarQuad(c,im,a,b,d,n=1){const A=P3(...a),B=P3(...b),Cc=P3(...d);c.save();c.transform((B[0]-A[0])/im.width,(B[1]-A[1])/im.width,(Cc[0]-A[0])/im.height,(Cc[1]-A[1])/im.height,A[0],A[1]);c.drawImage(im,0,0);c.restore()}
function roda(c,X,Z,r,a){const q=P3(X,-r,Z),k=q[2];el(c,q[0]+9*k,q[1],r*k,r*k,'#2b2425','#1c1617',2*k);el(c,q[0],q[1],r*k,r*k,'#4b4144','#1c1617',2.4*k);el(c,q[0],q[1],r*.76*k,r*.76*k,'#8fb3ac','#2b2425',2*k);c.save();c.translate(q[0],q[1]);c.rotate(a);for(let i=0;i<10;i++){c.rotate(TAU/10);c.strokeStyle='#f3ead4';c.lineWidth=3*k;c.beginPath();c.moveTo(0,0);c.lineTo(0,-r*.74*k);c.stroke()}c.restore();el(c,q[0],q[1],r*.16*k,r*.16*k,'#e2a24a','#4a3020',2*k)}
function gerobakBlk(c,t){const G=GR;for(const X of[G.x0+14,G.x1-14])q4(c,[[X-7,G.top,G.z1],[X+7,G.top,G.z1],[X+7,G.atap,G.z1],[X-7,G.atap,G.z1]],'#a5764a','#4a2f20',2.4);
  // sisi bawah kanvas
  q4(c,[[G.x0-34,G.atap,G.z0-60],[G.x1+34,G.atap,G.z0-60],[G.x1+34,G.atap,G.z1+20],[G.x0-34,G.atap,G.z1+20]],'#a8683c')}
function gerobakDpn(c,t,o={}){const G=GR,g='#4a2f20';
  roda(c,G.x0+82,G.z1-20,58,o.putar||0);roda(c,G.x1-82,G.z1-20,58,o.putar||0);
  // meja
  q4(c,[[G.x0-12,G.top,G.z1+6],[G.x1+12,G.top,G.z1+6],[G.x1+12,G.top,G.z0-14],[G.x0-12,G.top,G.z0-14]],'#d9a566',g,2.6);
  for(let i=1;i<5;i++){const z=mix(G.z0,G.z1,i/5),a=P3(G.x0-10,G.top,z),b=P3(G.x1+10,G.top,z);goresan(c,[a,[(a[0]+b[0])/2,a[1]+1],b],2.2,'rgba(120,72,40,.6)')}
  // badan
  if(CAM.x<G.x0)0;q4(c,[[G.x1,G.top+16,G.z0],[G.x1,G.top+16,G.z1],[G.x1,G.bw,G.z1],[G.x1,G.bw,G.z0]],'#2a625f',g,2.6);
  gambarQuad(c,PANEL,[G.x0,G.top+14,G.z0],[G.x1,G.top+14,G.z0],[G.x0,G.bw,G.z0]);q4(c,[[G.x0,G.top+14,G.z0],[G.x1,G.top+14,G.z0],[G.x1,G.bw,G.z0],[G.x0,G.bw,G.z0]],null,g,3.4);
  {const a=P3(G.x0,G.top+14,G.z0),b=P3(G.x1,G.top+44,G.z0);c.fillStyle=lg(c,0,a[1],0,b[1],[[0,'rgba(20,30,60,.45)'],[1,'rgba(20,30,60,0)']]);c.fillRect(a[0],a[1],b[0]-a[0],b[1]-a[1])}
  q4(c,[[G.x0-14,G.top,G.z0-14],[G.x1+14,G.top,G.z0-14],[G.x1+14,G.top+17,G.z0-14],[G.x0-14,G.top+17,G.z0-14]],'#b97a44',g,2.8);
  roda(c,G.x0+70,G.z0-8,62,o.putar||0);roda(c,G.x1-70,G.z0-8,62,o.putar||0)}
function dandang(c,X,Z,t,o={}){const q=P3(X,GR.top,Z);c.save();c.translate(q[0],q[1]);c.scale(q[2],q[2]);const p=new Path2D('M-66 -64 L-60 -6 Q0 12 60 -6 L66 -64 Z');c.fillStyle=lg(c,-66,0,66,0,[[0,'#cfd8da'],[.22,'#f8faf4'],[.45,'#aebcc4'],[.8,'#7f8f9c'],[1,'#a9b7bd']]);c.fill(p);c.strokeStyle='#3f4650';c.lineWidth=2.3;c.stroke(p);el(c,0,-64,66,15,'#dfe6e4','#3f4650',2.3);el(c,0,-63,57,11,'#a8693f');
  seed(5);for(const[x,y]of[[-38,-66],[-14,-69],[12,-69],[37,-66],[-26,-61],[0,-60],[25,-61]])el(c,x,y+Math.sin(t*3+x)*.8,13,10.5,rg(c,x-4,y-5,1,16,[[0,'#ecc7a0'],[.6,'#c48e68'],[1,'#94634a']]),'#5b3324',1.7);
  for(const s of[-1,1]){c.strokeStyle='#3f4650';c.lineWidth=7;c.beginPath();c.arc(s*68,-42,11,-1.4*s+(s<0?Math.PI:0),1.4*s+(s<0?Math.PI:0),s<0);c.stroke();c.strokeStyle='#8c98a2';c.lineWidth=3.4;c.stroke()}c.restore()}
function botol(c,X,Z,f,g){const q=P3(X,GR.top,Z);c.save();c.translate(q[0],q[1]);c.scale(q[2],q[2]);cel(c,new Path2D('M-15 0 L-15 -52 Q-15 -62 -7 -66 L-3 -84 L3 -84 L7 -66 Q15 -62 15 -52 L15 0 Q0 5 -15 0Z'),f,g,'#4a2420',2,7);c.fillStyle='rgba(255,255,255,.45)';c.beginPath();c.roundRect(-10,-52,4.5,38,2);c.fill();c.restore()}
function tumpukCup(c,X,Z,n){const q=P3(X,GR.top,Z);c.save();c.translate(q[0],q[1]);c.scale(q[2]*.86,q[2]*.86);for(let i=0;i<n;i++){const y=-i*9.5,w=mix(16,23,1),p=new Path2D(`M${-w} ${y-46} L${w} ${y-46} L${w-6} ${y} L${-w+6} ${y} Z`);if(i==0||1)cel(c,p,'#fbf2dd','#d6c4b0','#6b4a35',1.7,8)}el(c,0,-(n-1)*9.5-46,23,4.4,'#c9b69c','#6b4a35',1.7);c.restore()}
function atap(c,t){const G=GR,zf=G.z0-60,zb=G.z1+20,k='#5a3420';for(const X of[G.x0+10,G.x1-10])q4(c,[[X-8,G.top,G.z0+6],[X+8,G.top,G.z0+6],[X+8,G.atap,G.z0+6],[X-8,G.atap,G.z0+6]],'#c08a56','#4a2f20',2.6);
  const im=KANVAS,A=P3(G.x0-20,G.atap-90,zb),B=P3(G.x1+20,G.atap-96,zb),Cc=P3(G.x0-38,G.atap,zf),D=P3(G.x1+38,G.atap,zf);const n=11;for(let i=0;i<n;i++){const u=i/n,v=(i+1)/n,p=(a,b,k)=>[mix(a[0],b[0],k),mix(a[1],b[1],k)],a=p(A,B,u),b=p(A,B,v),d=p(Cc,D,v),e=p(Cc,D,u);poly(c,[a,b,d,e],i%2?'#fbf0d6':'#e2843f');}
  poly(c,[A,B,D,Cc].map(v=>[v[0],v[1]]),null,k,3.4);
  // tepi bergelombang, bergoyang
  for(let i=0;i<n;i++){const u=i/n,v=(i+1)/n,x0=mix(Cc[0],D[0],u),x1=mix(Cc[0],D[0],v),s=Math.sin(t*2+i*.7)*2.5,h=58*Cc[2]/1.5+s,p=new Path2D();p.moveTo(x0,Cc[1]);p.lineTo(x1,Cc[1]);p.lineTo(x1,Cc[1]+h*.62);p.quadraticCurveTo((x0+x1)/2+s,Cc[1]+h*1.35,x0,Cc[1]+h*.62);p.closePath();c.fillStyle=i%2?'#f3e4c4':'#cd6f30';c.fill(p);c.strokeStyle=k;c.lineWidth=2.6;c.stroke(p)}
  c.fillStyle=lg(c,0,Cc[1],0,Cc[1]+20,[[0,'rgba(80,30,40,.35)'],[1,'rgba(80,30,40,0)']]);c.fillRect(Cc[0],Cc[1],D[0]-Cc[0],20)}
function pasang(c,gaya,X,Z,s,p){const q=P3(X,0,Z);c.save();c.translate(q[0],q[1]);c.scale(q[2]*s,q[2]*s);const S=orang(c,gaya,p);c.restore();return S}
function bayang(c,X,Z,rx,rz,f='rgba(66,48,92,.38)'){const p=[];for(let i=0;i<40;i++){const a=i/40*TAU;p.push(P3(X+rx*Math.cos(a),0,Z+rz*Math.sin(a)))}poly(c,p,f)}
function bendera(c,x,y,k,t){c.strokeStyle='#e9e4d6';c.lineWidth=7*k;c.lineCap='round';c.beginPath();c.moveTo(x,y+620*k);c.lineTo(x,y);c.stroke();el(c,x,y-4*k,6*k,6*k,'#e8c04a');const n=14,w=150*k,h=96*k,f=u=>Math.sin(u*5-t*4)*11*k*u;for(const[a,b,cl_]of[[0,.5,'#d2382f'],[.5,1,'#fffaf0']]){const p=[];for(let i=0;i<=n;i++)p.push([x+w*i/n,y+8*k+h*a+f(i/n)]);for(let i=n;i>=0;i--)p.push([x+w*i/n,y+8*k+h*b+f(i/n)]);poly(c,p,cl_)}for(let i=0;i<n;i++){const u=i/n,sl=Math.cos(u*5-t*4);poly(c,[[x+w*u,y+8*k+f(u)],[x+w*(u+1/n)+.6,y+8*k+f(u+1/n)],[x+w*(u+1/n)+.6,y+8*k+h+f(u+1/n)],[x+w*u,y+8*k+h+f(u)]],sl>0?`rgba(70,30,80,${sl*.2})`:`rgba(255,240,200,${-sl*.2})`)}}
function caption1(c,ws,y=250){c.save();c.translate(540,y);c.rotate(-.012);c.lineJoin='round';c.font='800 96px Baloo';c.textAlign='left';const parts=ws.map(([w,h])=>[w+' ',h]),tw=parts.reduce((q,[x])=>q+c.measureText(x).width,0)-c.measureText(' ').width;if(tw>940){const f=940/tw;c.scale(f,f)}for(const p of[0,1,2]){let x=-tw/2;for(const[s0,h]of parts){const y=p==0?9:0;if(p<2){c.strokeStyle=p?'#3a221c':'rgba(40,20,20,.4)';c.lineWidth=p?21:25;c.strokeText(s0.trim(),x,y)}else{c.fillStyle=h?'#ffd65a':'#fffaf0';c.fillText(s0.trim(),x,y)}x+=c.measureText(s0).width}}c.restore()}
// ---- adegan 1: jualan di depan SD
function adeganSD(c,t){CAM.f=2400;CAM.hz=880;CAM.y=-440;CAM.ap=0;CAM.focus=1560;orbit(0,120,1560,-.03+Math.sin(t*.4)*.02);
  CAHAYA.x=-.8;CAHAYA.y=-.6;CAHAYA.rim='#ffeec0';
  if(!LX.bg1){}const sh=-CAM.a*1500;
  c.imageSmoothingQuality='high';c.drawImage(MIP.langit[0],-210+sh*.6,-420,1500,1500);c.drawImage(MIP.awan2[0],420+sh*.6+t*2,470,700,375);c.drawImage(MIP.awan1[0],-330+sh*.75+t*4,60,1150,850);
  CAM.ap=4;CAM.focus=1600;spr(c,'jauh',0,0,4200,1.9,.5,.93);
  plane(c,'jalan',700,330,6000);
  // rumput di seberang
  {const y0=P3(0,0,1500)[1],y1=P3(0,0,860)[1];c.fillStyle=lg(c,0,y0,0,y1,[[0,'#9cc860'],[1,'#7fb04c']]);c.fillRect(0,y0-10,W,y1-y0+10)}
  spr(c,'sd',-90,0,1500,1.12,.5,.97);{const b=P3(-560,0,1300);bendera(c,b[0]+250,b[1]-690*b[2],b[2]*1.05,t)}
  spr(c,'pagar',0,0,860,1.0,.5,.9);
  spr(c,'pohon',400,0,760,1.1,.68,.985);
  CAM.ap=0;
  bayang(c,-110,100,300,105);bayang(c,276,26,90,30);
  // daun jatuh dan dahan depan
  seed(3);for(let i=0;i<9;i++){const u=(t*.09+R())%1,x=R(1080)+Math.sin(u*9+i)*46,y=mix(380,1500,u);daunDab(c,x,y,R(8,14),t*1.6+i,['#e9d86a','#a7c95c','#f0a94a'][i%3])}
  gerobakBlk(c,t);
  const ul=.5-.5*Math.cos(t*1.2),hx=206-ul*3,hy=-404+ul*5; // tangan mengulurkan cup
  pasang(c,'bang',-62,235,1.06,{t,yaw:.78,by:.35,tilt:.05,nod:.4,smile:1,talk:LAMPU.talk===undefined?.55:LAMPU.talk,look:[.5,.35],lean:16,tanganL:[-96,-300],poseL:'genggam',sikuL:1,tanganR:[hx-6,hy],sikuR:1,depanR:1,poseR:'genggam',putarR:-.35,atasR:0,bawahR:(c,w,an)=>cup(c,w[0]+30,w[1]-24,1.12,1,.06)});
  gerobakDpn(c,t);dandang(c,-232,80,t);tumpukCup(c,-92,60,9);botol(c,-30,54,'#c63c2c','#8e2a26');botol(c,4,48,'#7a4326','#4f2a1c');
  {const q=P3(-232,GR.top-66,80);uap(c,q[0],q[1],1.5,t,.55,6)}
  atap(c,t);
  pasang(c,'anak',268,40,.76,{t:t+1,yaw:-.95,by:-.7,tilt:-.1,nod:-.5,smile:1,talk:.35,look:[-.4,-.5],sendiL:[[-104,-408],[-108,-484-ul*3]],depanL:1,poseL:'buka',cerminL:1,putarL:.15,tanganR:[58,-150],hadapKaki:-.8});
  CAM.ap=9;spr(c,'dahan',310+Math.sin(t*.8)*6,-800,-560,.5,.62,.5,{rot:Math.sin(t*.9)*.012});CAM.ap=0;
  // cahaya siang
  c.save();c.globalCompositeOperation='soft-light';c.fillStyle=lg(c,0,0,W*.7,H,[[0,'rgba(255,238,180,.55)'],[.55,'rgba(255,240,210,.1)'],[1,'rgba(70,60,140,.35)']]);c.fillRect(0,0,W,H);c.restore();kertas(c,.4)}

// ---------- latar kampung sore
function rumah(c,x,y,w,h,P,sd,o={}){seed(sd);const D=o.d||'#f1dcae',a=h*.52;c.fillStyle=lg(c,0,y-a,0,y,[[0,cw(D,'#7a5a7a',.35)],[.3,D],[1,cw(D,'#c98a6a',.3)]]);c.fillRect(x+w*.09,y-a,w*.82,a);kuas(c,x+w*.11,y-a*.9,x+w*.89,y-6,[cw(D,'#ffffff',.4),cw(D,'#b98a6a',.3)],90,60,12,0,.35);
  for(const u of o.j||[.2,.62]){const X=x+w*u,ww=w*.17,hh=a*.5,Y=y-a*.78;c.fillStyle='#7a4a34';c.fillRect(X-5,Y-5,ww+10,hh+10);c.fillStyle=lg(c,0,Y,0,Y+hh,[[0,'#4a5a72'],[1,'#e8b56c']]);c.fillRect(X,Y,ww,hh);c.fillStyle='#7a4a34';c.fillRect(X+ww/2-2,Y,4,hh);c.fillRect(X,Y+hh/2-2,ww,4)}
  if(o.p){const X=x+w*.44;c.fillStyle='#6a4030';c.fillRect(X,y-a*.82,w*.12,a*.82);c.fillStyle='#8a5a3e';c.fillRect(X+5,y-a*.78,w*.12-10,a*.78)}
  c.fillStyle='rgba(80,50,90,.35)';c.fillRect(x+w*.09,y-a,w*.82,a*.13);genteng(c,[[x+w*.2,y-h],[x+w*.8,y-h],[x+w,y-a*.94],[x,y-a*.94]],P,8);c.fillStyle='#7c3a2c';c.fillRect(x+w*.195,y-h-6,w*.61,9)}
const HSORE=['#2b4a40','#45693f','#7a8f3f','#b8ac48','#ecc85c','#fbe08c'];
function lapKampung(){seed(511);
  LX.sore=langit([[0,'#5f86b8'],[.3,'#a8a8c4'],[.55,'#f0b698'],[.78,'#fcd28c'],[1,'#fff0c0']],0,5,{k:['#fff0d0','#7f8fc0','#f6b48a'],tipis:'#ffdcb0'});mips('sore',LX.sore,3);
  mips('awans1',awan(760,560,gumpal(380,440,660,400,22,57),AW_SORE,[-.75,-.35,.5]),3);mips('awans2',awan(600,300,gumpal(300,230,520,190,16,43),AW_SORE,[-.75,-.35,.5]),3);
  {const g=cv(1900,620),c=g.getContext('2d');seed(9);// gunung, sawah
    c.fillStyle=lg(c,0,40,0,430,[[0,'#7f86b4'],[.6,'#b79db0'],[1,'#eec3a0']]);c.beginPath();c.moveTo(250,430);c.bezierCurveTo(560,380,760,160,900,62);c.quadraticCurveTo(925,74,950,58);c.quadraticCurveTo(975,72,1000,64);c.bezierCurveTo(1140,170,1330,370,1700,430);c.fill();
    c.save();c.globalAlpha=.35;c.strokeStyle='#ffe2b8';c.lineWidth=10;c.lineCap='round';for(const q of[[890,90,740,280],[930,96,850,330],[965,100,960,330]]){c.beginPath();c.moveTo(q[0],q[1]);c.quadraticCurveTo(q[0]-20,(q[1]+q[3])/2,q[2],q[3]);c.stroke()}c.restore();
    c.fillStyle=lg(c,0,400,0,620,[[0,'#d9cf7a'],[1,'#a9b858']]);c.fillRect(0,420,1900,200);for(let i=0;i<9;i++){const y=436+i*i*2.6;kuas(c,0,y,1900,y+10,['#8fa850','#e8dc88','#b9c062','#7a9a4c'],120,90,5+i*.8,0,.6);c.strokeStyle='rgba(110,120,60,.5)';c.lineWidth=2;c.beginPath();c.moveTo(0,y+12);c.lineTo(1900,y+12+R(-6,6));c.stroke()}
    const b=[];for(let i=0;i<54;i++)b.push([i*36+R(-14,14),425+R(-18,8),R(18,38)]);rimbun(c,b,['#6f8a78','#8fa27a','#c2b878','#f0d490'],8,.7);basah(c,1900,620,.05);mips('gunung',g,3)}
  {const g=cv(2300,1000),c=g.getContext('2d');const G=['#8f3b2e','#b8553a','#dc8450','#f6b878'];
    kelapa(c,560,905,1.3,5,['#3f5f4c','#6f8450','#b4a850','#f0cf70']);kelapa(c,1730,905,1.12,8,['#3f5f4c','#6f8450','#b4a850','#f0cf70']);
    seed(4);let b=[];for(let i=0;i<34;i++)b.push([R(2300),850+R(-120,20),R(46,92)]);b.sort((p,q)=>p[1]-q[1]);rimbun(c,b,HSORE,11,.8);
    rumah(c,90,930,560,420,G,3,{p:1});rumah(c,1330,930,620,440,G,6,{d:'#cfe0c0',p:1});
    pisang(c,760,935,1.05,11,['#3f6a44','#7a9444','#bcae4c','#efd070']);pisang(c,1260,940,.95,17,['#3f6a44','#7a9444','#bcae4c','#efd070']);pisang(c,2080,940,1.0,27,['#3f6a44','#7a9444','#bcae4c','#efd070']);
    b=[];for(let i=0;i<36;i++)b.push([R(2300),940+R(-26,16),R(24,48)]);rimbun(c,b,HSORE,9,.85);
    // pagar bambu
    seed(21);for(let x=640;x<1330;x+=26){const h=R(96,120);c.fillStyle=lg(c,x,0,x+13,0,[[0,'#e8c67c'],[.5,'#c09a58'],[1,'#7a5a3c']]);c.beginPath();c.roundRect(x,960-h,13,h,4);c.fill()}for(const y of[880,922]){c.fillStyle='#a57e4a';c.fillRect(632,y,700,9);c.fillStyle='rgba(255,230,160,.5)';c.fillRect(632,y,700,3)}
    basah(c,2300,1000,.05);rumput(c,0,2300,966,46,['#5f7a3f','#a3a04a','#e0c25c','#46643c'],1500);
    // tiang listrik
    c.strokeStyle='#5b4a48';c.lineWidth=17;c.lineCap='butt';c.beginPath();c.moveTo(1130,970);c.lineTo(1124,60);c.stroke();c.strokeStyle='rgba(255,214,150,.6)';c.lineWidth=5;c.beginPath();c.moveTo(1125,970);c.lineTo(1119,60);c.stroke();c.strokeStyle='#5b4a48';c.lineWidth=11;c.beginPath();c.moveTo(1050,110);c.lineTo(1200,110);c.moveTo(1066,156);c.lineTo(1184,156);c.stroke();for(const x of[1056,1090,1158,1194])rr(c,x-5,90,10,18,3,'#e8dcc8');
    mips('kampung',g,4)}
  tile('jalans',ubinTanah(['#c89a70','#dcb080','#f2cc94','#b98a68','#e6bd88'],5,{teduh:'#8a6a8c',pekat:.28}),1.0)}
function bangku(c,X,Z,s=1){const q=P3(X,0,Z);c.save();c.translate(q[0],q[1]);c.scale(q[2]*s,q[2]*s);for(const[a,b]of[[-42,-50],[42,50],[-24,-26],[24,26]]){cel(c,new Path2D(`M${a-7} -178 L${a+7} -178 L${b+7} 0 L${b-7} 0 Z`),Math.abs(a)>30?'#d2473a':'#9a2f30','#8f2a2e','#54161c',2.2,5)}cel(c,new Path2D('M-54 -196 Q-54 -204 -46 -205 L46 -205 Q54 -204 54 -196 L52 -170 Q0 -160 -52 -170 Z'),'#dc5142','#a03234','#54161c',2.4,8);el(c,0,-203,52,8.5,'#ec6a54','#54161c',2.2);c.restore()}
function kucing(c,X,Z,t,f=1){const q=P3(X,0,Z),n=Math.sin(t*1.5)*1.6;c.save();c.translate(q[0],q[1]);c.scale(q[2]*f,q[2]);const g='#5a2f1c',O='#e39a4e',B='#b36a38';
  cel(c,halus([[-62,-6],[-60,-34],[-30,-58-n],[14,-58-n],[52,-36],[62,-8],[30,0],[-30,0]],1,.9),O,B,g,2.3,10);for(const x of[-20,2,24])goresan(c,[[x-4,-57-n+Math.abs(x)*.12],[x+3,-44],[x+2,-32]],6,B);
  goresan(c,[[58,-14],[40,4],[0,6],[-30,-1]],17,g);goresan(c,[[57,-14],[40,3],[0,5],[-28,-1]],13,O);
  cel(c,runcing([[-74,-38,0],[-70,-58,.05],[-56,-46,-.05],[-42,-46,.05],[-28,-58,0],[-26,-36,.25],[-34,-12,.25],[-66,-12,.25]]),O,B,g,2.3,6);for(const s of[-1,1]){goresan(c,[[-50+s*13-6,-28],[-50+s*13,-24.5],[-50+s*13+6,-28]],2.6,g)}el(c,-50,-21,2.6,1.8,'#c4675a');goresan(c,[[-55,-18],[-50,-15.5],[-45,-18]],1.8,g);for(const y of[-44,-40])goresan(c,[[-54,y],[-50,y+1],[-46,y]],3,B);c.restore()}
function adeganSepi(c,t){CAM.f=2400;CAM.hz=850;CAM.y=-360;CAM.ap=0;CAM.focus=1500;orbit(40,60,1400,.05+Math.sin(t*.35)*.02);CAHAYA.x=-.95;CAHAYA.y=-.25;CAHAYA.rim='#ffdc96';const sh=-CAM.a*1500;
  c.imageSmoothingQuality='high';c.drawImage(MIP.sore[0],-210+sh*.6,-520,1500,1500);c.drawImage(MIP.awans1[0],250+sh*.7+t*3,60,1180,870);c.drawImage(MIP.awans2[0],-260+sh*.75+t*4,300,900,450);
  CAM.ap=4;spr(c,'gunung',500,0,5200,2.0,.5,.80);plane(c,'jalans',700,330,6000);
  {const y0=P3(0,0,2600)[1],y1=P3(0,0,1150)[1];c.fillStyle=lg(c,0,y0,0,y1,[[0,'#d8c868'],[1,'#b0a850']]);c.fillRect(0,y0-8,W,y1-y0+8)}
  // kabel melengkung ke luar layar
  spr(c,'kampung',330,0,1150,1.0,.5,.965);{const q=P3(330+(1056-1150),-868,1150);c.strokeStyle='rgba(70,50,64,.85)';c.lineWidth=2.6;for(const[a,b]of[[0,-60],[40,-30],[136,-60],[170,-20]]){const x=q[0]+a*q[2]*.9;c.beginPath();c.moveTo(x,q[1]);c.quadraticCurveTo(x-400,q[1]+110+Math.sin(t+a)*5,-80,q[1]+b-20);c.stroke();c.beginPath();c.moveTo(x,q[1]);c.quadraticCurveTo(x+300,q[1]+90,1160,q[1]+b);c.stroke()}}
  CAM.ap=0;bayang(c,60,150,470,70,'rgba(92,52,92,.42)');bayang(c,290,-30,260,26,'rgba(92,52,92,.42)');bayang(c,-50,-116,90,14,'rgba(92,52,92,.42)');
  seed(3);for(let i=0;i<8;i++){const u=(t*.08+R())%1,x=R(1080)+Math.sin(u*9+i)*46,y=mix(420,1560,u);daunDab(c,x,y,R(8,14),t*1.4+i,['#f0b04a','#d9803a','#e9d86a'][i%3])}
  c.save();const ox=CAM.x;CAM.x=ox+95;CAM.z-=150;gerobakBlk(c,t);gerobakDpn(c,t);dandang(c,-232,80,t);tumpukCup(c,-120,60,12);tumpukCup(c,-72,66,14);tumpukCup(c,-22,60,11);botol(c,26,54,'#c63c2c','#8e2a26');botol(c,58,48,'#7a4326','#4f2a1c');atap(c,t);CAM.x=ox;CAM.z+=150;c.restore();
  const X=92,Z=-40;bangku(c,X,Z,.78);const nf=Math.sin(t*1.1);
  pasang(c,'bang',X-4,Z,1.12,{t,yaw:.62,by:.45,tilt:.1,nod:.6+nf*.15,sedih:1,brow:.1,smile:-.3,blink:LAMPU.blink||0,look:[.5,.45],lean:104,maju:4,duduk:1,hip:[-4,-150],kakiL:[74,-20],kakiR:[124,-20],lututL:-1,lututR:-1,kakiDepan:1,hadapKaki:.9,sendiL:[[88,-206],[97,-272+nf]],depanL:1,poseL:'dagu',cerminL:1,putarL:-.12,sendiR:[[142,-214],[158,-176]],poseR:'santai'});
  kucing(c,-70,-130,t);
  c.save();c.globalCompositeOperation='soft-light';c.fillStyle=lg(c,0,H*.25,W,H*.8,[[0,'rgba(255,200,110,.62)'],[.5,'rgba(255,190,130,.22)'],[1,'rgba(80,50,130,.38)']]);c.fillRect(0,0,W,H);c.restore();c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,40,700,20,900,[[0,'rgba(255,190,100,.42)'],[1,'rgba(255,170,90,0)']]);c.fillRect(0,0,W,H);c.restore();kertas(c,.4)}

// ---------- teras rumah pagi: baca brosur
let BROSUR=null;
function lapTeras(){seed(611);LX.langit=langit([[0,'#3b93d2'],[.4,'#7cc3e6'],[.75,'#c4e8ea'],[1,'#f4f5dc']],0,5);mips('langit',LX.langit,3);mips('awan3',awan(760,560,gumpal(380,430,660,410,22,83),AW_SIANG),3);
  {const g=cv(1500,420),c=g.getContext('2d');seed(8);c.fillStyle=lg(c,0,40,0,420,[[0,'#8fb8d0'],[1,'#c4e2d6']]);c.beginPath();c.moveTo(0,300);c.bezierCurveTo(300,280,480,120,640,40);c.quadraticCurveTo(680,56,720,44);c.bezierCurveTo(860,140,1040,270,1500,300);c.lineTo(1500,420);c.lineTo(0,420);c.fill();c.fillStyle=lg(c,0,310,0,420,[[0,'#a9d078'],[1,'#8cc05a']]);c.fillRect(0,316,1500,104);for(let i=0;i<7;i++)kuas(c,0,322+i*i*2,1500,330+i*i*2.2,['#c8de84','#7db052','#e4ec9c'],90,110,4+i*.7,0,.6);const b=[];for(let i=0;i<44;i++)b.push([i*35,318+R(-16,8),R(16,34)]);rimbun(c,b,HIJAUJ,8,.7);basah(c,1500,420,.05);mips('gunungs',g,3)}
  {const g=cv(1500,1050),c=g.getContext('2d');let b=[];seed(14);for(let i=0;i<26;i++)b.push([R(1500),900+R(-90,10),R(50,90)]);b.sort((p,q)=>p[1]-q[1]);rimbun(c,b,HIJAU,11,.85);pisang(c,560,960,1.5,41);pisang(c,1010,960,1.7,47);pisang(c,1330,960,1.3,53);seed(15);b=[];for(let i=0;i<24;i++)b.push([R(1500),970+R(-20,20),R(26,52)]);rimbun(c,b,HIJAU,9,.85);
    c.fillStyle='#8fc25a';c.fillRect(0,985,1500,65);rumput(c,0,1500,1000,46,['#3f7a45','#6fa64a','#b4d060'],1100);for(let i=0;i<60;i++){const x=R(1500),y=965+R(-30,24);for(let k=0;k<5;k++)el(c,x+Math.cos(k*1.26)*5,y+Math.sin(k*1.26)*5,4.4,4.4,['#ff8f7a','#fff2d8','#ffd257'][i%3]);el(c,x,y,2.6,2.6,'#b85a2a')}basah(c,1500,1050,.05);mips('kebun',g,4)}
  {const g=cv(900,1500),c=g.getContext('2d');seed(16);c.fillStyle=lg(c,0,0,900,0,[[0,'#a9c9ae'],[1,'#cfe2bd']]);c.fillRect(0,0,900,1500);kuas(c,0,0,900,1500,['#e2efcd','#9abf9f','#c1d9b6','#b2cfae'],900,150,22,1.5,.3);c.fillStyle='#7c5a40';c.fillRect(0,1130,900,370);for(let i=0;i<9;i++){c.fillStyle=['#8a6446','#7c583e','#946c4c'][i%3];c.fillRect(i*100,1138,98,362)}kuas(c,0,1140,900,1500,['#a57c58','#6a4a36'],260,130,9,1.57,.35);c.fillStyle='#a57c58';c.fillRect(0,1120,900,20);
    // jendela kayu terbuka
    const X=250,Y=420,w=360,h=480;c.fillStyle='#6a4630';c.fillRect(X-22,Y-22,w+44,h+44);c.fillStyle=lg(c,0,Y,0,Y+h,[[0,'#35525c'],[1,'#5d7f7c']]);c.fillRect(X,Y,w,h);c.fillStyle='rgba(255,240,200,.16)';poly(c,[[X,Y+h],[X+200,Y],[X+280,Y],[X+80,Y+h]],'rgba(255,240,200,.18)');
    pth(c,`M${X} ${Y} L${X+150} ${Y} Q${X+120} ${Y+240} ${X+24} ${Y+h} L${X} ${Y+h}Z`,lg(c,X,0,X+150,0,[[0,'#f6e3c0'],[.5,'#fff6e0'],[1,'#e2c79c']]));for(let i=0;i<4;i++)goresan(c,[[X+20+i*34,Y+6],[X+24+i*24,Y+220],[X+6+i*8,Y+h-10]],4,'rgba(170,130,90,.4)');
    for(const s of[0,1]){const x=s?X+w+22:X-22-120;c.fillStyle='#4f8a86';c.fillRect(x,Y-16,120,h+32);kuas(c,x,Y-10,x+120,Y+h+10,['#6aa69c','#3f746f'],80,90,9,1.57,.4);for(let i=0;i<13;i++){c.fillStyle='rgba(24,56,58,.45)';c.fillRect(x+14,Y+12+i*36,92,7);c.fillStyle='rgba(220,250,230,.3)';c.fillRect(x+14,Y+19+i*36,92,3)}c.strokeStyle='#2f5a58';c.lineWidth=4;c.strokeRect(x,Y-16,120,h+32)}
    c.fillStyle='#8a6446';c.fillRect(X-40,Y+h+18,w+80,22);c.fillStyle='rgba(60,40,80,.3)';c.fillRect(X-30,Y+h+40,w+60,14);const im=cv(900,1500),m=im.getContext('2d');rimbun(m,[[120,120,150,0,0],[330,60,150,0,0],[20,330,110,0,0],[560,40,120,0,0]],['#fff','#fff'],16,.55);m.globalCompositeOperation='source-in';m.fillStyle='#4a4a86';m.fillRect(0,0,900,1500);c.globalAlpha=.2;c.drawImage(im,0,0);c.globalAlpha=1;basah(c,900,1500,.06);mips('dinding',g,4)}
  {const g=cv(560,780),c=g.getContext('2d');c.fillStyle='#fff6e0';c.fillRect(0,0,560,780);c.fillStyle='#d2492f';c.fillRect(0,0,560,150);c.textAlign='center';c.fillStyle='#ffe07a';c.font='800 74px Baloo';c.fillText('WARALABA',280,72);c.fillStyle='#fffaf0';c.font='800 62px Baloo';c.fillText('PENTOL',280,130);
    const H0=[70,120,185,270];H0.forEach((h,i)=>{const x=72+i*112;c.fillStyle=['#f3b04a','#ee9640','#e77a38','#d9532f'][i];c.fillRect(x,480-h,76,h);c.fillStyle='rgba(255,255,255,.3)';c.fillRect(x,480-h,14,h)});c.fillStyle='#5b3a2c';c.fillRect(48,480,464,7);c.strokeStyle='#2f8a5c';c.lineWidth=15;c.lineCap=c.lineJoin='round';c.beginPath();c.moveTo(70,370);c.lineTo(210,320);c.lineTo(320,262);c.lineTo(446,176);c.stroke();poly(c,[[478,156],[462,214],[420,166]],'#2f8a5c');
    c.fillStyle='#b23a26';c.font='800 170px Baloo';c.fillText('300',280,640);c.font='800 66px Baloo';c.fillStyle='#4a2f26';c.fillText('cup / hari*',280,704);c.font='800 34px Baloo';c.fillStyle='#8a6a58';c.fillText('*angka proyeksi',280,752);basah(c,560,780,.05,.01);BROSUR=g}}
function gelasTeh(c,X,Y,Z,t){const q=P3(X,Y,Z);c.save();c.translate(q[0],q[1]);c.scale(q[2],q[2]);const p=new Path2D('M-23 -84 L-17 0 Q0 6 17 0 L23 -84Z');c.fillStyle='rgba(226,244,240,.55)';c.fill(p);c.save();c.clip(p);c.fillStyle=lg(c,0,-66,0,4,[[0,'#d98a3a'],[.6,'#b05a22'],[1,'#8a3f1c']]);c.fillRect(-30,-64+Math.sin(t*2)*.6,60,80);for(const[x,y,a]of[[-8,-58,.3],[8,-52,-.4],[-2,-40,.9]]){c.save();c.translate(x,y+Math.sin(t*1.6+x)*1.2);c.rotate(a);c.fillStyle='rgba(255,250,236,.62)';c.fillRect(-8,-8,16,16);c.strokeStyle='rgba(255,255,255,.8)';c.lineWidth=1.4;c.strokeRect(-8,-8,16,16);c.restore()}c.fillStyle='rgba(255,255,255,.5)';c.fillRect(-15,-80,4.5,76);c.restore();c.strokeStyle='#5a4a48';c.lineWidth=1.9;c.stroke(p);el(c,0,-84,23,4,null,'#5a4a48',1.8);c.save();c.rotate(.16);c.fillStyle='#e2553f';c.strokeStyle='#7a2a22';c.lineWidth=1.4;c.beginPath();c.rect(-6,-122,6,58);c.fill();c.stroke();c.restore();c.restore()}
function sangkar(c,x,y,s,t){c.save();c.translate(x,y);c.rotate(Math.sin(t*1.2)*.05);c.scale(s,s);c.strokeStyle='#5a3a28';c.lineWidth=3;c.beginPath();c.moveTo(0,-400);c.lineTo(0,0);c.stroke();const b=Math.sin(t*3)*2;el(c,6,112+b,22,17,'#7fae5a','#33522f',2.4,-.3);el(c,24,96+b,12,11,'#e2b84a','#6a4a20',2.2);el(c,28,94+b,2.4,2.4,'#231712');poly(c,[[34,96+b],[44,99+b],[34,102+b]],'#d9622f','#6a2f1a',1.6);poly(c,[[-10,116+b],[-40,134+b],[-12,126+b]],'#5a8a48','#33522f',2);
  c.strokeStyle='#8a5a34';c.lineWidth=5;c.beginPath();c.moveTo(-50,128);c.lineTo(50,128);c.stroke();c.strokeStyle='#b07a44';c.lineWidth=2.6;for(let i=-5;i<=5;i++){const u=i/5;c.beginPath();c.moveTo(0,4);c.bezierCurveTo(u*70,10,u*66,60,u*64,170);c.stroke()}for(const yy of[60,170])el(c,0,yy,64,yy>100?12:9,null,'#7a4a2a',yy>100?7:4);el(c,0,2,9,9,'#c98a4a','#5a3a28',2);c.restore()}
function adeganBrosur(c,t){CAM.f=2400;CAM.hz=1075;CAM.y=-335;CAM.ap=0;CAM.focus=1150;orbit(30,60,1130,.03+Math.sin(t*.4)*.02);CAHAYA.x=.85;CAHAYA.y=-.5;CAHAYA.rim='#fff0c4';const sh=-CAM.a*1500;c.imageSmoothingQuality='high';
  c.fillStyle='#e9f3dc';c.fillRect(0,0,W,H);c.drawImage(MIP.langit[0],-210+sh*.6,-250,1500,1500);c.drawImage(MIP.awan3[0],330+sh*.7+t*3,290,1000,740);CAM.ap=3;spr(c,'gunungs',700,-40,3600,1.6,.5,.72);spr(c,'kebun',420,-10,900,.92,.5,.98);
  // lantai teras, tiang, dinding
  {const a=P3(0,-10,900)[1];c.fillStyle=lg(c,0,a,0,H,[[0,'#cf9a74'],[1,'#a86a50']]);c.fillRect(0,a,W,H-a)}
  spr(c,'dinding',-420,0,420,.86,.5,1);{const q=P3(-420+387,0,420);c.fillStyle=lg(c,q[0]-6,0,q[0]+44,0,[[0,'#8a5c3c'],[.6,'#c08a58'],[1,'#e8c088']]);c.fillRect(q[0]-6,0,50,q[1]);c.strokeStyle='#4a2f20';c.lineWidth=3;c.strokeRect(q[0]-6,-10,50,q[1]+10)}
  {const y=P3(0,-700,420)[1];c.fillStyle=lg(c,0,0,0,y+20,[[0,'#6a4630'],[1,'#8a5c3c']]);c.fillRect(0,-4,W,cl(y+44,0,118));c.fillStyle='#4a2f20';c.fillRect(0,cl(y+44,0,118)-6,W,6);for(let i=0;i<9;i++){c.fillStyle='rgba(40,22,18,.35)';c.fillRect(i*130+30+sh*.9,0,12,108)}}
  sangkar(c,880+sh*1.2,352,1.1,t);CAM.ap=0;
  // kursi kayu panjang
  q4(c,[[-250,-330,190],[60,-330,190],[60,-296,190],[-250,-296,190]],'#a8744a','#4a2f20',2.6);q4(c,[[-250,-276,190],[60,-276,190],[60,-250,190],[-250,-250,190]],'#96643e','#4a2f20',2.6);for(const x of[-240,-90,42])q4(c,[[x,-350,192],[x+18,-350,192],[x+18,-60,192],[x,-60,192]],'#86562f','#4a2f20',2.4);
  const nf=Math.sin(t*1.3),bx=132,by=-318+nf*2;
  pasang(c,'bang',-78,130,1.1,{t,yaw:.8,by:.4,tilt:.06+nf*.012,nod:.25,sedih:.35,brow:.7,smile:-.15,talk:LAMPU.talk||0,blink:LAMPU.blink||0,look:[.75,.2],lean:14,duduk:1,hip:[0,-200],kakiL:[60,-10],kakiR:[100,-10],lututL:-1,lututR:-1,sendiR:[[84,-266],[bx+6,by]],depanR:1,poseR:'jepit',cerminR:1,putarR:0,
    bawahR:(c,w,an)=>{c.save();c.translate(w[0]+88,w[1]-58);c.rotate(.07+nf*.012);const wd=152,hd=212;c.fillStyle='rgba(60,40,70,.25)';c.fillRect(-wd/2+5,-hd/2+6,wd,hd);c.drawImage(BROSUR,-wd/2,-hd/2,wd,hd);c.fillStyle=lg(c,-wd/2,0,wd/2,0,[[0,'rgba(90,60,100,.2)'],[.48,'rgba(255,255,255,0)'],[.5,'rgba(90,60,100,.16)'],[.56,'rgba(255,255,255,.12)'],[1,'rgba(255,255,255,0)']]);c.fillRect(-wd/2,-hd/2,wd,hd);c.strokeStyle='#5b3a2c';c.lineWidth=2.2;c.strokeRect(-wd/2,-hd/2,wd,hd);c.restore()},
    sendiL:[[2,-272],[40,-338+nf]],depanL:1,poseL:'dagu',cerminL:1,putarL:-.2});
  // meja
  const Y=-196;q4(c,[[-330,Y,96],[330,Y,96],[330,Y,-70],[-330,Y,-70]],'#d9a566','#4a2f20',2.8);for(let i=1;i<6;i++){const z=mix(-70,96,i/6),a=P3(-330,Y,z),b=P3(330,Y,z);goresan(c,[a,[(a[0]+b[0])/2,a[1]+1],b],2.4,'rgba(120,72,40,.55)')}
  // taplak kotak dengan tepi bergelombang
  {const a=P3(0,Y,-70),k=a[2],y0=a[1],h=172*k,x0=P3(-330,Y,-70)[0];c.fillStyle=lg(c,0,y0,0,H,[[0,'#7a5040'],[.5,'#5a3c3c'],[1,'#3e2c38']]);c.fillRect(0,y0,W,H);
    const gl=x=>Math.sin(x*.012+t*.8)*4,pt=new Path2D();pt.moveTo(-20,y0-2);pt.lineTo(W+20,y0-2);const n=12;for(let i=n;i>0;i--){const xa=i*W/n,xb=(i-1)*W/n;pt.lineTo(xa,y0+h+gl(xa));pt.quadraticCurveTo((xa+xb)/2,y0+h+44+gl(xb),xb,y0+h+gl(xb))}pt.lineTo(-20,y0+h);pt.closePath();c.save();c.clip(pt);c.fillStyle='#fbf0d8';c.fillRect(0,y0-4,W,h+70);
    const s=33*k,o=((x0%(2*s))+2*s)%(2*s);for(let i=-2;i<W/s+2;i++)if(i%2==0){c.fillStyle='rgba(212,74,54,.62)';c.fillRect(o+i*s,y0-4,s,h+70)}for(let j=0;j<7;j+=2){c.fillStyle='rgba(212,74,54,.62)';c.fillRect(0,y0+j*s,W,s)}
    for(let i=0;i<n;i++){const x=(i+.5)*W/n;c.fillStyle=lg(c,x-40,0,x+40,0,[[0,'rgba(90,50,100,0)'],[.6,'rgba(90,50,100,.2)'],[1,'rgba(90,50,100,0)']]);c.fillRect(x-40,y0,80,h+70)}c.fillStyle=lg(c,0,y0,0,y0+26,[[0,'rgba(255,250,230,.5)'],[1,'rgba(255,250,230,0)']]);c.fillRect(0,y0,W,26);c.restore();c.strokeStyle='#4a2f20';c.lineWidth=3;c.stroke(pt)}
  {const s=(x,z,rx)=>{const q=P3(x,Y,z);c.fillStyle='rgba(84,44,50,.3)';el(c,q[0]-20,q[1],rx*q[2],rx*.24*q[2],c.fillStyle)};s(-160,10,44);s(150,-10,34);s(20,-20,84)}
  // buku catatan + pensil, kalkulator, es teh
  q4(c,[[-60,Y-4,44],[92,Y-4,44],[80,Y-4,-46],[-76,Y-4,-46]],'#fff6e0','#5b3a2c',2.3);{const a=P3(12,Y-4,44),b=P3(4,Y-4,-46);poly(c,[[a[0],a[1]],[b[0],b[1]]],null,'#b99a80',2.4,0);for(let i=0;i<4;i++)for(const s of[0,1]){const z=28-i*20,p=P3(-56+s*76-i*2,Y-4,z),q=P3(-6+s*82-i*2,Y-4,z);poly(c,[[p[0],p[1]],[mix(p[0],q[0],[.9,.6,1,.7][i]),q[1]]],null,'rgba(90,90,130,.55)',2.4,0)}const p=P3(70,Y-8,20),q=P3(118,Y-8,-34);c.lineCap='round';poly(c,[[p[0],p[1]],[q[0],q[1]]],null,'#4a2f20',11,0);poly(c,[[p[0],p[1]],[q[0],q[1]]],null,'#e8a83c',7,0)}
  {const q=P3(-172,Y,6);c.save();c.translate(q[0],q[1]);c.scale(q[2],q[2]);c.transform(1,0,-.18,1,0,0);rr(c,-42,-40,84,42,6,'#3f4a5c','#1f242e',2.2);rr(c,-36,-36,72,11,2,'#b9d2a8','#1f242e',1.4);for(let j=0;j<3;j++)for(let i=0;i<5;i++)rr(c,-35+i*14.4,-22+j*7.6,11,5.6,1.6,i==4?'#e2843f':'#eae4d6');c.restore()}
  gelasTeh(c,176,Y,-4,t);
  c.save();c.globalCompositeOperation='soft-light';c.fillStyle=lg(c,W,0,W*.1,H,[[0,'rgba(255,240,180,.6)'],[.5,'rgba(255,240,210,.12)'],[1,'rgba(70,56,130,.38)']]);c.fillRect(0,0,W,H);c.restore();c.save();c.globalCompositeOperation='screen';for(const[a,b,al]of[[900,240,.13],[1120,190,.1]]){const o=Math.sin(t*.5+a)*14;poly(c,[[a+o,0],[a+b+o,0],[a+b-560+o,H*.75],[a-760+o,H*.75]],lg(c,0,0,0,H*.75,[[0,`rgba(255,236,170,${al*2})`],[1,'rgba(255,236,170,0)']]))}c.restore();kertas(c,.4)}

// ---- lembar pose: satu tokoh, banyak sudut dan ekspresi
function lembarPose(c,t){CAHAYA.x=-.8;CAHAYA.y=-.6;CAHAYA.rim='#ffeec0';c.fillStyle='#f3e8cf';c.fillRect(0,0,W,H);c.globalAlpha=.5;c.drawImage(MIP.langit[0],-200,-300,1500,1500);c.globalAlpha=1;c.fillStyle=lg(c,0,300,0,1150,[[0,'rgba(243,232,207,0)'],[1,'#f3e8cf']]);c.fillRect(0,0,W,1200);
  const jd=(s,y)=>{c.textAlign='center';c.font='800 58px Baloo';c.fillStyle='#4a2f26';c.fillText(s,540,y)};jd('Satu tokoh, kepala bisa menoleh',120);
  [-1,-.5,0,.5,1].forEach((y,i)=>{c.save();c.translate(130+i*205,300);c.scale(1.5,1.5);kepala(c,TG.bang,{yaw:y,look:[y*.4,0],smile:.8,t});c.restore()});
  jd('Ekspresi',500);
  [{smile:1,talk:.9,brow:.5},{sedih:1,smile:-.5,brow:.2},{blink:1,smile:.9},{sedih:.3,brow:1,smile:-.1,look:[.8,-.4]},{sedih:.8,talk:.5,brow:.6,keringat:1}].forEach((e,i)=>{c.save();c.translate(130+i*205,680);c.scale(1.5,1.5);kepala(c,TG.bang,{yaw:[.6,-.6,.1,.7,-.4][i],t:.6,...e});c.restore()});
  jd('Pose badan dari sendi yang sama',890);const B=(x,y,s,g,p)=>{c.fillStyle='rgba(90,60,80,.2)';el(c,x+6,y+4,96*s,13*s,c.fillStyle);c.save();c.translate(x,y);c.scale(s,s);orang(c,g,{t,...p});c.restore()};
  B(125,1780,1.14,'bang',{yaw:.25,smile:.9,sendiR:[[96,-420],[128,-508]],poseR:'buka',depanR:1,cerminR:-1,putarR:-.1,tanganL:[-66,-280]});
  B(350,1780,1.14,'bang',{yaw:.85,by:.5,talk:.5,smile:.8,lean:12,sendiR:[[112,-418],[190,-446]],poseR:'genggam',depanR:1,cerminR:1,bawahR:(c,w,an)=>cup(c,w[0]+31,w[1]-22,1.1,1,.05),kakiL:[-34,-20],kakiR:[44,-20]});
  B(715,1780,1.14,'bang',{yaw:-.75,by:-.5,sedih:.5,brow:.5,smile:-.2,look:[-.5,.3],sendiR:[[20,-384],[-18,-446]],depanR:1,poseR:'dagu',cerminR:-1,putarR:.1,tanganL:[-66,-282]});
  B(945,1780,.98,'anak',{yaw:-.4,smile:1,talk:.6,sendiL:[[-92,-424],[-84,-500]],poseL:'buka',depanL:1,cerminL:1})
  ;kertas(c,.4)}

const CAPS={SD:[['Tiga ratus',1],['cup sehari',0]],BR:[['Proyeksi,',1],['bukan janji',0]],SP:[['Sekitar seratus',1],['cup',0]]};
const sSD=(c,t)=>{adeganSD(c,t);caption1(c,CAPS.SD,235)},sBR=(c,t)=>{adeganBrosur(c,t);caption1(c,CAPS.BR,248)},sSP=(c,t)=>{adeganSepi(c,t);caption1(c,CAPS.SP,190)};
// ---------- pembanding: latar gambar AI, gerobak dan tokoh tetap dari kode (LX.ai diisi dari luar)
function adeganAI(c,t){CAM.f=2400;CAM.hz=880;CAM.y=-440;CAM.ap=0;orbit(-78,120,1500,-.03);CAHAYA.x=-.8;CAHAYA.y=-.6;CAHAYA.rim='#ffeec0';c.imageSmoothingQuality='high';const m=LX.ai,s=1.62;c.drawImage(m,540-m.width*s/2-6,1920-m.height*s+110,m.width*s,m.height*s);
  bayang(c,-150,96,232,96);gerobakBlk(c,t);const hx=206,hy=-404;
  pasang(c,'bang',-62,235,1.06,{t,yaw:.78,by:.35,tilt:.05,nod:.4,smile:1,talk:.55,look:[.5,.35],lean:16,tanganL:[-96,-300],poseL:'genggam',tanganR:[hx-6,hy],sikuR:1,depanR:1,poseR:'genggam',putarR:-.35,bawahR:(c,w,an)=>cup(c,w[0]+30,w[1]-24,1.12,1,.06)});
  gerobakDpn(c,t);dandang(c,-232,80,t);tumpukCup(c,-92,60,9);botol(c,-30,54,'#c63c2c','#8e2a26');botol(c,4,48,'#7a4326','#4f2a1c');{const q=P3(-232,GR.top-66,80);uap(c,q[0],q[1],1.5,t,.55,6)}atap(c,t);
  c.save();c.globalCompositeOperation='soft-light';c.fillStyle=lg(c,0,0,W*.7,H,[[0,'rgba(255,238,180,.35)'],[1,'rgba(70,60,140,.2)']]);c.fillRect(0,0,W,H);c.restore();kertas(c,.4);caption1(c,CAPS.SD,235)}
