// ===== Latar acuan draft 28-31 Des 2026. Dipakai sebagai komposisi untuk dilukis ulang (img2img), jadi cukup bidang warna, bentuk, dan cahaya. =====
const B_=(c,p,f)=>{c.fillStyle=f;c.beginPath();p.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));c.closePath();c.fill()};
const kotak=(c,x,y,w,h,f,k)=>{c.fillStyle=f;c.fillRect(x,y,w,h);if(k)kuas(c,x+6,y+4,x+w-6,y+h-4,k,Math.max(20,w*h/2600|0),90,11,0,.3)};
function tanahL(c,y0,P,sd,teduh){seed(sd);c.fillStyle=lg(c,0,y0,0,H,[[0,P[1]],[1,P[0]]]);c.fillRect(0,y0,W,H-y0);for(let i=0;i<9;i++){const u=i/9,y=y0+Math.pow(u,1.5)*(H-y0);kuas(c,-40,y,W+40,y+20+u*90,P,46,150+u*320,6+u*26,0,.34)}
  if(teduh)for(let i=0;i<34;i++){const u=Math.pow(R(),.7),y=y0+u*(H-y0);el(c,R(W),y,R(50,150)*(.4+u),R(7,20)*(.4+u),teduh)}}
function kiosL(c,x,y,w,h,o){ // y = garis tanah
  kotak(c,x,y-h,w,h,o.d,o.dk);c.fillStyle='rgba(60,40,80,.3)';c.fillRect(x,y-h*.72,w,h*.12);
  if(o.tutup){kotak(c,x+w*.1,y-h*.68,w*.8,h*.68,'#8f9aa3');for(let i=0;i<14;i++){c.fillStyle=i%2?'#7c8790':'#a3adb3';c.fillRect(x+w*.1,y-h*.68+i*h*.68/14,w*.8,h*.68/14)}}
  else{c.fillStyle=lg(c,0,y-h*.68,0,y,[[0,'#3f3040'],[1,'#7a5440']]);c.fillRect(x+w*.1,y-h*.68,w*.8,h*.68);seed(x+9);for(let r=0;r<3;r++)for(let i=0;i<7;i++){const xx=x+w*(.14+i*.105),yy=y-h*(.5-r*.17);el(c,xx+R(5),yy,w*.045,h*.05,o.i[(i+r)%o.i.length])}for(let r=0;r<3;r++){c.fillStyle='#a8744a';c.fillRect(x+w*.1,y-h*(.45-r*.17),w*.8,h*.025)}}
  const n=8,a=y-h*.8,b=y-h*.6;for(let i=0;i<n;i++)B_(c,[[x+w*i/n,a],[x+w*(i+1)/n,a],[x-w*.05+w*1.1*(i+1)/n,b],[x-w*.05+w*1.1*i/n,b]],i%2?o.t[0]:o.t[1]);c.fillStyle='rgba(50,30,60,.35)';c.fillRect(x-w*.05,b,w*1.1,h*.03);
  genteng(c,[[x+w*.05,y-h*1.28],[x+w*.95,y-h*1.28],[x+w*1.05,y-h],[x-w*.05,y-h]],o.g,6)}
function pohonL(c,x,y,s,P,sd){seed(sd);c.strokeStyle='#5d4a42';c.lineCap='round';for(const q of[[0,0,-14,-520,64],[-10,-420,-170,-700,34],[-6,-440,130,-720,32]]){c.lineWidth=q[4]*s;c.beginPath();c.moveTo(x+q[0]*s,y+q[1]*s);c.quadraticCurveTo(x+(q[0]+q[2])/2*s+14*s,y+(q[1]+q[3])/2*s,x+q[2]*s,y+q[3]*s);c.stroke()}
  const b=[];for(let i=0;i<54;i++){const a=R(TAU),r=Math.sqrt(R());b.push([x+Math.cos(a)*r*380*s,y-860*s+Math.sin(a)*r*300*s,R(52,96)*s,0,-Math.sin(a)*r*.14])}b.sort((p,q)=>q[1]-p[1]);rimbun(c,b,P,11*s,.8)}
