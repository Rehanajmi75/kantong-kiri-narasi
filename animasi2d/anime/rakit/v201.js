// ===== Short 201 Desember artinya sepuluh (Trivia Receh). Pak Kantong di kota malam dan di Romawi kuno =====
const kn2=(x,y,a=.5,p='open',b=46)=>({x,y,a,p,b}),kl2=(x,y,a=-.5,p='open',b=-56)=>({x,y,a,p,b,f:-1});
const di2=(c,x,y,s,f,r=0)=>{if(s<=.01)return;c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);f(c);c.restore()};
const EMAS='#ffd23c',BATA='#c8483a',HJ='#3f8f86',BR='#3f7fae',UNG='#8a5a9a';
// kalender dinding: bulan, angka besar, nomor; asal di tengah
const kalB=(c,x,y,s,bl,tg,o={})=>di2(c,x,y,s,c=>{rr(c,-206,-218,432,470,26,'rgba(20,12,30,.4)');rr(c,-216,-230,432,470,26,'#fffaf0',INK,11);pth(c,'M-216 -100 L-216 -204 Q-216 -230 -190 -230 L190 -230 Q216 -230 216 -204 L216 -100Z',o.f||BATA,INK,11);for(const X of[-130,0,130])rr(c,X-13,-262,26,62,12,'#d5dde2',INK,7);hrf(c,bl,0,-122,o.u||82,'#fffaf0');hrf(c,''+tg,0,158,o.v||270,o.w||N_);if(o.isi)o.isi(c);if(o.lipat)pth(c,'M216 170 L216 214 Q216 240 190 240 L146 240 Q196 226 216 170Z','#e6d8bd',INK,7)},o.r||0);
// kembang api: u 0..1
const FC=[['#ffd23c','#fff3b8'],['#ff7a6a','#ffd2c8'],['#7be0d2','#dffaf5'],['#ff9fd0','#ffe2f0']];
const kapi=(c,x,y,r,u,k=0)=>{if(u<=0||u>=1)return;const[f,g]=FC[k%4],e=1-(1-u)**3,al=Math.min(1,(1-u)*2.2);c.save();c.globalCompositeOperation='screen';el(c,x,y,r*1.2,r*1.2,rg(c,x,y,4,r*1.2,[[0,`rgba(255,220,150,${.42*al})`],[1,'rgba(255,190,120,0)']]));c.restore();c.save();c.globalAlpha=al;c.lineCap='round';for(let q=0;q<3;q++){const n=[22,15,9][q],R0=r*[1,.68,.38][q];for(let i=0;i<n;i++){const a=i/n*TAU+q*.2,a1=R0*e,a0=R0*Math.max(0,e-.3),dy=u*u*46;pth(c,`M${x+Math.cos(a)*a0} ${y+Math.sin(a)*a0+dy*.6} L${x+Math.cos(a)*a1} ${y+Math.sin(a)*a1+dy}`,null,q==1?g:f,[9,7,6][q]);el(c,x+Math.cos(a)*a1,y+Math.sin(a)*a1+dy,[8,6,5][q],[8,6,5][q],g)}}c.restore()};
const pesta=(c,t)=>{for(const[x,y,r,d,k]of[[170,330,230,0,0],[905,300,210,.55,1],[560,560,170,1.05,2],[300,640,150,1.5,3],[840,640,160,.25,2]])kapi(c,x,y,r,((t+d+.62)%2.1)/1.5,k)};
const kota2=(c,t,o={})=>{PUS.malamKota(c,t,{a:o.a||0,ox:o.ox||0,lx:o.lx});pesta(c,t)};
// ---------- Romawi kuno: langit cerah, bukit, kuil bertiang, lantai batu
const kuil=(c,n=6)=>{ // asal tengah bawah, lebar 760, tinggi 640
  rr(c,-400,-30,800,34,4,'#d8c49a',INK,8);rr(c,-376,-62,752,34,4,'#e6d5ae',INK,8);rr(c,-340,-440,680,380,0,'#a77f58');rr(c,-70,-330,140,270,60,'#6b4632',INK,7);
  for(let i=0;i<n;i++){const x=-320+i*640/(n-1);rr(c,x-34,-436,68,374,4,lg(c,x-34,0,x+34,0,[[0,'#fff4d8'],[.55,'#f0ddb4'],[1,'#c9ab7c']]),INK,8);for(const k of[-12,8])pth(c,`M${x+k} -410 V-84`,null,'rgba(160,120,70,.55)',5);rr(c,x-46,-456,92,30,8,'#f7e8c4',INK,7);rr(c,x-46,-82,92,24,6,'#f7e8c4',INK,7)}
  rr(c,-392,-510,784,56,4,'#ecd9ae',INK,8);for(let i=0;i<13;i++)rr(c,-368+i*58,-498,24,32,2,'#c98a5a');pth(c,'M-420 -510 L0 -680 L420 -510Z','#f2e0b6',INK,9);pth(c,'M-300 -528 L0 -650 L300 -528Z','#d98a5e',INK,6);el(c,0,-576,30,30,EMAS,INK,6);pth(c,'M-442 -512 L0 -692 L442 -512',null,INK,34);pth(c,'M-442 -512 L0 -692 L442 -512',null,BATA,20)};
