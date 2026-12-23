// ===== Adegan sesuai panduan gaya 2.5D: hanya lapisan tokoh dan gerobak (transparan). Latar dari lukisan utama, disusun lukis.py =====
// Garis semua benda ditipiskan dan memakai warna isinya, bukan tinta gelap.
let ASLI=0; // 1 = tokoh, gerobak, dan benda digambar persis gaya awal (cel tegas, garis penuh, 'bang'); latar tetap lukisan. Pilihan Raihan 24 Des 2026.
const GY=()=>ASLI?'bang':'mas';
function P(c,f,s,lw){if(f){c.fillStyle=f;c.fill()}if(s){c.save();if(ASLI)c.lineWidth=lw;else{c.globalAlpha*=GARIS?.9:.62;c.lineWidth=lw*(GARIS?.95:.55)}c.strokeStyle=s;c.lineJoin=c.lineCap='round';c.stroke();c.restore()}}
let JARAK=1850,HZ=1010,GX=0,CAMY=-440;
function kamera(){CAM.f=2400;CAM.hz=HZ;CAM.y=CAMY;CAM.ap=0;orbit(GX,120,JARAK,-.03);CAHAYA.x=-.8;CAHAYA.y=-.6;CAHAYA.rim='#ffe9b4';LUKIS=ASLI?0:1}
const kedip=t=>{for(const b of[1.7,4.4,6.9]){const x=Math.abs(t-b);if(x<.1)return 1-x/.1}return 0};
function kelompok(c,t){kamera();c.clearRect(0,0,W,H);gerobakBlk(c,t);
  // cup diulurkan pelan, ditahan, sedikit diturunkan ke anak
  const u=ss(t,.3,2.2),v=ss(t,3.4,5),n=Math.sin(t*1.7),hx=mix(150,206,u)+v*9,hy=mix(-372,-408,u)+v*26+n*1.5,ta=t>.4&&t<5.6?.12+.5*Math.abs(Math.sin(t*4.7)*.7+Math.sin(t*3.1)*.3)*(1-ss(t,4.6,5.4)):0,sy=.32*ss(t,4.9,5.5);
  pasang(c,GY(),-62,235,1.06,{t,yaw:mix(.5,.78,u),by:.35,tilt:.04+n*.01,nod:.4+n*.1,smile:1,talk:Math.max(ta,sy),blink:kedip(t),look:[.45,.35],lean:mix(8,16,u),tanganL:[-98,-300],poseL:'genggam',sikuL:1,tanganR:[hx-6,hy],sikuR:1,depanR:1,poseR:'genggam',putarR:-.35,bawahR:(c,w,an)=>cup(c,w[0]+30,w[1]-24,1.12,1,.06+n*.01)});
  gerobakDpn(c,t);dandang(c,-232,80,t);tumpukCup(c,-92,60,9);botol(c,-30,54,'#c63c2c','#8e2a26');botol(c,4,48,'#7a4326','#4f2a1c');atap(c,t);
  const a=ss(t,1.2,2.8),m=Math.sin(t*2.1);
  pasang(c,'anak',276,40,.76,{t:t+1,yaw:-.95,by:-.7,tilt:-.1+m*.012,nod:-.5+m*.12,smile:1,talk:a*.3*(1-v),blink:kedip(t+.8),look:[-.4,-.5],sendiL:[[mix(-70,-104,a),mix(-330,-408,a)],[mix(-92,-106,a),mix(-262,-484,a)-m*2-v*6]],depanL:1,poseL:'buka',cerminL:1,putarL:.15,tanganR:[58,-150],hadapKaki:-.8})}