function semakL(c,P){kotak(c,0,1000,W,200,P[2]);seed(15);rimbun(c,[...Array(44)].map((_,i)=>[i*26,1150-R(130),R(40,70)]),P,10,.7)}
function tiangL(c,x,y,h,f='#6a5a50'){c.fillStyle=f;c.fillRect(x-9,y-h,18,h);for(const u of[.02,.08]){c.fillRect(x-80,y-h*(1-u),160,11)}c.strokeStyle='rgba(50,40,60,.8)';c.lineWidth=3;for(const k of[-70,-30,40,76]){c.beginPath();c.moveTo(x+k,y-h);c.quadraticCurveTo(x+k-360,y-h+110,-40,y-h+10+k*.4);c.stroke();c.beginPath();c.moveTo(x+k,y-h);c.quadraticCurveTo(x+k+260,y-h+90,W+40,y-h+k*.3);c.stroke()}}
const GT=['#9c4230','#bd5a3a','#d67a4c','#eba06a'],GTS=['#8f3b2e','#b8553a','#dc8450','#f6b878'];
// 1. deretan kios pasar, pagi
function L_pasar(c){c.drawImage(langit([[0,'#3b93d2'],[.35,'#7cc3e6'],[.6,'#c4e8ea'],[1,'#f4f5dc']],0,5),-200,-420,1500,1500);c.drawImage(awan(760,560,gumpal(380,430,640,430,22,17),AW_SIANG),-150,160,820,600);
  pohonL(c,960,1190,.92,HIJAU,31);tiangL(c,300,1180,830);
  semakL(c,HIJAU);const D=[['#f1dcae',['#4f9a8c','#fbf0d6']],['#cfe0cf',['#d2553f','#fbf0d6']],['#ecd0a8',['#3f7fae','#fbf0d6']]],I=['#d95a3c','#e8b23c','#6fa64a','#f0e2c0','#b8563a'];D.forEach((d,i)=>kiosL(c,-40+i*300,1200,270,400,{d:d[0],dk:['#fff6de','#c9ac84'],i:I,t:d[1],g:GT}));
  tanahL(c,1195,['#b9a58c','#d9c6a4','#efe0bf','#a8967f'],3,'rgba(104,86,130,.3)');seed(4);c.fillStyle='#8d8a88';c.fillRect(0,1195,W,16);c.fillStyle='#e6dcc6';c.fillRect(0,1211,W,12)}
// 2. tempat yang sama, sore dan tutup
function L_pasarsore(c){c.drawImage(langit([[0,'#5f86b8'],[.3,'#a8a8c4'],[.5,'#f0b698'],[.7,'#fcd28c'],[1,'#fff0c0']],0,5,{k:['#fff0d0','#7f8fc0','#f6b48a'],tipis:'#ffdcb0'}),-200,-420,1500,1500);c.drawImage(awan(760,560,gumpal(380,440,660,400,22,57),AW_SORE,[-.75,-.35,.5]),250,130,860,630);
  pohonL(c,970,1190,.92,HSORE,31);tiangL(c,300,1180,830,'#5a4650');
  semakL(c,HSORE);const D=[['#e8c49a',['#5f8a80','#e8cfa8']],['#c9b8a4',['#b04a3a','#e8cfa8']],['#dcb48c',['#4a6f94','#e8cfa8']]];D.forEach((d,i)=>kiosL(c,-40+i*300,1200,270,400,{d:d[0],dk:['#ffe2b0','#a8806a'],tutup:1,t:d[1],g:GTS}));
  tanahL(c,1195,['#a88674','#cfa886','#ecc79a','#94766e'],3,'rgba(96,60,110,.32)');c.fillStyle='#7c6a70';c.fillRect(0,1195,W,16);c.fillStyle='#e2bf96';c.fillRect(0,1211,W,12)}