const cemara=(c,x,y,s)=>di2(c,x,y,s,c=>{rr(c,-9,-30,18,34,3,'#7a5236',INK,6);pth(c,'M0 -330 C54 -230 62 -110 34 -24 L-34 -24 C-62 -110 -54 -230 0 -330Z','#3f7a4a',INK,8);pth(c,'M-14 -270 C-36 -180 -38 -110 -22 -50',null,'#5f9a58',12)});
const siapR=()=>{if(ART.roma)return;seed(21);ART.roma=paint(1400,900,c=>{c.fillStyle=lg(c,0,0,0,900,[[0,'#58b0dc'],[.62,'#b8e2ea'],[1,'#fbeec6']]);c.fillRect(0,0,1400,900);for(const[x,y,k]of[[260,300,1.2],[1080,230,1.05],[760,480,.7]]){for(const[a,b,r]of[[-90,14,46],[-36,-18,64],[34,-10,58],[92,16,42]])el(c,x+a*k,y+b*k+10,r*k,r*k*.72,'#d5e6ea');for(const[a,b,r]of[[-90,8,42],[-36,-26,60],[34,-18,54],[92,10,38]])el(c,x+a*k,y+b*k,r*k,r*k*.7,'#fffdf4')}},{passes:[[13,1.2,11],[7,1,13]]});
  ART.lantai=paint(1400,1200,c=>{c.fillStyle=lg(c,0,0,0,1200,[[0,'#ecd7a6'],[1,'#c99f68']]);c.fillRect(0,0,1400,1200);const cx=700;for(let i=0;i<12;i++){const y=4+i*i*8.4;pth(c,`M0 ${y} H1400`,null,'rgba(150,105,60,.6)',2+i*.7)}for(let i=-14;i<=14;i++)pth(c,`M${cx+i*56} 0 L${cx+i*330} 1200`,null,'rgba(150,105,60,.55)',4);for(let i=0;i<160;i++)el(c,R(1400),R()**.6*1200,R(4,16),R(2,6),'rgba(255,240,200,.35)')},{passes:[[10,1.1,12],[5,1,14]]})};
const roma=(c,t,o={})=>{siapR();CAM.f=1300;CAM.hz=880;CAM.y=-560;CAM.ap=8;CAM.focus=1240;orbit(0,0,1300,0);const g=o.g||0;c.drawImage(ART.roma,-160+g*.25+goy(t,.3)*6,-10);
  c.save();c.translate(g*.4,0);for(const[y,f,a]of[[840,'#9cc4b8',60],[880,'#7fae7c',34]]){c.fillStyle=f;c.beginPath();c.moveTo(-200,1000);for(let x=-200;x<=1300;x+=40)c.lineTo(x,y+Math.sin(x*.006+a)*a*.6+Math.sin(x*.015+a)*a*.3);c.lineTo(1300,1000);c.fill()}c.restore();
  c.drawImage(ART.lantai,-160+g*.6,905);const m=o.kx===undefined?800:o.kx;c.save();c.translate(g*.7,0);cemara(c,m-470,968,.95);cemara(c,m+350,962,.8);di2(c,m,980,.8,c=>kuil(c));cemara(c,m-395,986,.7);c.restore()};