// ---------- lukisan utama utuh (komposisi tetap), lebih lebar dari layar supaya ada sisa saat kamera bergeser
const UT={k:.871,hz:1004}; // ukuran tampilan di dalam lukisan
function siapUtama(){lapSekolah();
  {const g=cv(1700,460),c=g.getContext('2d');seed(8);c.fillStyle=lg(c,0,30,0,430,[[0,'#6f9cc4'],[.6,'#9cc3d2'],[1,'#cfe4d6']]);c.beginPath();c.moveTo(60,430);c.bezierCurveTo(330,390,520,170,640,52);c.quadraticCurveTo(664,66,690,54);c.quadraticCurveTo(716,68,742,58);c.bezierCurveTo(880,190,1080,380,1500,430);c.fill();
    c.save();c.globalAlpha=.4;c.strokeStyle='#e4eef0';c.lineCap='round';for(const q of[[640,80,520,260],[676,90,610,330],[706,92,730,330],[736,90,850,280]]){c.lineWidth=R(7,13);c.beginPath();c.moveTo(q[0],q[1]);c.quadraticCurveTo(q[0]-8,(q[1]+q[3])/2,q[2],q[3]);c.stroke()}c.restore();const b=[];for(let i=0;i<60;i++)b.push([i*29,424+R(-22,12),R(20,44)]);rimbun(c,b,HIJAUJ,9,.8);basah(c,1700,460,.06);mips('gunungU',g,3)}
  {const g=cv(1240,520),c=g.getContext('2d');seed(71);const tg=x=>{const u=x/1240;return 120+300*Math.pow(Math.sin(Math.PI*u),1.3)};// rumput dan bunga di tepi bawah, rendah di tengah
    c.fillStyle='#3f7a42';c.beginPath();c.moveTo(0,520);for(let x=0;x<=1240;x+=20)c.lineTo(x,tg(x)+60+dr3(x*.02,1)*30);c.lineTo(1240,520);c.fill();
    for(let p=0;p<3;p++)for(let i=0;i<900;i++){const x=R(-10,1250),y=tg(cl(x,0,1240))+R(20,130)+p*70,h=R(60,150)*(1-.25*Math.sin(Math.PI*x/1240)),b=R(-.4,.5)*h;c.strokeStyle=[['#2c6446','#3f7d44','#5b9645'],['#4a8a42','#76ad4c','#92c050'],['#6fae4a','#a4cc58','#d2e078']][p][R(3)|0];c.lineWidth=R(3,8);c.lineCap='round';c.beginPath();c.moveTo(x,y+30);c.quadraticCurveTo(x+b*.15,y-h*.5,x+b,y-h);c.stroke()}
    for(let i=0;i<46;i++){const x=R(1240);if(x>330&&x<900&&R()<.6)continue;const y=tg(x)+R(-40,150),r=R(8,15),f=['#fff4dc','#f7a58c','#ffd75e','#f3e6f7'][i%4];c.strokeStyle='#5b9645';c.lineWidth=3.5;c.beginPath();c.moveTo(x,y);c.lineTo(x+R(-8,8),y+90);c.stroke();for(let k=0;k<6;k++)el(c,x+Math.cos(k*1.05)*r*.8,y+Math.sin(k*1.05)*r*.62,r*.55,r*.42,f,null,0,k*1.05);el(c,x,y,r*.36,r*.3,'#e0902f')}basah(c,1240,520,.05);mips('depan',g,3)}
}
const URUT=['langit','awan','gunung','tanah','sd','pagar','pohon','depan'];
function lapisUtama(c,n){CAM.f=2400;CAM.hz=UT.hz;CAM.y=-440;CAM.ap=0;CAM.focus=1e6;orbit(0,120,1850/UT.k,0);c.imageSmoothingQuality='high';
  if(n=='langit'){c.fillStyle='#e9f3dc';c.fillRect(0,0,W,H);c.drawImage(MIP.langit[0],-210,-460,1500,1500)}
  if(n=='awan'){c.drawImage(MIP.awan2[0],300,420,860,440);c.drawImage(MIP.awan1[0],-330,40,1180,860)}
  if(n=='gunung')spr(c,'gunungU',-560,60,4200,2.5,.4,.93);
  if(n=='tanah'){const y0=P3(0,0,2600)[1];c.save();c.beginPath();c.rect(0,y0-14,W,H);c.clip();plane(c,'jalan',700,330,6000);const y1=P3(0,0,1000)[1];c.fillStyle=lg(c,0,y0,0,y1,[[0,'#9cc860'],[1,'#7fb04c']]);c.fillRect(0,y0-14,W,y1-y0+8);c.restore()}
  if(n=='sd')spr(c,'sd',110,0,1900,1.05,.5,.97);
  if(n=='pagar')spr(c,'pagar',0,0,900,1.15,.5,.9);
  if(n=='pohon')spr(c,'pohon',560,0,700,1.12,.68,.985);
  if(n=='depan'){c.drawImage(MIP.depan[0],-60,1560,1200,500)}}
function utama(c){c.clearRect(0,0,W,H);for(const n of URUT)lapisUtama(c,n)}