// 3. jalan kota kecil 1999, siang terik
function L_kota99(c){c.drawImage(langit([[0,'#4aa0d6'],[.35,'#93cfe6'],[.6,'#d9ecdf'],[1,'#fbf2cc']],0,7),-200,-420,1500,1500);c.drawImage(awan(760,560,gumpal(380,430,640,430,20,23),AW_SIANG),330,120,860,640);
  semakL(c,HIJAU);const ruko=(x,w,h,d,j,sd)=>{const y=1190;kotak(c,x,y-h,w,h,d,['#fff6de','#c9ac84']);genteng(c,[[x+w*.08,y-h-90],[x+w*.92,y-h-90],[x+w+22,y-h],[x-22,y-h]],GT,5);c.fillStyle='rgba(60,40,80,.28)';c.fillRect(x,y-h,w,26);for(let i=0;i<3;i++){const X=x+w*(.09+i*.3),Y=y-h+66;c.fillStyle='#f7f2e4';c.fillRect(X-6,Y-6,w*.22+12,152);c.fillStyle=j;c.fillRect(X,Y,w*.22,140);c.fillStyle='rgba(20,30,50,.28)';for(let k=0;k<8;k++)c.fillRect(X,Y+k*18,w*.22,6)}
    c.fillStyle='#8a5c3c';c.fillRect(x-10,y-h*.5,w+20,20);c.fillStyle=lg(c,0,y-h*.47,0,y,[[0,'#4a3848'],[1,'#8a6450']]);c.fillRect(x+w*.06,y-h*.45,w*.88,h*.45);for(let i=1;i<5;i++){c.fillStyle=i%2?'#c08a56':'#a8744a';c.fillRect(x+w*.06+i*w*.176-5,y-h*.45,12,h*.45)}};
  ruko(-70,400,620,'#f3e2b8','#4f8f86');ruko(345,330,540,'#dfe4cc','#b5583e');ruko(690,450,660,'#f1d3a4','#4a7f9c');tiangL(c,640,1190,900);
  tanahL(c,1190,['#a39a98','#c4b9ae','#ddd2c0','#918886'],6);c.fillStyle='#e9dfc8';c.fillRect(0,1190,W,26);c.fillStyle='rgba(80,60,90,.3)';c.fillRect(0,1216,W,10);for(let i=0;i<4;i++)B_(c,[[470-i*4,1330+i*150],[600+i*4,1330+i*150],[630+i*14,1400+i*170],[440-i*14,1400+i*170]],'rgba(255,250,230,.6)')}
// 4. dapur warung kayu 1970-an, pagi
function L_dapur72(c){c.fillStyle='#b98a5a';c.fillRect(0,0,W,H);for(let i=0;i<12;i++){kotak(c,i*92-8,0,88,1240,['#b07c4c','#c08c58','#a87246'][i%3],['#d9a66c','#8a5a38']);c.fillStyle='rgba(60,34,26,.5)';c.fillRect(i*92+80,0,5,1240)}
  c.fillStyle='#6a4430';c.fillRect(0,0,W,70);// jendela
  c.fillStyle='#6a4430';c.fillRect(560,330,440,520);c.save();c.beginPath();c.rect(585,355,390,470);c.clip();c.drawImage(langit([[0,'#7cc3e6'],[.6,'#dff0e0'],[1,'#fbf2cc']],0,5),560,250,560,560);seed(5);rimbun(c,[...Array(26)].map((_,i)=>[590+i*16,790-R(120),R(34,62)]),HIJAU,10,.8);pisang(c,690,860,.95,4);c.restore();c.fillStyle='#8a5c3c';c.fillRect(772,355,16,470);c.fillRect(540,846,480,26);
  B_(c,[[620,355],[975,355],[1080,1240],[430,1240]],'rgba(255,236,170,.16)');
  // rak
  for(const[y,n]of[[430,5],[640,5]]){c.fillStyle='#7a4c30';c.fillRect(50,y,440,22);c.fillStyle='rgba(50,28,30,.4)';c.fillRect(50,y+22,440,14);seed(y);for(let i=0;i<n;i++){const x=72+i*84,h=R(74,120),f=['#e8e2d0','#5f9a8c','#d2694a','#e2b04a','#8fb3c0'][(i+(y>500?2:0))%5];rr(c,x,y-h,62,h,10,f);c.fillStyle='rgba(255,255,255,.35)';c.fillRect(x+8,y-h+10,8,h-24);rr(c,x-4,y-h-12,70,16,5,'#8a5c3c')}}
  for(let i=0;i<3;i++){const x=110+i*130;c.strokeStyle='#4a3028';c.lineWidth=4;c.beginPath();c.moveTo(x,662);c.lineTo(x,730);c.stroke();el(c,x,780,46,48,['#4a4a52','#6a5a58','#3f4048'][i]);el(c,x-12,764,16,18,'rgba(255,255,255,.18)')}
  // lantai tanah dan dinding bawah
  kotak(c,0,1000,W,240,'#8f6240',['#a87850','#6f4830']);tanahL(c,1240,['#8a6248','#a87c5a','#c49a70','#74503c'],5);B_(c,[[430,1240],[1080,1240],[1080,1700],[300,1700]],'rgba(255,226,150,.2)')}
