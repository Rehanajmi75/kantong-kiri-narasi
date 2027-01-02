// ===== Short 64 kerikil rel. Pak Kantong di rel kereta pinggir sawah. Rel, kereta, mesin, dan gerbong dari ../pustaka/pk.js, rekaan tanpa merek =====
const kn7=(x,y,a=.5,p='open',b=46)=>({x,y,a,p,b}),kl7=(x,y,a=-.5,p='open',b=-56)=>({x,y,a,p,b,f:-1});
const di7=(c,x,y,s,f,r=0)=>{if(s<=.01)return;c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);f(c);c.restore()};
const RK=(c,t,o,pk,f)=>{const z=o.z||1;c.save();if(z!=1){c.translate(480,1400);c.scale(z,z);c.translate(-480,-1400)}PUS.relKereta(c,t,o);f&&f.blk&&f.blk(c);if(pk)pki(c,t,pk.px||235,-60,1,{bicara:1,yaw:-.18,...pk});f&&f.dpn&&f.dpn(c);c.restore()};
// letak benda di tangan kiri layar Pak (px 235, pz -60)
const tgn7=(x,y,px=235)=>{PUS.kamRel();const q=P3(px,-345,-60);return[q[0]+x*q[2],q[1]+y*q[2],q[2]]};
const krt=t=>c=>PUS.keretaDepan(c,t);
const sinar7=(c,x,y,r0,r1)=>{for(const a of[-2.6,-2.1,-1.6,-1.1,-.6])for(const[f,l]of[[INK,14],['#ffd23c',8]])pth(c,`M${x+Math.cos(a)*r0} ${y+Math.sin(a)*r0} L${x+Math.cos(a)*r1} ${y+Math.sin(a)*r1}`,null,f,l)};
const pnh=(c,x0,y0,x1,y1,f='#ffd23c',l=16)=>{const a=Math.atan2(y1-y0,x1-x0),h=34;for(const[g,w]of[[INK,l+12],[f,l]])pth(c,`M${x0} ${y0} L${x1} ${y1} M${x1} ${y1} L${x1-Math.cos(a-.6)*h} ${y1-Math.sin(a-.6)*h} M${x1} ${y1} L${x1-Math.cos(a+.6)*h} ${y1-Math.sin(a+.6)*h}`,null,g,w)};
const kunciBatu=(c,x,y,s,t,g=0)=>{if(s<=.01)return;c.save();c.translate(x,y);c.scale(s,s);el(c,8,10,206,206,'rgba(40,24,30,.35)');el(c,0,0,200,200,'#8a8288',INK,11);c.save();c.beginPath();c.arc(0,0,194,0,TAU);c.clip();c.fillStyle='#4a444c';c.fillRect(-200,-200,400,400);[[-92,-96,1.3,.2,0],[34,-112,1.35,1.1,1],[138,-50,1.25,2.2,2],[-136,12,1.3,2.7,1],[-22,-4,1.5,.5,2],[104,50,1.35,1.9,0],[-84,112,1.4,.9,0],[40,120,1.4,2.6,1],[150,146,1.1,.3,2],[-176,110,1.1,1.4,2]].forEach(([a,b,q,r,i],n)=>PUS.batuSudut(c,a+(n%2?1:-1)*g,b,q*1.02,r,i,n));c.restore();c.restore()};
ADEGAN=[
// 0 dua batang besi di atas tanah
(c,t)=>{const b=w('rel');RK(c,t,{z:mix(1,1.06,ss(t,0,4)),bantal:0},{...(t<b-.1?POSE.tunjukKiri():POSE.bukaDua(t)),brow:1,look:t<b-.1?[-.5,.2]:[0,.05]});
  kar(c,540,470,1-ss(t,b-.45,b-.3),-.02,[['CUMA DUA BESI',70,C_],['DI ATAS TANAH?',110,M_]],{w:860});kar(c,540,470,pop(t,b-.28),.02,[['UDAH PUNYA',70,C_],['REL!',160,H_]],{w:600})},
// 1 kereta berat, rel amblas
(c,t)=>{const a=w('berat'),b=w('amblas'),k=ss(t,b-.15,b+.2);PUS.relPotong(c,t,{bantal:0,turun:58*k,goyang:goy(t,26)*(t>a?3:0),kereta:c=>{const s=mix(.5,1,ss(t,-.2,a-.2));c.scale(s,s);PUS.keretaDepan(c,t)},akar:k>0?(c,G,T)=>{}:0});
  {const G=PUS.GR,T=PUS.TR;if(k>0){for(const m of[-1,1])pth(c,`M${T+m*130-70} ${G} Q${T+m*130-36} ${G+70*k} ${T+m*130} ${G+70*k} Q${T+m*130+36} ${G+70*k} ${T+m*130+70} ${G}Z`,'#5a3619',INK,7);for(const m of[-1,1]){di7(c,T+m*130,G+58*k,1,c=>pth(c,'M-34 0 L-34 -12 L-9 -20 L-9 -48 L-20 -54 L-20 -72 L20 -72 L20 -54 L9 -48 L9 -20 L34 -12 L34 0Z','#9a6a56',INK,7));pth(c,`M${T+m*130-74} ${G} q-26 -24 -52 -2 M${T+m*130+74} ${G} q26 -24 52 -2`,'#a8713f',INK,7)}}}
  PUS.pakPotong(c,t,848,.75,t>b-.15?{...POSE.panik(t),brow:-.5,look:[-.6,.2]}:{...POSE.jelaskan(t),look:[-.5,0]});
  kar(c,540,445,pop(t,.0)*(1-ss(t,b-.3,b-.15)),-.02,[['KERETANYA',70,C_],['BERAT!',140,M_]],{w:680});kar(c,540,445,pop(t,b-.13),.02,[['RELNYA',70,C_],['AMBLAS',146,M_]],{w:680})},
// 2 bantalan
(c,t)=>{const a=w('balok'),b=w('Ini');RK(c,t,{z:1.03,bantal:cl((t-a+.5)/(b-a+.2))},{...(t<b-.1?POSE.tunjukKiri():POSE.jelaskan(t)),brow:.8,look:t<b-.1?[-.5,.25]:[0,.05]});
  kar(c,540,470,pop(t,.0)*(1-ss(t,b-.25,b-.1)),-.02,[['PASANG BALOK',88,C_],['MELINTANG',112,H_]],{w:780});kar(c,540,470,pop(t,b-.08),.02,[['INI NAMANYA',70,C_],['BANTALAN',138,M_]],{w:800})},
// 3 beban kebagi, tapi geser
(c,t)=>{const a=w('kebagi'),b=w('geser'),g=t>b-.5?goy(t,11)*26:0;PUS.relPotong(c,t,{geser:g,kereta:krt(t),akar:(c,G,T)=>{const k=ss(t,a-.5,a)*(1-ss(t,b-.6,b-.4));if(k>.02)for(let i=-2;i<=2;i++)pnh(c,T+i*100,G+36,T+i*116,G+36+120*k)}});
  if(t>b-.5){pnh(c,PUS.TR-270,1480,PUS.TR-345,1480,'#ff8a5a');pnh(c,PUS.TR+270,1480,PUS.TR+345,1480,'#ff8a5a')}
  PUS.pakPotong(c,t,848,.75,t>b-.5?{...POSE.angkat,...POSE.bukaDua(t),brow:-.5,look:[-.5,.25]}:{...POSE.jelaskan(t),look:[-.5,.1]});
  kar(c,540,445,pop(t,.0)*(1-ss(t,b-.8,b-.65)),-.02,[['BEBANNYA',70,C_],['KEBAGI',140,H_]],{w:680});kar(c,540,445,pop(t,b-.62),.02,[['TAPI BALOKNYA',70,C_],['MASIH GESER',112,M_]],{w:800})},
// 4 timbun batu
(c,t)=>{const a=w('batu'),[x,y,s]=tgn7(-252,-150+goy(t,3)*6);RK(c,t,{z:1.03,batu:1,isi:ss(t,-.1,a+.15)},{R:kn7(-236,-96+goy(t,3)*6,-1.45,'grip',40),L:kl7(222,-60),brow:1,look:[-.4,0]},{blk:c=>PUS.batuBulat(c,x,y,1.5*s,.1)});
  kar(c,540,470,pop(t,.0),-.02,[['TIMBUN PAKAI',72,C_],[t>a-.15?'BATU!':'...',150,H_]],{w:740})},
// 5 batu kali bulat menggelinding
(c,t)=>{const a=w('bulat'),b=w('menggelinding'),k=cl((t-b+.35)/1.1);PUS.relPotong(c,t,{batu:mix(1,.62,ss(k,0,.7)),bulat:1,geser:goy(t,17)*5*(k>0&&k<1?1:0),kereta:0});
  {const G=PUS.GR,T=PUS.TR;if(k>0)for(let i=0;i<13;i++){seed(i+40);const m=i%2?1:-1,d=R(0,.35),u=cl((k-d)/.62);if(u<=0)continue;const x0=T+m*R(150,300),x1=T+m*R(390,m>0?560:366),y0=G-150,x=mix(x0,x1,u),y=mix(y0,G-26,u*u)-Math.abs(Math.sin(u*9))*22*(1-u);PUS.batuBulat(c,x,y,.62,u*7*m,i)}}
  PUS.pakPotong(c,t,t>b-.35?872:848,.75,t>b-.35?{...POSE.panik(t),brow:1.2,round:1,look:[-.5,.4]}:{R:kn7(-232,-80,-1.45,'grip',40),L:kl7(222,-60),look:[-.5,-.1]});
  if(t<b-.35){const s=.75*1.057,x=848+(-250)*s,y=PUS.GR+18-345*s+(-150)*s;PUS.batuBulat(c,x,y,1.35*s*pop(t,.05),.1)}
  kar(c,540,470,pop(t,.0)*(1-ss(t,b-.5,b-.35)),-.02,[['BATU KALI',74,C_],[t>a-.15?'YANG BULAT':'...',116,H_]],{w:780});kar(c,540,470,pop(t,b-.33),.02,[['MALAH',70,C_],['MENGGELINDING',104,M_]],{w:860})},
// 6 batu dipecah = gambar kunci
(c,t)=>{const a=w('dipecah'),b=w('tajam'),d=w('ngunci'),[x,y,s]=tgn7(-250,-330+goy(t,3)*6),k=ss(t,a-.05,a+.15);
  RK(c,t,{batu:2,z:mix(1,1.04,ss(t,0,4)),kereta:2700},{yaw:-.2,pit:.05,tilt:.03,brow:1,look:[-.5,-.12],R:kn7(-232,-262+goy(t,3)*6,-1.4,'grip',40),L:kl7(216,-78,.3,'open',-54)},{blk:c=>{k<.5?PUS.batuBulat(c,x+goy(t,40)*4*(t>a-.3?1:0),y,1.6*s,.1):PUS.batuSudut(c,x,y,1.6*s*(1+.18*(1-ss(t,a,a+.3))),.12,0,2)},
    dpn:c=>{if(t>a-.02&&t<a+.5)for(let i=0;i<8;i++){const g=i/8*TAU+.3,u=(t-a)/.5;PUS.batuSudut(c,x+Math.cos(g)*(70+150*u),y+Math.sin(g)*(60+110*u)+120*u*u,.34*(1-u*.5),g+u*4,i,i)}if(t>b-.1)sinar7(c,x,y,138,138+38*pop(t,b-.1))}});
  kunciBatu(c,250,1560,pop(t,d-.3),t,8*(1-ss(t,d-.1,d+.1)));
  kar(c,540,470,pop(t,.0)*(1-ss(t,b-.3,b-.15)),-.02,[['BATUNYA',72,C_],[t>a-.15?'DIPECAH DULU':'...',108,M_]],{w:820});kar(c,540,470,pop(t,b-.13),.02,[['SUDUTNYA TAJAM',74,C_],[t>d-.2?'SALING NGUNCI':'...',106,H_]],{w:840})},
// 7 balas
(c,t)=>{const a=w('balas');PUS.relPotong(c,t,{batu:1,kereta:krt(t)});PUS.pakPotong(c,t,848,.75,{...POSE.tunjukKiri(),brow:1,look:t<a?[-.5,.2]:[0,.05]});pnh(c,610,1150,575,1262);
  kar(c,540,445,pop(t,-.05),.02,[['INI NAMANYA',72,C_],[t>a-.15?'BALAS':'...',160,M_]],{w:720})},
// 8 hujan, air ngumpul
(c,t)=>{const a=w('tanah'),b=w('ngumpul'),k=ss(t,a-.5,b+.1);PUS.relPotong(c,t,{bantal:1,kereta:0,turun:16*k});gelapkan(c,.2);{const G=PUS.GR,h=64*k;if(k>0){c.save();c.beginPath();c.moveTo(-10,G+12);c.lineTo(-10,G-h);for(let x=-10;x<=W+20;x+=30)c.lineTo(x,G-h+Math.sin(x*.03+t*5)*5);c.lineTo(W+20,G+12);c.closePath();c.fillStyle='rgba(86,160,196,.72)';c.fill();c.strokeStyle='#2c6a8a';c.lineWidth=5;c.stroke();c.restore();c.fillStyle=`rgba(50,30,16,${.45*k})`;c.fillRect(0,G+6,W,90)}}
  PUS.pakPotong(c,t,848,.75,{...(t>a?POSE.bukaDua(t):POSE.panik(t)),brow:-.5,look:[-.5,.25]});hujan(c,t,1,PUS.GR);if(k>0)for(let i=0;i<12;i++){const u=(t*2.2+i*.37)%1,x=(i*191+((t*2.2+i*.37)|0)*83)%W;el(c,x,PUS.GR-62*k,8+u*34,3+u*8,null,`rgba(235,250,255,${1-u})`,4)}
  kar(c,540,445,pop(t,.0)*(1-ss(t,a-.5,a-.35)),-.02,[['TERUS',66,C_],['HUJAN DERAS',116,H_]],{w:780});kar(c,540,445,pop(t,a-.33),.02,[['DI TANAH, AIRNYA',72,C_],[t>b-.15?'NGUMPUL':'...',140,M_]],{w:800})},
// 9 lewat sela batu
(c,t)=>{const a=w('langsung');PUS.relPotong(c,t,{batu:1,kereta:0});gelapkan(c,.14);const G=PUS.GR,T=PUS.TR;hujan(c,t,1,G-150);
  for(let i=0;i<30;i++){seed(i+90);const x0=T+R(-300,300),v=(t*1.05+R(1))%1,m=x0<T?-1:1;let x,y;if(v<.55){const u=v/.55;x=x0+Math.sin(u*9+i)*10;y=mix(G-172,G-16,u)}else{const u=(v-.55)/.45;x=x0+m*u*(m>0?330:300);y=G-14+u*6}c.save();c.translate(x,y);pth(c,'M0 -20 C10 -6 13 2 13 8 A13 13 0 0 1 -13 8 C-13 2 -10 -6 0 -20Z','#5fc0f0','#14466a',5);el(c,-4,6,3,5,'#fff');c.restore()}
  const k=pop(t,a-.2);if(k>.02){pnh(c,T+300,G+60,T+300+120*k,G+60,'#5fc0f0');pnh(c,T-180,G+60,T-180-120*k,G+60,'#5fc0f0')}
  PUS.pakPotong(c,t,848,.75,{...POSE.tunjukKiri(),brow:.9,look:[-.5,.2]});
  kar(c,540,470,pop(t,.0),-.02,[['LEWAT SELA BATU',74,C_],[t>a-.15?'LANGSUNG TURUN':'...',100,H_]],{w:880})},
// 10 rumput dan akar
(c,t)=>{const a=w('susah'),b=w('akar');PUS.relPotong(c,t,{batu:1,kereta:0,akar:(c,G,T)=>{const k=ss(t,-.1,a+.3);seed(31);for(const[x,s]of[[772,.9],[975,1.25],[1045,1.05]]){for(let i=-2;i<=2;i++){const l=R(110,200)*s*k,e=i*22+R(-8,8);for(const[f,w]of[['#3a2414',11],['#f0dcae',6]])pth(c,`M${x+i*6} ${G} q${i*10} ${l*.5} ${e} ${l}`,null,f,w)}}}});
  const G=PUS.GR,T=PUS.TR;PUS.pakPotong(c,t,848,.75,{...POSE.jelaskan(t),brow:.7,look:[-.4,.25]});for(const[x,s]of[[772,.9],[975,1.25],[1045,1.05]])for(const i of[-2,2,-1,1,0])pth(c,`M${x+i*9-12} ${G+2} Q${x+i*14-10} ${G-50*s} ${x+i*26+goy(t,2,x)*5} ${G-(112-Math.abs(i)*18)*s} Q${x+i*18+12} ${G-46*s} ${x+i*9+12} ${G+2}Z`,i%2?'#5fa03e':'#8fcf58',INK,5);
  silang(c,T,G-300,pop(t,a-.1),74);{const u=pop(t,.15);di7(c,T,G-176,u*(t>a?1.2:1.5),c=>{for(let i=-1;i<=1;i++)pth(c,`M${i*12-5} 4 Q${i*16} -40 ${i*30} -78 Q${i*18+8} -36 ${i*12+6} 4Z`,t>a?'#c9b25a':'#7fbf4e',INK,5)})}
  kar(c,540,445,pop(t,.0)*(1-ss(t,b-.75,b-.6)),-.02,[['RUMPUT',74,C_],[t>a-.15?'SUSAH TUMBUH':'...',104,H_]],{w:800});kar(c,540,445,pop(t,b-.58),.02,[['TANAHNYA NGGAK',70,C_],['DIGEMBURIN AKAR',90,H_]],{w:860})},
// 11 batunya turun lagi
(c,t)=>{const a=w('turun'),b=w('kedorong'),k=ss(t,a-.4,a+.5);PUS.relPotong(c,t,{batu:1,turun:64*k,goyang:goy(t,24)*4,kereta:krt(t)});const G=PUS.GR,T=PUS.TR;if(k>.05){pnh(c,T-180,G+40,T-180,G+40+96*k);pnh(c,T+180,G+40,T+180,G+40+96*k)}
  PUS.pakPotong(c,t,848,.75,{...(t>a?POSE.bukaDua(t):POSE.jelaskan(t)),brow:t>a?-.5:.5,look:[-.5,.15]});
  kar(c,540,445,pop(t,.0),-.02,[['LAMA-LAMA BATUNYA',70,C_],[t>a-.15?'TURUN LAGI':'...',116,M_]],{w:860})},
// 12 mesin pecok
(c,t)=>{const a=w('mecokin'),b=w('padat'),n=ss(t,a-.25,a),k=ss(t,a,b);PUS.relPotong(c,t,{batu:1,turun:64*(1-k),goyang:n*goy(t,40)*2,kereta:c=>PUS.mesinPecok(c,t,n*(.8+.2*goy(t,5)))});const G=PUS.GR,T=PUS.TR;if(n>.5){seed((t*12|0)+3);for(let i=0;i<7;i++)PUS.batuSudut(c,T+R(-330,330),G-170-R(10,70),.3,R(TAU),i,i)}
  PUS.pakPotong(c,t,848,.75,{...(t>b-.15?{...POSE.sorak(t),brow:1}:{...POSE.tunjukKiri(),brow:.9}),look:[-.5,0]});
  kar(c,540,445,pop(t,.0)*(1-ss(t,a-.3,a-.15)),-.02,[['ADA KERETA',74,C_],['KHUSUS',140,H_]],{w:700});kar(c,540,445,pop(t,a-.13),.02,[['MECOKIN BATUNYA',72,C_],[t>b-.15?'SAMPAI PADAT':'...',108,M_]],{w:840})},
// 13 selamat
(c,t)=>{const a=w('lurus'),b=w('goyang');RK(c,t,{batu:2,z:1.02,kereta:mix(2700,760,ss(t,-.2,3.4))},{...POSE.sorak(t),...EKSPRESI.senang});if(t>a-.1)konfeti(c,t,a-.1);
  kar(c,540,470,pop(t,.0),-.02,[['RELMU LURUS',t>b-.5?74:120,t>b-.5?C_:H_],[t>b-.5?'NGGAK GOYANG!':' ',108,M_]],{w:820})},
// 14 tim
(c,t)=>{const a=w('tim A'),b=w('tim B');PUS.gerbongDalam(c,t);const lk=t<a?[0,.05]:t<b?[-.6,.05]:[-.2,.35];PUS.kamRel();c.save();c.translate(862-788*.84,1790-1476*.84);c.scale(.84,.84);pki(c,t,235,-60,1,{bicara:1,yaw:-.1,...(t<a?POSE.bukaDua(t):t<b?POSE.tunjukKiri():{...POSE.tunjukBawah(),L:kl7(228,-60)}),look:lk,brow:.9});c.restore();
  const p=pop(t,a-.05),q=pop(t,b-.05);kar(c,540,420,pop(t,-.05)*(1-ss(t,a-.2,a-.08)),-.02,[['DI KERETA KAMU...',90,C_]]);kar(c,230,420,p,-.04,[['TIM A',116,M_]]);kar(c,800,420,q,.04,[['TIM B',116,H_]]);kar(c,232,1560,p,-.03,[['JENDELA',60,M_]]);kar(c,545,1690,q,.03,[['LORONG',60,H_]])},
// 15 penutup
(c,t)=>{const f=pop(t,w('Follow')-.1);RK(c,t,{batu:2,z:1.03,kereta:1700},{...POSE.lambai(t),...EKSPRESI.senang});kar(c,540,470,pop(t,-.05)*(f>0?0:1),-.03,[['TIM A atau TIM B?',94,M_]]);kar(c,540,470,f,-.03,[['FOLLOW',62,C_],['Kantong Kiri',104,M_]],{f:'#ffe9a8'})}];