// lempeng batu nama bulan + nomor
const lempeng=(c,x,y,s,nm,no,o={})=>di2(c,x,y,s,c=>{const L=o.l||470;rr(c,-L/2+8,-52,L,120,16,'rgba(50,30,20,.35)');rr(c,-L/2,-62,L,120,16,o.f||'#fff3d6',INK,9);pth(c,`M${-L/2+18} -44 H${L/2-20}`,null,'rgba(255,255,255,.7)',7);let u=o.u||66;c.font=`800 ${u}px Baloo`;while(c.measureText(nm).width>L-150){u-=2;c.font=`800 ${u}px Baloo`}hrf(c,nm,-L/2+30,-2+u*.33,u,o.w||N_,null,0,'left');if(no!==undefined&&no!==''){const X=L/2-62;el(c,X,-2,50,50,o.nf||BATA,INK,8);hrf(c,''+no,X,(''+no).length>1?20:23,(''+no).length>1?60:68,'#fffaf0')}if(o.atas)o.atas(c,L)},o.r||0);
// Raja Numa: raja Romawi tua berjanggut, asal tengah bawah, tinggi sekitar 700
const numa=(c,t,o={})=>{const g=goy(t,1.6)*5,kd=(t*.7+.3)%2.6<.1;el(c,10,4,190,26,'rgba(50,30,20,.35)');
  pth(c,'M-120 0 C-150 -160 -132 -330 -96 -392 L96 -392 C132 -330 150 -160 120 0 Q0 26 -120 0Z','#fdf6e6',INK,10);for(const x of[-60,-14,34,78])pth(c,`M${x} -340 Q${x*1.25-8} -170 ${x*1.2} -16`,null,'#d9cdb2',7);
  for(const m of[-1,1]){el(c,m*46,6,42,20,'#a9683c',INK,7)}
  // tangan kiri layar turun, kanan menunjuk ke lempeng
  const ln=(d,k)=>{pth(c,d,null,INK,58);pth(c,d,null,k,41)};ln('M-96 -350 Q-156 -270 -140 -196','#fdf6e6');el(c,-82,-338,34,42,'#fdf6e6');el(c,-138,-180,29,29,'#e0a878',INK,8);
  pth(c,'M-104 -388 C-40 -350 60 -250 128 -70 L122 0 Q96 10 70 8 C40 -150 -50 -280 -124 -318Z',UNG,INK,9);pth(c,'M-96 -366 C-20 -320 70 -210 116 -60',null,EMAS,10);
  const hx=150,hy=-470+g*2;ln(`M92 -346 Q172 -350 ${hx} ${hy+36}`,'#fdf6e6');el(c,74,-342,36,40,'#fdf6e6');el(c,hx,hy,31,31,'#e0a878',INK,8);pth(c,`M${hx+2} ${hy-20} L${hx+6} ${hy-66}`,null,INK,32);pth(c,`M${hx+2} ${hy-20} L${hx+6} ${hy-64}`,null,'#e0a878',17);
  c.save();c.translate(0,g);rr(c,-34,-440,68,70,20,'#c98f60',INK,8);
  for(const m of[-1,1])el(c,m*112,-520,22,30,'#e0a878',INK,8);
  el(c,0,-532,112,122,'#e8b588',INK,10);
  pth(c,'M-108 -520 C-116 -400 -70 -352 0 -340 C70 -352 116 -400 108 -520 C92 -476 60 -470 0 -474 C-60 -470 -92 -476 -108 -520Z','#f4f1ea',INK,9);for(const x of[-54,-18,20,56])pth(c,`M${x} -430 Q${x*.9} -396 ${x*.7} -372`,null,'#cfc8ba',6);
  pth(c,'M-58 -474 Q-30 -500 0 -482 Q30 -500 58 -474 Q28 -458 0 -468 Q-28 -458 -58 -474Z','#fffdf6',INK,6);el(c,0,-452,20,o.bicara?8+Math.abs(goy(t,9))*8:7,'#8a3a34',INK,5);
  for(const m of[-1,1]){if(kd)pth(c,`M${m*42-18} -546 q18 12 36 0`,null,INK,7);else{el(c,m*42,-548,22,25,'#fffdf6',INK,6);el(c,m*42+7,-546,10,12,'#3a2418')}pth(c,`M${m*42-26} ${-588-(m>0?4:0)} q26 -16 52 0`,null,'#f4f1ea',13)}
  pth(c,'M-4 -548 Q-20 -510 0 -504 Q16 -504 14 -512',null,INK,7);
  // rambut dan mahkota daun emas
  pth(c,'M-114 -560 C-120 -660 -60 -676 0 -676 C60 -676 120 -660 114 -560 C96 -612 60 -622 0 -622 C-60 -622 -96 -612 -114 -560Z','#f4f1ea',INK,9);for(let i=0;i<9;i++){const a=-Math.PI+.35+i*(Math.PI-.7)/8,x=Math.cos(a)*112,y=-548+Math.sin(a)*96;c.save();c.translate(x,y);c.rotate(a+Math.PI/2+(i<4?-.7:i>4?.7:0));pth(c,'M0 18 C-18 0 -14 -30 0 -44 C14 -30 18 0 0 18Z',EMAS,INK,6);c.restore()}c.restore()};