// 5. ruang tamu 1970-an
function L_ruangtamu(c){kotak(c,0,0,W,1230,'#d9dfb8',['#eef0cf','#b9c498']);kotak(c,0,900,W,330,'#7fa48c',['#94b89c','#658c78']);c.fillStyle='#5f4030';c.fillRect(0,892,W,14);c.fillStyle='#f3ead0';c.fillRect(0,0,W,46);
  // jendela dengan gorden
  c.fillStyle='#7a5038';c.fillRect(70,250,430,560);c.save();c.beginPath();c.rect(96,276,378,508);c.clip();c.drawImage(langit([[0,'#8fcfe8'],[.6,'#e6f2dc'],[1,'#fff2c4']],0,5),60,160,600,600);seed(6);rimbun(c,[...Array(24)].map((_,i)=>[90+i*17,770-R(150),R(36,66)]),HIJAU,10,.8);c.restore();c.fillStyle='#7a5038';c.fillRect(277,276,14,508);c.fillRect(96,520,378,12);
  for(const[x,s]of[[40,1],[530,-1]]){for(let i=0;i<6;i++)B_(c,[[x+s*i*20,230],[x+s*(i+1)*20,230],[x+s*(i+1)*15,850],[x+s*i*15,850]],i%2?'#e9b35c':'#d7974a')}c.fillStyle='#8a5c3c';c.fillRect(20,216,530,18);
  B_(c,[[110,800],[470,800],[760,1920],[260,1920]],'rgba(255,240,180,.2)');
  // jam dinding dan lemari
  rr(c,730,210,130,300,20,'#7a4a30');el(c,795,285,46,46,'#fbf2d8','#5a3424',6);c.fillStyle='#4a2c20';c.fillRect(792,250,5,36);c.fillRect(795,283,28,5);c.fillStyle='#e2b04a';c.fillRect(792,350,6,90);el(c,795,446,17,17,'#e2b04a');
  kotak(c,640,690,400,540,'#9a6240',['#b87a50','#7a4a30']);for(let i=0;i<2;i++){c.strokeStyle='#5a3424';c.lineWidth=6;c.strokeRect(664+i*186,860,166,340);el(c,812+i*36,1030,7,7,'#e2b04a')}c.fillStyle='#b87a50';c.fillRect(624,676,432,24);rr(c,690,560,92,118,16,'#d2694a');rr(c,820,596,70,82,34,'#5f9a8c');seed(9);rimbun(c,[[740,520,44],[712,540,34],[770,540,34]],HIJAU,8,.8);
  // lantai tegel
  c.fillStyle='#e6d2ac';c.fillRect(0,1230,W,H);for(let r=0;r<9;r++){const y0=1230+Math.pow(r/9,1.5)*690,y1=1230+Math.pow((r+1)/9,1.5)*690,a=1+r*.2;for(let i=-9;i<10;i++){const X=(k,y)=>540+(k)*(y-900)*.29;if((i+r)%2==0)B_(c,[[X(i,y0),y0],[X(i+1,y0),y0],[X(i+1,y1),y1],[X(i,y1),y1]],'#b8694e')}}c.fillStyle='rgba(90,60,90,.2)';c.fillRect(0,1230,W,30)}
