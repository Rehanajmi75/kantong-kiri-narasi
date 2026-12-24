// ===== Dua adegan lain cerita pentol, dipisah: latar (untuk dilukis ulang utuh) dan kelompok tokoh+benda (transparan) =====
// Latar digambar lewat perbesaran 1240/1080 dengan CAM.f diperkecil sama besar, jadi pas dengan kelompok di layar 1080x1920.
const KU=1080/1240,hzU=h=>(h+142)*KU;
function kamBrosur(u){CAM.f=2400*(u?KU:1);CAM.hz=u?hzU(1075):1075;CAM.y=-335;CAM.ap=0;CAM.focus=1150;orbit(30,60,1130,.03);CAHAYA.x=.85;CAHAYA.y=-.5;CAHAYA.rim='#fff0c4';LUKIS=ASLI?0:1}
function latarBrosur(c){kamBrosur(1);const t=0,sh=-CAM.a*1500;c.imageSmoothingQuality='high';
  c.fillStyle='#e9f3dc';c.fillRect(0,0,W,H);c.drawImage(MIP.langit[0],-210+sh*.6,-250,1500,1500);c.drawImage(MIP.awan3[0],330+sh*.7+t*3,290,1000,740);CAM.ap=3;spr(c,'gunungs',700,-40,3600,1.6,.5,.72);spr(c,'kebun',420,-10,900,.92,.5,.98);
  // lantai teras, tiang, dinding
  {const a=P3(0,-10,900)[1];c.fillStyle=lg(c,0,a,0,H,[[0,'#cf9a74'],[1,'#a86a50']]);c.fillRect(0,a,W,H-a)}
  spr(c,'dinding',-420,0,420,.86,.5,1);{const q=P3(-420+387,0,420);c.fillStyle=lg(c,q[0]-6,0,q[0]+44,0,[[0,'#8a5c3c'],[.6,'#c08a58'],[1,'#e8c088']]);c.fillRect(q[0]-6,0,50,q[1]);c.strokeStyle='#4a2f20';c.lineWidth=3;c.strokeRect(q[0]-6,-10,50,q[1]+10)}
  {const y=P3(0,-700,420)[1];c.fillStyle=lg(c,0,0,0,y+20,[[0,'#6a4630'],[1,'#8a5c3c']]);c.fillRect(0,-4,W,cl(y+44,0,118));c.fillStyle='#4a2f20';c.fillRect(0,cl(y+44,0,118)-6,W,6);for(let i=0;i<9;i++){c.fillStyle='rgba(40,22,18,.35)';c.fillRect(i*130+30+sh*.9,0,12,108)}}
}
function kelompokBrosur(c,t,o={}){kamBrosur(0);if(!o.adegan)c.clearRect(0,0,W,H);c.imageSmoothingQuality='high';const sh=-CAM.a*1500;if(!o.tanpaSangkar)sangkar(c,880+sh*1.2,352,1.1,t);
  // kursi kayu panjang
  q4(c,[[-250,-330,190],[60,-330,190],[60,-296,190],[-250,-296,190]],'#a8744a','#4a2f20',2.6);q4(c,[[-250,-276,190],[60,-276,190],[60,-250,190],[-250,-250,190]],'#96643e','#4a2f20',2.6);for(const x of[-240,-90,42])q4(c,[[x,-350,192],[x+18,-350,192],[x+18,-60,192],[x,-60,192]],'#86562f','#4a2f20',2.4);
  const nf=Math.sin(t*1.3),ma=1-ss(t,-.2,.8),raga=ss(t,1.5,2.4),bx=132-ma*16,by=-318+nf*2+ma*34;
  pasang(c,GY(),-78,130,1.1,{t,yaw:.8,by:.4,tilt:.06+nf*.012-raga*.03,nod:.25+ma*.5,sedih:.35+raga*.25,brow:.7-raga*.2,smile:-.15,talk:0,blink:kedip(t),look:[.75,.2],lean:14,duduk:1,hip:[0,-200],kakiL:[60,-10],kakiR:[100,-10],lututL:-1,lututR:-1,sendiR:[[84,-266],[bx+6,by]],depanR:1,poseR:'jepit',cerminR:1,putarR:0,
    bawahR:(c,w,an)=>{c.save();c.translate(w[0]+88,w[1]-58);c.rotate(.07+nf*.012+ma*.13);const wd=152,hd=212;c.fillStyle='rgba(60,40,70,.25)';c.fillRect(-wd/2+5,-hd/2+6,wd,hd);c.drawImage(o.brosur||BROSUR,-wd/2,-hd/2,wd,hd);c.fillStyle=lg(c,-wd/2,0,wd/2,0,[[0,'rgba(90,60,100,.2)'],[.48,'rgba(255,255,255,0)'],[.5,'rgba(90,60,100,.16)'],[.56,'rgba(255,255,255,.12)'],[1,'rgba(255,255,255,0)']]);c.fillRect(-wd/2,-hd/2,wd,hd);c.strokeStyle='#5b3a2c';c.lineWidth=2.2;c.strokeRect(-wd/2,-hd/2,wd,hd);if(o.cap)o.cap(c);c.restore()},
    ...(ASLI?{sendiL:[[2,-272],[40,-338+nf]],depanL:1,poseL:'dagu',cerminL:1,putarL:-.2}:{sendiL:[[-66,-262],[6,-214+nf]],depanL:1,poseL:'jepit',cerminL:1,putarL:.1}),...(o.org||{})});
  // meja
  const Y=-196;q4(c,[[-330,Y,96],[330,Y,96],[330,Y,-70],[-330,Y,-70]],'#d9a566','#4a2f20',2.8);for(let i=1;i<6;i++){const z=mix(-70,96,i/6),a=P3(-330,Y,z),b=P3(330,Y,z);goresan(c,[a,[(a[0]+b[0])/2,a[1]+1],b],2.4,'rgba(120,72,40,.55)')}
  // taplak kotak dengan tepi bergelombang
  {const a=P3(0,Y,-70),k=a[2],y0=a[1],h=172*k,x0=P3(-330,Y,-70)[0];c.fillStyle=lg(c,0,y0,0,H,[[0,'#7a5040'],[.5,'#5a3c3c'],[1,'#3e2c38']]);c.fillRect(-80,y0,W+160,H);
    const gl=x=>Math.sin(x*.012+t*.8)*4,pt=new Path2D();pt.moveTo(-80,y0-2);pt.lineTo(W+80,y0-2);pt.lineTo(W+80,y0+h+gl(W));const n=12;for(let i=n;i>0;i--){const xa=i*W/n,xb=(i-1)*W/n;pt.lineTo(xa,y0+h+gl(xa));pt.quadraticCurveTo((xa+xb)/2,y0+h+44+gl(xb),xb,y0+h+gl(xb))}pt.lineTo(-80,y0+h);pt.closePath();c.save();c.clip(pt);c.fillStyle='#fbf0d8';c.fillRect(-80,y0-4,W+160,h+70);
    const s=33*k,oo=((x0%(2*s))+2*s)%(2*s);for(let i=-4;i<W/s+4;i++)if(i%2==0){c.fillStyle='rgba(212,74,54,.62)';c.fillRect(oo+i*s,y0-4,s,h+70)}for(let j=0;j<7;j+=2){c.fillStyle='rgba(212,74,54,.62)';c.fillRect(-80,y0+j*s,W+160,s)}
    for(let i=0;i<n;i++){const x=(i+.5)*W/n;c.fillStyle=lg(c,x-40,0,x+40,0,[[0,'rgba(90,50,100,0)'],[.6,'rgba(90,50,100,.2)'],[1,'rgba(90,50,100,0)']]);c.fillRect(x-40,y0,80,h+70)}c.fillStyle=lg(c,0,y0,0,y0+26,[[0,'rgba(255,250,230,.5)'],[1,'rgba(255,250,230,0)']]);c.fillRect(-80,y0,W+160,26);c.restore();c.strokeStyle='#4a2f20';c.lineWidth=3;c.stroke(pt)}
  {const s=(x,z,rx)=>{const q=P3(x,Y,z);c.fillStyle='rgba(84,44,50,.3)';el(c,q[0]-20,q[1],rx*q[2],rx*.24*q[2],c.fillStyle)};s(-160,10,44);if(!o.tumpuk){s(150,-10,34);s(20,-20,84)}}
  // buku catatan + pensil, kalkulator, es teh
  if(!o.tumpuk){q4(c,[[-60,Y-4,44],[92,Y-4,44],[80,Y-4,-46],[-76,Y-4,-46]],'#fff6e0','#5b3a2c',2.3);{const a=P3(12,Y-4,44),b=P3(4,Y-4,-46);poly(c,[[a[0],a[1]],[b[0],b[1]]],null,'#b99a80',2.4,0);for(let i=0;i<4;i++)for(const s of[0,1]){const z=28-i*20,p=P3(-56+s*76-i*2,Y-4,z),q=P3(-6+s*82-i*2,Y-4,z);poly(c,[[p[0],p[1]],[mix(p[0],q[0],[.9,.6,1,.7][i]),q[1]]],null,'rgba(90,90,130,.55)',2.4,0)}const p=P3(70,Y-8,20),q=P3(118,Y-8,-34);c.lineCap='round';poly(c,[[p[0],p[1]],[q[0],q[1]]],null,'#4a2f20',11,0);poly(c,[[p[0],p[1]],[q[0],q[1]]],null,'#e8a83c',7,0)}}
  {const q=P3(-172,Y,6);c.save();c.translate(q[0],q[1]);c.scale(q[2],q[2]);c.transform(1,0,-.18,1,0,0);rr(c,-42,-40,84,42,6,'#3f4a5c','#1f242e',2.2);rr(c,-36,-36,72,11,2,'#b9d2a8','#1f242e',1.4);for(let j=0;j<3;j++)for(let i=0;i<5;i++)rr(c,-35+i*14.4,-22+j*7.6,11,5.6,1.6,i==4?'#e2843f':'#eae4d6');c.restore()}
  if(!o.tumpuk)gelasTeh(c,176,Y,-4,t);if(o.depan)o.depan(c,Y);
}
function kamSepi(u){CAM.f=2400*(u?KU:1);CAM.hz=u?hzU(850):850;CAM.y=-360;CAM.ap=0;CAM.focus=1500;orbit(40,60,1400,.05);CAHAYA.x=-.95;CAHAYA.y=-.25;CAHAYA.rim='#ffdc96';LUKIS=ASLI?0:1}
function latarSepi(c){kamSepi(1);const t=0,sh=-CAM.a*1500;
  c.imageSmoothingQuality='high';c.drawImage(MIP.sore[0],-210+sh*.6,-520,1500,1500);c.drawImage(MIP.awans1[0],250+sh*.7+t*3,60,1180,870);c.drawImage(MIP.awans2[0],-260+sh*.75+t*4,300,900,450);
  CAM.ap=4;spr(c,'gunung',500,0,5200,2.0,.5,.80);plane(c,'jalans',700,330,6000);
  {const y0=P3(0,0,2600)[1],y1=P3(0,0,1150)[1];c.fillStyle=lg(c,0,y0,0,y1,[[0,'#d8c868'],[1,'#b0a850']]);c.fillRect(0,y0-8,W,y1-y0+8)}
  // kabel melengkung ke luar layar
  spr(c,'kampung',330,0,1150,1.0,.5,.965);{const q=P3(330+(1056-1150),-868,1150);c.strokeStyle='rgba(70,50,64,.85)';c.lineWidth=2.6;for(const[a,b]of[[0,-60],[40,-30],[136,-60],[170,-20]]){const x=q[0]+a*q[2]*.9;c.beginPath();c.moveTo(x,q[1]);c.quadraticCurveTo(x-400,q[1]+110+Math.sin(t+a)*5,-80,q[1]+b-20);c.stroke();c.beginPath();c.moveTo(x,q[1]);c.quadraticCurveTo(x+300,q[1]+90,1160,q[1]+b);c.stroke()}}
CAM.ap=0}
function kelompokSepi(c,t,o={}){kamSepi(0);if(!o.adegan)c.clearRect(0,0,W,H);if(o.bayang)o.bayang(c);c.imageSmoothingQuality='high';
  c.save();const ox=CAM.x;CAM.x=ox+95;CAM.z-=150;gerobakBlk(c,t);gerobakDpn(c,t);dandang(c,-232,80,t);tumpukCup(c,-120,60,12);tumpukCup(c,-72,66,14);tumpukCup(c,-22,60,11);botol(c,26,54,'#c63c2c','#8e2a26');botol(c,58,48,'#7a4326','#4f2a1c');atap(c,t);CAM.x=ox;CAM.z+=150;c.restore();
  const X=o.X||92,Z=-40;if(!o.berdiri)bangku(c,X,Z,.78);const nf=Math.sin(t*1.1),hela=ss(t,.7,1.5)*(1-ss(t,1.9,3)),toleh=ss(t,3,3.7);
  pasang(c,GY(),X-4,Z,o.sk||1.12,{t,yaw:.62-toleh*.12,by:.45,tilt:.1+hela*.03,nod:.6+nf*.15+hela*.5,sedih:1,brow:.1,smile:-.3,blink:kedip(t),look:[mix(.5,-.55,toleh),mix(.45,.15,toleh)],lean:104,maju:4,duduk:1,hip:[-4,-150],kakiL:[74,-20],kakiR:[124,-20],lututL:-1,lututR:-1,kakiDepan:1,hadapKaki:.9,sendiL:[[88,-206],[97,-272+nf]],depanL:1,poseL:'dagu',cerminL:1,putarL:-.12,sendiR:[[142,-214],[158,-176]],poseR:'santai',...(o.org||{})});
  kucing(c,-70,-130,t);if(o.depan)o.depan(c);
}