const NM=['MARET','APRIL','MEI','JUNI','QUINTILIS','SEXTILIS','SEPTEMBER','OKTOBER','NOVEMBER','DESEMBER'];
// papan batu tinggi berisi sepuluh bulan
const papan=(c,x,y,s,isi)=>di2(c,x,y,s,c=>{rr(c,-262,-478,540,1000,40,'rgba(50,30,20,.35)');pth(c,'M-272 510 L-272 -400 Q-272 -500 -160 -500 L160 -500 Q272 -500 272 -400 L272 510Z','#e9d3a4',INK,12);pth(c,'M-246 490 L-246 -392 Q-246 -474 -152 -474 L152 -474 Q246 -474 246 -392 L246 490Z',null,'#b98f58',6);isi(c)});
const pend=(c,x,y,s,f=EMAS,r=0)=>di2(c,x,y,s,c=>{for(const[q,l]of[[INK,34],[f,19]])pth(c,'M-70 0 L60 0 M24 -36 L64 0 L24 36',null,q,l)},r);
const terompet=(c,x,y,s,r,t=0)=>di2(c,x,y,s,c=>{pth(c,'M-120 -12 L70 -46 L70 46 L-120 12Z',BATA,INK,9);for(const k of[-70,-14,40])pth(c,`M${k} ${-18-(k+120)*.13} L${k+16} ${18+(k+120)*.14}`,null,EMAS,13);el(c,72,0,24,66,'#ffe9a8',INK,9);el(c,74,0,12,44,'#8f2f28');rr(c,-146,-15,34,30,8,'#fffaf0',INK,7);for(let i=0;i<5;i++){const a=-1+i*.5,l=20+Math.abs(goy(t,8,i))*18;pth(c,`M${112+Math.cos(a)*14} ${Math.sin(a)*70} l${Math.cos(a)*l} ${Math.sin(a)*l}`,null,EMAS,11)}},r);
const bantal=(c,x,y,s,t)=>di2(c,x,y,s,c=>{el(c,6,66,170,24,'rgba(20,12,30,.4)');pth(c,'M-150 -46 Q-172 -84 -122 -76 Q0 -98 122 -76 Q172 -84 150 -46 Q164 6 150 46 Q172 84 122 72 Q0 90 -122 72 Q-172 84 -150 46 Q-164 6 -150 -46Z','#dff0f4',INK,9);for(const x of[-84,-28,28,84])pth(c,`M${x} -72 Q${x*1.08} 0 ${x} 68`,null,'#8fc0d4',9);for(let i=0;i<3;i++){const u=(t*.45+i*.33)%1;c.globalAlpha=Math.sin(Math.PI*u);hrf(c,'Z',90+i*22+u*40,-100-u*150,60+i*16,'#fffaf0',INK,12)}c.globalAlpha=1});
ADEGAN=[
// 0 pembuka
(c,t)=>{const a=w('artinya'),b=w('sepuluh');kota2(c,t,{a:mix(-.02,.02,ss(t,0,3))});const PX=205,PZ=20,g=goy(t,2.4)*6;pakShadow(c,PX,PZ,1.02);const q=P3(PX,-345*1.02,PZ),s=q[2]*1.02;
  kalB(c,q[0]-385*s,q[1]-20*s+g,1.02,'DESEMBER',31,{r:-.05+goy(t,1.7)*.015,lipat:1});
  pakW(c,PX,0,PZ,1.02,{yaw:-.2+goy(t,1.1)*.04,pit:.05,tilt:.02+goy(t,1.3)*.02,mouth:Math.max(.08,env(t+MULAI[NS])),brow:1,look:t<a?[-.4,0]:[0,.05],blink:kdp(t),legs:1,R:kn2(-218,-24+g/s,-1.4,'grip',40),L:kl2(232,-130-16*Math.abs(goy(t,3)),.4,'open',-54)});
  kar(c,540,440,1,-.02,[['DESEMBER',104,C_],[t>b-.15?'ARTINYA 10':'ARTINYA ...',138,M_]],{w:760})},
// 1 kok ke-12
(c,t)=>{const b=w('dua belas');kota2(c,t+1,{a:mix(.03,-.01,ss(t,0,3))});const z=1+.05*ss(t,0,2);const PX=0,PZ=60;pak(c,t,PX,PZ,1.02,{bicara:1,yaw:goy(t,1.6)*.12,brow:1.2,look:[0,-.05],R:kn2(-230,-60+goy(t,3)*8,-.2,'open',44),L:kl2(230,-60-goy(t,3)*8,.2,'open',-54)});
  const p=pop(t,.02),q=pop(t,b-.12);di2(c,212,690,p,c=>{el(c,8,12,140,140,'rgba(20,12,30,.4)');el(c,0,0,140,140,'#fff3d6',INK,11);hrf(c,'ARTINYA',0,-46,50,C_);hrf(c,'10',0,88,150,M_)},-.06+goy(t,2)*.02);di2(c,868,690,q,c=>{el(c,8,12,140,140,'rgba(20,12,30,.4)');el(c,0,0,140,140,EMAS,INK,11);hrf(c,'BULAN KE',0,-46,50,C_);hrf(c,'12',0,88,150,H_)},.06+goy(t,2,1)*.02);
  hrf(c,'?',540,662+goy(t,4)*8,170*z,EMAS,INK,28);kar(c,540,440,p,.02,[['LAH, KOK BISA?',116,M_]])},
// 2 kalender sepuluh bulan
(c,t)=>{const a=w('sepuluh'),b=w('Maret');roma(c,t,{g:mix(20,-20,ss(t,0,6)),kx:830});papan(c,300,1080,.98,c=>{NM.forEach((n,i)=>{const p=pop(t,mix(.8,a-.1,i/9),.22),on=i==0&&t>b-.1;lempeng(c,0,-420+i*97,.82*p*(on?1+.05*Math.abs(goy(t,6)):1),n,i+1,{l:570,u:68,f:on?EMAS:'#fff3d6',nf:on?BATA:HJ})})});
  pak(c,t,268,40,.9,{bicara:1,yaw:-.16,...(t<a-.1?POSE.jelaskan(t):POSE.tunjukKiri()),look:t<a?[0,.05]:[-.45,.05]});
  if(t>b-.1){const p=pop(t,b-.1);pend(c,648+goy(t,6)*10,668,1.05*p,EMAS,Math.PI);kar(c,846,600,p,.05,[['MULAI',62,C_],['DARI SINI',62,M_]])}
  kar(c,540,440,pop(t,.05),-.02,[['KALENDER ROMAWI KUNO',60,C_],['CUMA 10 BULAN',104,M_]],{w:880})},
// 3 tujuh delapan sembilan sepuluh
(c,t)=>{const T=[w('September'),w('Oktober'),w('November'),w('Desember')],N=[w('tujuh'),w('delapan'),w('sembilan'),w('sepuluh')],z=w('Pas');roma(c,t+3,{g:mix(-20,20,ss(t,0,6)),kx:830});
  pak(c,t,292,30,.92,{bicara:1,yaw:-.16,...(t<z-.1?POSE.jelaskanKanan(t):{...POSE.sorak(t),...EKSPRESI.senang}),look:t<z-.1?[-.5,mix(-.1,.35,ss(t,T[0],T[3]))]:[0,.05]});
  ['SEPTEMBER','OKTOBER','NOVEMBER','DESEMBER'].forEach((n,i)=>{const p=pop(t,T[i]-.12);lempeng(c,318,680+i*216,1.08*p,n,t>N[i]-.1?7+i:'',{l:490,u:76,f:i==3?EMAS:'#fff3d6',nf:i==3?BATA:HJ,r:(i%2?1:-1)*.015});if(p>.5)hrf(c,['septem = 7','octo = 8','novem = 9','decem = 10'][i],318,680+122+i*216,62,'#ffe27a',INK,16)});
  kar(c,540,440,pop(t,.02),-.02,[['DARI ANGKA LATIN',92,M_]],{w:860})},
// 4 dua bulan tambahan, Raja Numa
(c,t)=>{const a=w('Januari'),b=w('Februari'),d=w('Raja');roma(c,t+5,{g:mix(20,-20,ss(t,0,6)),kx:560});pak(c,t,292,-10,.92,{bicara:1,yaw:-.18,...(t<d-.3?POSE.sorak(t):POSE.tunjukKiri()),look:[-.5,t<d-.3?-.2:.05]});
  const j=(q)=>{const u=cl((t-q+.25)/.25);return u*u};const ya=mix(-200,680,j(a)),yb=mix(-200,824,j(b));
  if(t>a-.25)lempeng(c,300,ya,1.05,'JANUARI','+1',{l:500,u:76,f:'#bfe6dc',nf:HJ,r:-.02});if(t>b-.25)lempeng(c,320,yb,1.05,'FEBRUARI','+1',{l:500,u:76,f:'#bfe6dc',nf:HJ,r:.02});
  di2(c,250-560*(1-ss(t,d-1.1,d-.55)),1590,.94,c=>numa(c,t,{}));
  const n=pop(t,d-.1);kar(c,540,1690,n,-.02,[['RAJA NUMA',96,M_],['menurut cerita Romawi',50,C_]],{w:640});
  kar(c,540,440,pop(t,.02),-.02,[['DITAMBAH',70,C_],['2 BULAN',130,H_]],{w:620})},
// 5 awal tahun pindah
(c,t)=>{const a=w('pindah'),b=w('satu'),k=ss(t,a-.05,a+.45);roma(c,t+8,{g:mix(-20,20,ss(t,0,4)),kx:800});pak(c,t,278,30,.92,{bicara:1,yaw:-.16,...POSE.tunjukKiri(),look:[-.5,mix(.25,-.15,k)]});
  lempeng(c,300,760,1.1,'JANUARI',t>b-.1?1:'',{l:500,u:80,f:k>.6?EMAS:'#bfe6dc',nf:BATA});lempeng(c,300,930,1.1,'FEBRUARI','',{l:500,u:80,f:'#bfe6dc'});lempeng(c,300,1100,1.1,'MARET','',{l:500,u:80,f:k<.4?EMAS:'#fff3d6'});
  // bendera awal tahun berpindah dari Maret ke Januari
  for(const[n,z]of[['APRIL',1270]])lempeng(c,300,z,1.1,n,'',{l:500,u:80});const y=mix(1100,760,k)-60-Math.sin(Math.PI*k)*60,x=150+Math.sin(Math.PI*k)*90;pth(c,`M${x} ${y} V${y-190}`,null,INK,24);pth(c,`M${x} ${y} V${y-190}`,null,'#c98f5c',12);pth(c,`M${x+4} ${y-194} Q${x+100} ${y-222+goy(t,5)*8} ${x+330} ${y-190} L${x+290} ${y-140} L${x+330} ${y-88} Q${x+110} ${y-118+goy(t,5)*8} ${x+4} ${y-88}Z`,BATA,INK,9);hrf(c,'AWAL TAHUN',x+150,y-126,50,'#fffaf0');
  kar(c,540,410,pop(t,.02),-.02,[['AWAL TAHUN',70,C_],[t>b-.12?'1 JANUARI':'PINDAH...',116,M_]],{w:660})},
// 6 geser dua angka
(c,t)=>{const a=w('geser'),b=w('namanya'),d=w('diganti');roma(c,t+11,{g:mix(20,-20,ss(t,0,5)),kx:830});pak(c,t,278,30,.92,{bicara:1,yaw:-.16,...(t<b-.1?POSE.tunjukKiri():POSE.bukaDua(t)),look:t<b-.1?[-.5,.05]:[0,.05]});
  ['SEPTEMBER','OKTOBER','NOVEMBER','DESEMBER'].forEach((n,i)=>{const k=ss(t,a-.1+i*.08,a+.25+i*.08),y=700+i*190+Math.sin(Math.PI*k)*16;lempeng(c,300,y,1.06,n,k>.5?9+i:7+i,{l:500,u:76,f:i==3?EMAS:'#fff3d6',nf:k>.5?BATA:HJ});if(k>.5)di2(c,556,y-66,pop(t,a+.15+i*.08),c=>{rr(c,-54,-32,108,64,20,BR,INK,7);hrf(c,'+2',0,19,56,'#fffaf0')},.08)});
  kar(c,540,440,pop(t,.02)*(1-ss(t,b-.3,b-.15)),-.02,[['SEMUANYA GESER',70,C_],['2 ANGKA',126,M_]],{w:700});kar(c,540,440,pop(t,b-.13),.02,[['NAMANYA',74,C_],[t>d-.6?'TIDAK DIGANTI':'...',108,M_]],{w:820})},
// 7 malam tahun baru
(c,t)=>{const a=w('kesepuluh'),b=w('dua belas');kota2(c,t+2,{a:mix(.02,-.02,ss(t,0,5))});const g=goy(t,2)*5;kalB(c,300,1010+g,1.14,'DESEMBER',31,{r:-.03+goy(t,1.5)*.01,lipat:1});
  pak(c,t,262,20,.94,{bicara:1,yaw:-.16,...(t<b-.1?POSE.tunjukKiri():{...POSE.sorak(t),...EKSPRESI.senang}),look:t<b-.1?[-.5,-.05]:[0,.05]});
  const p=pop(t,a-.1),q=pop(t,b-.12);di2(c,175,1370,p,c=>{el(c,6,10,112,112,'rgba(20,12,30,.4)');el(c,0,0,112,112,'#fff3d6',INK,10);hrf(c,'NAMA',0,-38,46,C_);hrf(c,'10',0,66,112,M_)},-.05);pend(c,345,1370,q,EMAS);di2(c,515,1370,q,c=>{el(c,6,10,112,112,'rgba(20,12,30,.4)');el(c,0,0,112,112,EMAS,INK,10);hrf(c,'NOMOR',0,-38,46,C_);hrf(c,'12',0,66,112,H_)},.05);
  if(t>b)konfeti(c,t,b);kar(c,540,440,pop(t,.02),-.02,[['MALAM TAHUN BARU HABIS',60,C_],[t>a-.12?'BULAN "KE-10"':'...',110,M_]],{w:860})},
// 8 tim
(c,t)=>{const a=w('tim A'),b=w('tim B');kota2(c,t+4,{a:mix(-.02,.02,ss(t,0,4))});pak(c,t,0,80,.96,{bicara:1,yaw:0,...POSE.bukaDua(t),look:t<a?[0,.05]:t<b?[-.5,.1]:[.5,.1]});const p=pop(t,a-.05),q=pop(t,b-.05);
  terompet(c,235,1480,1.15*p,-.35+goy(t,8)*.05,t);bantal(c,820,1490,1.05*q,t);kar(c,250,1660,p,-.03,[['BEGADANG',74,M_]]);kar(c,806,1660,q,.03,[['TIDUR DULUAN',62,H_]]);kar(c,240,460,p,-.04,[['TIM A',116,M_]]);kar(c,840,460,q,.04,[['TIM B',116,H_]])}];