// 6. pinggir jalan malam tahun baru
function kembangApi(c,x,y,r,f,sd){seed(sd);const g=rg(c,x,y,4,r*1.3,[[0,f+'88'],[1,f+'00']]);c.fillStyle=g;c.fillRect(x-r*1.4,y-r*1.4,r*2.8,r*2.8);for(let i=0;i<26;i++){const a=i/26*TAU+R(-.06,.06),l=r*R(.75,1);for(let k=0;k<9;k++){const u=.25+k/9*.75;el(c,x+Math.cos(a)*l*u,y+Math.sin(a)*l*u+u*u*r*.14,2+3.6*(1-Math.abs(u-.75)),2+3.6*(1-Math.abs(u-.75)),k>6?'#fff6d8':f)}}}
function L_malam(c){c.fillStyle=lg(c,0,0,0,1200,[[0,'#141a44'],[.45,'#2a2f6c'],[.8,'#5a4684'],[1,'#a8627c']]);c.fillRect(0,0,W,1200);seed(2);kuas(c,0,0,W,1100,['#3a4390','#1a2050','#4a3f80'],200,320,40,0,.16);for(let i=0;i<120;i++)el(c,R(W),R(800),R(1,2.6),R(1,2.6),'#fff3cf');
  kembangApi(c,300,360,220,'#ffc14d',3);kembangApi(c,800,250,170,'#ff6f61',4);kembangApi(c,860,620,120,'#6fd0c8',5);
  seed(12);rimbun(c,[...Array(40)].map((_,i)=>[i*28,1090-R(110),R(40,76)]),['#14203c','#1c2f48','#274458','#3a5a5c'],11,.7);kelapa(c,120,1180,1.05,5,['#16253c','#203a4c','#2f5058','#4a6a5c']);
  const rm=(x,w,h,d)=>{const y=1190;kotak(c,x,y-h*.55,w,h*.55,d,['#7a5a78','#3a2c50']);genteng(c,[[x+w*.1,y-h],[x+w*.9,y-h],[x+w+20,y-h*.54],[x-20,y-h*.54]],['#4a2a40','#63384a','#7c4a50','#94605a'],6);for(const u of[.14,.6]){c.fillStyle='#ffd27a';c.fillRect(x+w*u,y-h*.42,w*.24,h*.24);c.fillStyle='#7a4a34';c.fillRect(x+w*(u+.115),y-h*.42,5,h*.24);const g=rg(c,x+w*(u+.12),y-h*.3,4,130,[[0,'rgba(255,200,110,.4)'],[1,'rgba(255,200,110,0)']]);c.fillStyle=g;c.fillRect(x+w*u-120,y-h*.3-130,w*.24+240,260)}};rm(-60,380,330,'#54406a');rm(380,330,290,'#604a70');rm(760,400,340,'#54406a');tiangL(c,350,1190,760,'#2f2844');
  // lampu untai
  c.strokeStyle='#2a2238';c.lineWidth=4;c.beginPath();c.moveTo(-20,720);c.quadraticCurveTo(350,860,700,760);c.quadraticCurveTo(920,700,1110,780);c.stroke();for(let i=0;i<14;i++){const u=i/13,x=u*1080,y=u<.65?720+Math.sin(u/.65*Math.PI)*88+u*60:772-Math.sin((u-.65)/.35*Math.PI)*26,f=['#ffd35a','#ff8a5c','#8fe0c8'][i%3];c.fillStyle=rg(c,x,y+16,2,54,[[0,f+'aa'],[1,f+'00']]);c.fillRect(x-54,y-38,108,108);el(c,x,y+16,10,13,f)}
  tanahL(c,1190,['#3a3158','#4a3f68','#5f5078','#2f284c'],7);c.fillStyle='#7a6484';c.fillRect(0,1190,W,18);c.fillStyle=rg(c,470,1500,30,640,[[0,'rgba(255,176,90,.5)'],[1,'rgba(255,176,90,0)']]);c.fillRect(0,1208,W,712)}
// ===== Latar tambahan untuk video (maksimal 3 latar per video) =====
function lantaiL(c,y0,a,b,n=9,m=690){c.fillStyle=a;c.fillRect(0,y0,W,H);for(let r=0;r<n;r++){const Y=k=>y0+Math.pow(k/n,1.5)*m,X=(k,y)=>540+k*(y-900)*.29;for(let i=-9;i<10;i++)if((i+r)%2==0)B_(c,[[X(i,Y(r)),Y(r)],[X(i+1,Y(r)),Y(r)],[X(i+1,Y(r+1)),Y(r+1)],[X(i,Y(r+1)),Y(r+1)]],b)}c.fillStyle='rgba(70,60,100,.2)';c.fillRect(0,y0,W,30)}
// 7. ruang bank kecil 1999
function L_bank99(c){kotak(c,0,0,W,1230,'#efe6cc',['#fbf5e0','#d9ccac']);c.fillStyle='#dcd0b4';c.fillRect(0,0,W,120);for(const x of[150,540,930]){c.fillStyle='#fffbe6';c.fillRect(x-110,46,220,34)}
  // jendela tinggi di kiri
  c.fillStyle='#6d7f88';c.fillRect(40,230,300,620);c.save();c.beginPath();c.rect(58,248,264,584);c.clip();c.drawImage(langit([[0,'#6fb8e0'],[.6,'#d6ecdf'],[1,'#fbf2cc']],0,5),20,160,600,600);seed(6);rimbun(c,[...Array(22)].map((_,i)=>[50+i*14,820-R(170),R(36,60)]),HIJAU,10,.8);c.restore();c.fillStyle='#6d7f88';c.fillRect(183,248,14,584);c.fillRect(58,540,264,12);
  // loket kaca dan meja kasir
  c.fillStyle='#8fb3bc';c.fillRect(400,420,680,390);for(let i=0;i<3;i++){c.fillStyle=lg(c,0,440,0,800,[[0,'#cfe6e6'],[1,'#a4c8cc']]);c.fillRect(416+i*226,440,206,350);B_(c,[[440+i*226,440],[500+i*226,440],[450+i*226,790],[416+i*226,790]],'rgba(255,255,255,.4)');c.fillStyle='#5a7480';c.fillRect(490+i*226,730,70,60)}
  kotak(c,380,790,720,440,'#a8703f',['#c28a54','#855430']);c.fillStyle='#d9b27a';c.fillRect(366,776,740,34);for(let i=0;i<4;i++){c.strokeStyle='#6a4028';c.lineWidth=6;c.strokeRect(404+i*176,860,150,320)}
  el(c,740,270,62,62,'#fbf6e4','#5a4a44',9);c.fillStyle='#3a3034';c.fillRect(736,222,7,50);c.fillRect(740,268,34,6);
  rr(c,60,1010,120,200,14,'#b8604a');seed(9);rimbun(c,[[120,900,70],[80,960,56],[160,960,56]],HIJAU,10,.8);lantaiL(c,1230,'#e6dfcc','#b9c4bc')}
// 8. pabrik kecil, awal 1970-an
function L_pabrik(c){kotak(c,0,0,W,1220,'#c9d2c4',['#dfe6d2','#a4b0a8']);for(let i=0;i<4;i++){c.fillStyle='#6f7f80';c.fillRect(0,60+i*66,W,10);}for(let i=0;i<7;i++)B_(c,[[i*180-30,60],[i*180-10,60],[i*180+150,268],[i*180+130,268]],'#7d8c8c');
  for(let i=0;i<3;i++){const x=50+i*345;c.fillStyle='#5f6f74';c.fillRect(x-12,330,314,380);c.save();c.beginPath();c.rect(x,342,290,356);c.clip();c.drawImage(langit([[0,'#8fcfe8'],[.6,'#e6f2dc'],[1,'#fff2c4']],0,5+i),x-60,240,520,520);c.restore();c.fillStyle='#5f6f74';for(const k of[1,2])c.fillRect(x+k*97-5,342,10,356);for(const k of[1,2,3])c.fillRect(x,342+k*89-4,290,8)}
  // tangki, pipa, mesin
  c.strokeStyle='#b4793e';c.lineWidth=26;c.beginPath();c.moveTo(-20,780);c.lineTo(760,780);c.lineTo(760,900);c.stroke();rr(c,640,800,240,420,60,'#a9b6b8');c.fillStyle='rgba(255,255,255,.4)';c.fillRect(672,840,30,340);el(c,760,880,34,34,'#fbf2d8','#4a5458',8);rr(c,40,860,330,360,24,'#5f8f8a');kotak(c,66,900,278,120,'#466f6e');for(let i=0;i<3;i++)el(c,110+i*90,1100,26,26,['#d9553f','#e2b04a','#6fa64a'][i],'#2c4a4a',6);rr(c,900,960,220,260,20,'#c98f4a');
  c.fillStyle='#7d8a86';c.fillRect(0,1200,W,24);tanahL(c,1220,['#9a9c98','#b9b8ae','#cfcbbb','#868a88'],8);B_(c,[[60,1224],[1020,1224],[1140,1330],[-60,1330]],'rgba(255,246,206,.3)')}
// 9. kantor direksi, 1984
function L_kantor84(c){kotak(c,0,0,W,1230,'#8a5a3a',['#a06e48','#6d4630']);for(let i=0;i<8;i++){c.fillStyle='rgba(50,26,20,.45)';c.fillRect(i*150-6,0,8,1230)}c.fillStyle='#e9dfc4';c.fillRect(0,0,W,90);
  c.fillStyle='#4a3026';c.fillRect(330,250,680,600);c.save();c.beginPath();c.rect(352,272,636,556);c.clip();c.drawImage(langit([[0,'#6fb8e0'],[.6,'#d6ecdf'],[1,'#fbf2cc']],0,9),260,180,820,700);seed(3);for(let i=0;i<9;i++){const h=R(120,330),x=340+i*74;c.fillStyle=['#b9c4c8','#d2c4ac','#a4b4be'][i%3];c.fillRect(x,830-h,66,h);c.fillStyle='rgba(60,80,100,.4)';for(let r=0;r<h/34-1;r++)for(let k=0;k<3;k++)c.fillRect(x+8+k*19,840-h+r*34,11,16)}rimbun(c,[...Array(24)].map((_,i)=>[350+i*28,836-R(50),R(26,44)]),HIJAU,9,.8);c.restore();c.fillStyle='#4a3026';c.fillRect(662,272,16,556);
  for(const[x,s]of[[300,1],[1040,-1]])for(let i=0;i<4;i++)B_(c,[[x+s*i*18,220],[x+s*(i+1)*18,220],[x+s*(i+1)*15,900],[x+s*i*15,900]],i%2?'#b5483e':'#98382f');c.fillStyle='#c9a24a';c.fillRect(280,206,780,16);
  // rak buku dan globe
  kotak(c,30,330,220,900,'#5f3b28',['#7a4e34']);seed(5);for(let r=0;r<5;r++){c.fillStyle='#2f1e18';c.fillRect(46,352+r*170,188,146);for(let i=0;i<8;i++){const h=R(90,132);c.fillStyle=['#b5483e','#3f7f86','#d9a84a','#5f8f4a','#e2d6b8'][R(5)|0];c.fillRect(50+i*23,498+r*170-h,20,h)}}
  rr(c,900,1020,130,200,14,'#3f7f86');rimbun(c,[[965,900,80],[915,960,60],[1015,960,60]],HIJAU,10,.8);c.fillStyle='#8f3a38';c.fillRect(0,1230,W,H);tanahL(c,1230,['#8f3a38','#a84a42','#b8584a','#7a3034'],6);c.strokeStyle='#e2b45c';c.lineWidth=12;c.beginPath();c.moveTo(0,1290);c.lineTo(W,1290);c.stroke()}
// 10. studio pelukis iklan, 1970-an
function L_studio72(c){kotak(c,0,0,W,1230,'#e9d3a4',['#f6e6bf','#c9ae80']);kotak(c,0,960,W,270,'#c98f5c',['#dca670','#a87246']);c.fillStyle='#8a5c3c';c.fillRect(0,948,W,16);
  c.fillStyle='#6a4a38';c.fillRect(560,220,460,560);c.save();c.beginPath();c.rect(584,244,412,512);c.clip();c.drawImage(langit([[0,'#8fcfe8'],[.6,'#e6f2dc'],[1,'#fff2c4']],0,5),520,140,620,620);seed(4);rimbun(c,[...Array(24)].map((_,i)=>[590+i*18,750-R(150),R(36,64)]),HIJAU,10,.8);c.restore();c.fillStyle='#6a4a38';c.fillRect(782,244,16,512);c.fillRect(584,480,412,14);B_(c,[[600,760],[990,760],[760,1920],[220,1920]],'rgba(255,240,180,.2)');
  // lukisan pemandangan di dinding, kanvas bersandar, meja cat
  const lk=(x,y,w,h,P)=>{c.fillStyle='#7a5038';c.fillRect(x-12,y-12,w+24,h+24);c.fillStyle=lg(c,0,y,0,y+h,P);c.fillRect(x,y,w,h);el(c,x+w*.7,y+h*.3,w*.1,w*.1,'#fff2c4')};lk(60,250,200,150,[[0,'#8fcfe8'],[.6,'#ffe2a4'],[1,'#5b8f3e']]);lk(300,210,170,220,[[0,'#f6b48a'],[.6,'#d95a4e'],[1,'#4a3a66']]);lk(90,480,300,200,[[0,'#cfe8e6'],[.5,'#6fb4c6'],[1,'#e2b45c']]);
  for(const[x,h,f]of[[30,360,'#f6efe0'],[110,300,'#d9e2d0'],[930,330,'#f6efe0']]){c.save();c.translate(x,1230);c.rotate(-.06);c.fillStyle='#8a5c3c';c.fillRect(-8,-h-8,206,h+8);c.fillStyle=f;c.fillRect(4,-h+4,182,h-16);c.restore()}
  kotak(c,470,1010,380,26,'#8a5c3c');c.fillStyle='#6a4430';c.fillRect(490,1036,20,194);c.fillRect(810,1036,20,194);seed(8);for(let i=0;i<6;i++){const x=492+i*58,h=R(50,86);rr(c,x,1010-h,44,h,8,['#d9553f','#3f8f86','#e2b04a','#f6efe0','#4a6f94','#b8604a'][i]);if(i%2==0)for(let k=0;k<4;k++){c.strokeStyle='#a5764a';c.lineWidth=5;c.beginPath();c.moveTo(x+10+k*8,1010-h);c.lineTo(x+4+k*13,1010-h-R(50,90));c.stroke()}}
  c.fillStyle='#a87246';c.fillRect(0,1230,W,H);for(let i=0;i<9;i++){const y=1230+Math.pow(i/9,1.5)*690;c.fillStyle=i%2?'#b8804f':'#9c683e';c.fillRect(0,y,W,140);c.fillStyle='rgba(60,34,26,.4)';c.fillRect(0,y,W,5)}seed(12);for(let i=0;i<16;i++)el(c,R(W),R(1280,1860),R(10,30),R(4,10),['#d9553f','#3f8f86','#e2b04a','#4a6f94'][i%4])}
