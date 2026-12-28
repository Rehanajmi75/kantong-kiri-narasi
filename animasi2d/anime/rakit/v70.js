// ===== Short 70: jalan kampung bolong, lelenya jadi ketua RT. Cerita khayalan, dimainkan 13 warga. Tokoh lele dan bendanya ada di pustaka/lele.js =====
const L=LELE,E_=EKSPRESI,O=POSE;
const km=(d=2850,hz=0,x=0)=>{HZ=930;CAMY=-640;PUS.kam(d,x,hz)}; // kamera lebih tinggi supaya lubangnya terlihat
const og=(c,g,X,Z,p,s=1.08,af)=>{bck(c,X,Z,s);psg(c,g,X,Z,s,{t,blink:kedip((p.t||0)+X*.003+3),talk:0,...p},af)};
let t=0;const ADG=f=>(c,T)=>{t=T;f(c,T)};
const kiri=(siku,tg,pose='santai',x={})=>({sendiL:[siku,tg],depanL:1,poseL:pose,cerminL:1,...x}),kanan=(siku,tg,pose='santai',x={})=>({sendiR:[siku,tg],depanR:1,poseR:pose,cerminR:-1,...x});
const bicara=(a,b,k=.6)=>t>a&&t<b?.15+k*Math.abs(goy(t,9)*.7+goy(t,5.7)*.3):0;
ganti('mira','miraP',{baju:'#5f8fa8',bajuB:'#416a82',garisB:'#1f3a4a'});ganti('damar','damarO',{baju:'#e8873a',bajuB:'#b85f24',garisB:'#5a2c10',celemek:null,panjang:1,kerahF:'#b85f24'});ganti('hendra','hendraB',{baju:'#a8583a',bajuB:'#7d3d2a',garisB:'#3f1c12',motif_:['bunga','#f0cf8a',36]});
const petugas=(c,T,S)=>{PUS.rompiPantul(1)(c,T);L.helmProyek(c,T,S)};
const papanCatat=(c,h)=>{c.save();c.translate(h[0]+4,h[1]-34);c.rotate(-.08);rr(c,-52,-66,104,132,8,'#a8744a','#4a2f20',5);rr(c,-42,-50,84,108,4,'#fffaf0','#4a2f20',3);for(let i=0;i<5;i++){c.fillStyle='#b9ac98';c.fillRect(-32,-34+i*18,i%2?48:62,5)}rr(c,-20,-74,40,18,6,'#9aa6ae','#2a3238',4);c.restore()};
const buku=(c,h)=>{c.save();c.translate(h[0]+6,h[1]-24);c.rotate(-.05);cel(c,J2('M-74 -44 Q-36 -58 0 -42 Q36 -58 74 -44 L74 46 Q36 32 0 48 Q-36 32 -74 46Z'),'#fffaf0','#ddd0b8','#4a2f20',5,6);goresan(c,[[0,-42],[0,48]],4,'#4a2f20',1);for(let i=0;i<4;i++)for(const q of[-1,1]){c.fillStyle='#b9ac98';c.fillRect(q<0?-62:14,-28+i*16,46,4)}c.restore()};
const pena=(c,h)=>{for(const[l,f]of[[13,'#22301f'],[8,'#e2b04a']])goresan(c,[[h[0]-34,h[1]+30],[h[0]+16,h[1]-40]],l,f,1)};
const laporan=(c,X,Z,r,s=1)=>{if(s>0)PUS.datar(c,X,Z,r,c=>{c.scale(s,s);rr(c,-62,-78,124,156,6,'#fffaf0','#4a2f20',5);huruf(c,'LAPORAN',0,-42,23,'#c8483a');for(let i=0;i<4;i++){c.fillStyle='#b9ac98';c.fillRect(-46,-20+i*20,i%2?66:92,6)}},1)};
const balon=(c,x,y,B,tx,ty,a,b=99,u=64)=>{const s=pop(t,a)*(1-ss(t,b-.12,b));if(s<=.01)return;c.save();c.translate(tx,ty);c.scale(s,s);c.translate(-tx,-ty);L.balon(c,x,y,B,tx,ty,{u});c.restore()};
// lele di dalam lubangnya: bernapas, berkedip, kumis bergoyang
const leleL=(c,X,Z,o={},rx=390,rz=190,lb={})=>{const u=o.u||1.1,m=o.mata||{},n=Math.sin(t*2.4);L.lubang(c,X+(lb.dx||0),Z,rx,rz,{air:1,t,...lb},c=>{di(c,X,26+(o.turun||0),Z,c=>{c.scale(1-(o.tinggi||0)*.4+n*.004,1+(o.tinggi||0)+n*.012);L.depan(c,{goyang:goy(t,2.1),sirip:.35+.2*goy(t,3.1),...o,mata:{...m,kelopak:m.kelopak>=.95?1:Math.max(m.kelopak===undefined?.34:m.kelopak,kedip(t+.6)*.97)}})},u);if(!o.turun)di(c,X,26,Z,c=>L.riak(c,290+(o.gemuk||0)*30,1,t),u);if(o.depan)di(c,X,26,Z,o.depan,u)})};
const leleS=(c,X,Y,Z,o={},u=1.04)=>di(c,X,Y,Z,c=>L.samping(c,{goyang:goy(t,o.ekor||5),...o}),u);
const rt=(o={})=>({peci:1,dada:L.selempang,gemuk:.4,...o});
// mendekat lalu tersedot ke mulut: k 0..1
const sedot=(c,X0,Y0,X1,Y1,Z,k,f,s0=1)=>{if(k>=1)return;const e=k*k*(3-2*k);di(c,mix(X0,X1,e),mix(Y0,Y1,e)-Math.sin(e*Math.PI)*90,Z,c=>{c.rotate(e*.5);const s=mix(s0,.06,e);c.scale(s,s);f(c)},1)};
const asap=(c,X,Y,Z,a,n=9)=>{const u=(t-a)/.7;if(u<=0||u>=1)return;di(c,X,Y,Z,c=>{for(let i=0;i<n;i++){const g=i/n*TAU,r=60+u*230;c.globalAlpha=(1-u)*.9;el(c,Math.cos(g)*r*1.2,Math.sin(g)*r*.6,(1-u*.5)*54,(1-u*.5)*46,'#f3ece0','#b9ab9c',4)}c.globalAlpha=1})};
const kejut=(c,X,Y,Z,a,r=150)=>{const u=(t-a)/.35;if(u<=0||u>=1)return;di(c,X,Y,Z,c=>{for(let i=0;i<10;i++){const g=i/10*TAU+.2,q=r*(1+u*.6);goresan(c,[[Math.cos(g)*q,Math.sin(g)*q],[Math.cos(g)*(q+70*(1-u)),Math.sin(g)*(q+70*(1-u))]],13,'#fffaf0',1)}})};
const kartuBintang=(c,x,y,s,n)=>{if(s<=.01)return;c.save();c.translate(x,y);c.rotate(-.03);c.scale(s,s);c.fillStyle='rgba(50,30,50,.25)';c.fillRect(-312,-62,640,150);rr(c,-320,-75,640,150,34,'#fffaf0','#33211c',8);for(let i=0;i<5;i++){c.save();c.translate(-220+i*110,2);const z=i<n?1:.0;if(z){const q=new Path2D();for(let k=0;k<10;k++){const a=-Math.PI/2+k*Math.PI/5,r=(k%2?21:49)*pop(t,n-i>1?-1:0);q[k?'lineTo':'moveTo'](Math.cos(a)*Math.max(r,k%2?21:49),Math.sin(a)*Math.max(r,k%2?21:49))}q.closePath();cel(c,q,'#f3bd33','#d0922a','#5a3a10',6,5)}c.restore()}c.restore()};
const tiket=(n,x=6,y=-84)=>(c,h)=>{c.save();c.translate(h[0]+x,h[1]+y);L.tiket(c,n,1.05);c.restore()};
const skor=(c,a,b,s=1)=>{if(s<=.01)return;c.save();c.translate(540,500);c.rotate(-.015);c.scale(s,s);rr(c,-420,-120,840,240,18,'#2f4a40','#4a2f20',12);huruf(c,'PEMILIHAN KETUA RT',0,-50,64,'#fffaf0');huruf(c,'PAK HENDRA',-205,18,50,'#f3dfae');huruf(c,a,-205,94,80,'#fffaf0');huruf(c,'LELE',205,18,50,'#f3dfae');huruf(c,b,205,94,80,'#ffd65a');goresan(c,[[0,-34],[0,96]],5,'#8fae9c',1);c.restore()};
const baju=[['baju','#d98aa0','#ae6078','#4a1f30'],['celana','#c8553d','#983a30','#4a1c16'],['baju','#e2b04a','#b8842c','#5a3a14'],['baju','#fffaf0','#d0c4b4','#5a4a44'],['celana','#4f6fa0','#38507a','#1f2c48'],['baju','#5f9a8c','#437568','#1f3f38']];
const tumpengT=(c,h)=>{c.save();c.translate(h[0]-20,h[1]-20);c.scale(.95,.95);L.tumpeng(c);c.restore()};
ADEGAN=[
// 0 jalan bolong
c=>{km(2350);const a=w('bolong');L.lubang(c,0,30,370,200,{});kejut(c,0,-20,30,a-.05,330);
 og(c,'nia',265,400,{yaw:-.4,by:-.2,...(t>a?E_.kaget:E_.ramah),nod:.4,look:[-.4,.6],...(t>a?O.kagetTangan():O.pinggang())},1.1);
 og(c,'upi',-190,340,{yaw:.3,by:.2,...(t>a?E_.kaget:E_.senang),nod:.5,look:[.3,.6],lean:t>a?10:0,...(t>a?{...kiri([-104,-374],[-112,-456+goy(t,6)*4],'buka'),...kanan([104,-360],[136,-300],'buka')}:{...O.santai(-1),...kanan([104,-360],[134,-304+goy(t,5)*5],'buka')}),talk:0},1.1)},
// 1 dilaporin tiga kali
c=>{km(2350);const a=w('Dilaporin'),b=w('Kami'),z=b+1.5;L.lubang(c,-60,-20,350,190,{});
 og(c,'upi',-285,310,{yaw:.5,by:.35,...E_.lesu,talk:0,look:[.6,0],...O.telapak(t,1),...O.santai(-1)},1.1);
 og(c,'miraP',250,310,{yaw:-.4,by:-.3,smile:.9,brow:.6,talk:bicara(b-.05,z,.8),look:[-.5,0],...kiri([-104,-366],[-124,-296],'genggam',{bawahL:papanCatat}),...kanan([104,-374],[118,-452+goy(t,5)*6],'tunjuk')},1.12,petugas);
 for(const[i,[X,Z,r]]of[[-330,-330,-.3],[-190,-370,.2],[300,-340,.15]].entries())laporan(c,X,Z,r,pop(t,a+.05+i*.3));
 balon(c,600,430,['Kami tampung dulu.'],765,640,b-.1)},
// 2 hujan, beneran ketampung
c=>{km(2300);CAHAYA.rim='#d9ecf4';const a=w('ketampung'),y=mix(130,26,ss(t,.2,a+.2));L.lubang(c,0,30,390,210,{air:y<26.5?1:y,t});di(c,0,10,30,c=>{L.semprot(c,t,a-.05,16,160,480,3,230);L.semprot(c,t,a+.25,12,160,380,8,230)});
 og(c,'nia',300,380,{yaw:-.4,by:-.2,...E_.kaget,nod:.4,look:[-.4,.7],...O.kagetTangan()},1.1);og(c,'upi',-250,340,{yaw:.4,by:.2,...E_.penasaran,nod:.6,look:[.4,.7],lean:12,...O.dagu(t,1)},1.12);hujanL(c,t,1.6);PUS.cipratHujan(c,34,4+(t*9|0)%5)},
// 3 upi melepas lele
c=>{km(2300);CAHAYA.rim='#d9ecf4';const a=w('lepas'),k=lin(t,a+.05,a+.5),jatuh=t>a+.05;L.lubang(c,20,30,390,210,{air:1,t},c=>{if(t>a+.9)di(c,90,26,60,c=>{c.scale(1,mix(.2,1,pop(t,a+.9,.35)));L.depan(c,{mata:{kelopak:Math.max(.05,kedip(t))},goyang:goy(t,3),sirip:.5});L.riak(c,290,1.6,t)},.25)});di(c,90,10,40,c=>L.semprot(c,t,a+.48,18,170,520,6,60));
 og(c,'dodo',385,330,{yaw:-.5,by:-.3,...E_.girang,nod:.2,look:[-.5,.5],...(jatuh?O.sorak(t):O.pegangDepan())},1.12);
 og(c,'upi',-250,290,{yaw:.5,by:.4,...E_.senang,talk:0,nod:.5,look:[.5,.6],lean:14,maju:4,...kiri([-106,-376],[-112,-446],'genggam',{bawahL:(c,h)=>PUS.payung(c,h[0]+30,h[1]-290,300)}),...kanan([100,-376],[176,-352+goy(t,3)*5],'buka')},1.12);
 if(k<1)di(c,mix(55,95,k),mix(-318,10,k*k),110,c=>{c.rotate(.75+k*.7);L.samping(c,{goyang:goy(t,14),mata:{kelopak:.05,lihat:[.2,0]}})},.27);hujanL(c,t,1.6);PUS.cipratHujan(c,34,4+(t*9|0)%5)},
// 4 sisa hajatan
c=>{km(2500);const a=w('makan'),b=w('hajatan'),ny=Math.abs(goy(t,11));leleL(c,40,40,{u:mix(.5,.62,ss(t,a,b+.3)),mulut:t<a?'senyum':(ny>.45?'mangap':'kunyah'),pipi:t<a?0:.5,mata:{kelopak:t<a?.05:.2,lihat:[-.5,-.1]}},330,170);
 if(t>a-.1)for(let i=0;i<9;i++){const u=((t-a+.1)*1.6-i*.17)%1.1;if((t-a+.1)*1.6-i*.17<0||u<0||u>1)continue;di(c,mix(-120,30,u),mix(-400,-170,u)-Math.sin(u*3.1)*110,20,c=>{c.rotate(u*6);el(c,0,0,17,13,['#f3c84a','#b5683a','#d9503f','#fff6e0'][i%4],'#4a2f20',4)})}
 og(c,'ratna',-265,60,{yaw:.5,by:.35,...E_.senang,look:[.6,.4],nod:.3,...kiri([-86,-340],[70,-318],'buka'),...kanan([112,-340],[168,-322+goy(t,5)*8],'buka',{atasR:tumpengT})},1.08);og(c,'upi',330,360,{yaw:-.4,by:-.2,...E_.senang,look:[-.4,.5],...O.dagu(t,-1)},1.06)},
// 5 segede sapi
c=>{km(2850);const a=w('segede'),b=w('sapi'),g=pop(t,a-.05,.45);di(c,440,0,330,c=>L.sapi(c),1.02);leleL(c,-105,60,{u:mix(.6,1.1,g),tinggi:.06*Math.sin(lin(t,a,a+.5)*Math.PI),mata:{kelopak:.06,lihat:[t>b?.6:0,.2]},sirip:.6},mix(300,400,g),mix(150,200,g));di(c,-105,10,40,c=>L.semprot(c,t,a,20,260,560,4,270));
 og(c,'ratna',-470,-60,{yaw:.5,by:.35,...(t>a?E_.kaget:E_.ramah),look:[.5,-.1],...(t>a?O.kagetTangan():O.diam())},1.05);const s=pop(t,.08)*(1-ss(t,a-.2,a-.05));if(s>0)PUS.kalenderSobek(c,540,560,'SEBULAN','30',s*1.1);balon(c,790,470,['Moo?'],800,665,b+.35)},
// 6 motor lewat, hap
c=>{km(2850);const a=w('hap'),b=w('helmnya'),k=lin(t,a-.06,a+.12),X=mix(-900,-330,ss(t,0,a-.05)),mg=t>a-.22&&t<a+.14;leleL(c,140,60,{u:1.1,mulut:mg?'mangap':t<a?'datar':'kunyah',pipi:t>a+.1?1+.15*goy(t,13):0,tinggi:mg?.08:0,r:mg?-.08:0,mata:t>a+.3?{kelopak:1,senang:1}:{kelopak:mg?0:.3,lihat:[-.7,.3]},depan:c=>{if(t>a+.14){c.save();c.beginPath();c.moveTo(-20,-309);c.quadraticCurveTo(40,-322,90,-307);c.lineTo(130,-312);c.lineTo(130,-180);c.lineTo(-30,-180);c.closePath();c.clip();c.translate(46,-306);L.roda(c,.86,t*3);c.restore()}}});
 sedot(c,X,0,90,-250,-20,k,c=>{c.translate(0,-Math.abs(goy(t,30))*4);PUS.motor(c);if(t<a)for(let i=0;i<3;i++)el(c,-190-i*46-((t*160)%46),-50-i*10,16+i*5,13+i*4,'rgba(255,250,240,.6)')},1.25);
 const u=t-a;if(u<0)di(c,X-20,-262,-20,c=>L.helm(c,.95,.05),1);else{const v=lin(u,0,1.0),y=mix(-262,-560,v)-Math.sin(v*Math.PI)*330;di(c,mix(-330,150,v),y,40,c=>L.helm(c,mix(.95,1.35,v),v*TAU*1.0-.1*(v>=1)),1);if(v>=1)kejut(c,150,-600,40,a+1,120)}
 kejut(c,60,-250,-30,a,210);di(c,140,10,40,c=>L.semprot(c,t,a-.1,18,260,520,4,270))},
// 7 untung Rio jalan kaki
c=>{km(2700);const b=w('jalan'),J=mix(-560,-280,ss(t,0,b+.2));og(c,'rio',J,-40,{...(t<b+.2?O.jalan(t,1):{}),yaw:.5,by:.35,...E_.kaget,look:[.6,-.3],...kanan([104,-380],[88,-474+goy(t,7)*6],'buka'),...kiri([-104,-360],[-106,-272],'genggam',{bawahL:(c,h)=>{c.save();c.translate(h[0],h[1]+118);c.scale(.8,.8);cel(c,J2('M-50 -112 L50 -112 L62 0 L-62 0Z'),'#e2574c','#a8363a','#4a1a20',5,8);goresan(c,[[-30,-112],[0,-160],[30,-112]],8,'#a8363a',1);c.restore()}})},1.1);
 leleL(c,190,60,{u:1.1,mulut:'kunyah',pipi:1+.15*goy(t,13),mata:{kelopak:.3,lihat:[-.6,0]},kepala:(c,y0)=>{c.save();c.translate(0,-520+goy(t,13)*4);L.helm(c,1.2,-.12);c.restore()}});balon(c,330,470,['Motorku!'],330,690,.35)},
// 8 dikasih pelana
c=>{km(3000);const a=w('pelana'),k=lin(t,a-.35,a);blr(c,20,60,480,60,.5);og(c,'damarO',-350,420,{yaw:.4,by:.2,...E_.girang,look:[.5,.2],...(k>=1?O.sorak(t):O.pegangDepan())},1.06);og(c,'upi',330,430,{yaw:-.4,by:-.2,...E_.senang,look:[-.5,.2],...O.tunjukBenda(t,-1)},1.06);
 di(c,0,-14+(k>=1?14*Math.exp(-(t-a)*7)*Math.sin((t-a)*26):0),60,c=>{L.samping(c,{goyang:goy(t,4),mata:{kelopak:t>a?.05:.34,lihat:[-.3,-.3]},punggung:c=>{if(k<=0)return;c.save();c.translate(0,-520*(1-k*k));L.pelana(c);c.restore()}})},1.04);kejut(c,0,-300,40,a,230)},
// 9 ojek lele
c=>{km(3050);const Z=60,b=Math.abs(goy(t,5.5)),X=mix(-120,60,lin(t,0,2.4)),Y=-24-b*46,ro=-.04-.05*goy(t,5.5,1.2);blr(c,X,Z,480-b*60,60,.5);for(let i=0;i<9;i++){const u=(t*1.7+i/9)%1;di(c,X-430-u*330,-40-Math.sin(u*3)*(90+i%3*50),Z,c=>L.ciprat(c,2,-20,20,0,20,i,-1),1)}
 di(c,X,Y,Z,c=>{c.rotate(ro);L.samping(c,{goyang:goy(t,11),punggung:L.pelana,mata:{kelopak:Math.max(.25,kedip(t)),lihat:[.4,0]}});
  c.save();c.translate(-134,-206);orang(c,'elsa',{t,yaw:.35,by:.4,...E_.panik,talk:.5,look:[.2,-.2],duduk:1,hip:[0,-164],kakiL:[34,-30],kakiR:[72,-30],lututL:-1,lututR:-1,hadapKaki:.8,kakiDepan:1,...kiri([-92,-226],[-36,-176],'santai'),...kanan([96,-232],[142,-196],'genggam')});c.restore();
  c.save();c.translate(34,-219);orang(c,'damarO',{t,yaw:.7,by:.5,...E_.girang,talk:.3,look:[.6,0],duduk:1,hip:[0,-164],kakiL:[34,-30],kakiR:[78,-30],lututL:-1,lututR:-1,hadapKaki:.8,kakiDepan:1,lean:8,...kiri([-88,-224],[-20,-186],'santai'),...kanan([112,-262],[166,-340+goy(t,6)*8],'tunjuk')});c.restore()},1.04);
 for(let i=0;i<3;i++)di(c,X+240,0,-140,c=>L.semprot(c,t,i*.75+.15,12,260,330,i+3,180))},
// 10 bintang lima, basah semua
c=>{km(2150);const b=w('basah'),n=Math.min(5,Math.max(0,Math.floor((t-.1)/.13)+1));og(c,'elsa',-150,120,{yaw:.2,by:.1,...(t>b-.6?E_.lesu:E_.ramah),smile:t>b-.6?-.8:.4,look:[.2,.1],...(t>b-.6?O.angkatBahu():{...O.telapak(t,1),...O.santai(-1)})},1.16,(c,T,S)=>{if(t<b-.75)return;for(const[i,[x,y]]of[[-78,-560],[74,-540],[-92,-440],[92,-420],[-50,-300],[60,-250],[-24,-650],[34,-660]].entries()){const u=(t*1.3+i*.29)%1;L.ciprat(c,1,x,x,y+u*170,0,i+2)}});
 og(c,'damarO',215,190,{yaw:-.3,by:-.2,...E_.girang,look:[-.4,.1],talk:.2*Math.abs(goy(t,8)),...O.sorak(t)},1.14);di(c,-150,-560,60,c=>{for(let i=0;i<16;i++){const u=(t-b+.75)*2.4-i*.03;if(u>0&&u<1)L.ciprat(c,1,-120+i*16,-120+i*16,-260+u*300,0,i+5)}});if(t>b-.75)di(c,-150,0,140,c=>{el(c,0,10,mix(20,170,ss(t,b-.6,b+.5)),mix(4,24,ss(t,b-.6,b+.5)),'rgba(150,205,220,.75)','#e6f4f4',4)});kartuBintang(c,540,470,pop(t,.02),n)},
// 11 kekecilan, digali
c=>{km(3050);const a=w('gali'),k=ss(t,a-.1,a+1.6),f=Math.abs(goy(t,7));leleL(c,-190,110,{u:1.05,mulut:t<a?'mual':'senyum',pipi:t<a?.5:0,mata:{kelopak:t<a?.45:.2,lihat:[.5,.1]},r:t<a?goy(t,16)*.012:0},mix(300,470,k),mix(140,195,k),{dx:mix(0,110,k)});
 for(const[g,X,Z,q]of[['rio',330,-60,0],['jaya',500,240,1.4]]){const n=Math.max(0,goy(t,7,q));og(c,g,X,Z,{yaw:-.5,by:-.4,...E_.serius,smile:.4,look:[-.4,.5],nod:.4,lean:-6-n*10,...kiri([-108,-360+n*-30],[-60,-300-n*110],'genggam',{bawahL:(c,h)=>L.cangkul(c,[h[0]+60,h[1]-110],[h[0]-120+n*20,h[1]+230-n*150])}),...kanan([84,-350],[10,-330-n*90],'genggam')},1.04)}
 di(c,120,0,-260,c=>{const s=mix(.4,1,k);c.scale(s,s);el(c,0,4,170,20,'rgba(40,24,50,.35)');cel(c,halus([[-160,2],[-120,-54],[-60,-92],[10,-104],[80,-70],[140,-30],[164,4],[0,12]],1,.8),'#9a6a48','#6d4632','#3a2018',6,14);seed(4);for(let i=0;i<14;i++)el(c,R(-110,110),R(-60,-6),R(5,12),R(4,8),i%2?'#7d5238':'#b98a62')});for(let i=0;i<7;i++){const u=(t*1.4+i/7)%1;di(c,mix(230,110,u),-60-Math.sin(u*3.1)*220,-200,c=>el(c,0,0,13,10,'#8a5c40','#3a2018',3))}},
// 12 kampung sebelah marah
c=>{km(2500);for(const[i,[g,X,Z]]of[['jaya',-235,120],['wati',245,140],['karso',10,360]].entries())og(c,g,X+goy(t,22,i)*2,Z,{...E_.serius,brow:-1,smile:-1,talk:bicara(.05,9,.8),yaw:goy(t,3,i)*.15,look:[0,0],...(i==1?O.pinggang():{...O.pinggang(),...kanan([104,-376],[112,-466+goy(t,12,i)*14],'genggam')})},1.14);
 for(const[X,Y]of[[-235,-800],[245,-760],[10,-760]])di(c,X+70,Y,200,c=>{const s=1+.12*goy(t,12);c.scale(s,s);el(c,0,0,54,54,'#fffaf0','#33211c',6);for(let k=0;k<4;k++){c.save();c.rotate(k*TAU/4+.4);goresan(c,[[12,-34],[14,-12],[34,-12]],10,'#d2392f',1);c.restore()}})},
// 13 minta nomor antrean
c=>{km(3050);const a=w('lihat'),b=w('nomor'),g=pop(t,a-.15,.4);di(c,95,0,430,c=>{const s=pop(t,b-.35);if(s<=0)return;c.scale(s,s);rr(c,-9,-800,18,800,5,'#a8744a','#4a2f20',5);rr(c,-230,-960,460,190,14,'#fffaf0','#4a2f20',7);huruf(c,'ANTRE LELE',0,-870,76,'#c8483a');huruf(c,'DI SINI',0,-800,62,'#33211c')});
 const q=(n,a2)=>t>a2?tiket(n):()=>{};og(c,'wati',585,470,{yaw:-.4,by:-.3,...(t>a?E_.girang:E_.serius),look:[-.5,-.2],...(t>b?O.sorak(t):O.pinggang())},1.02);og(c,'karso',375,210,{yaw:-.4,by:-.3,...(t>a?E_.girang:E_.serius),look:[-.5,-.1],...kiri([-100,-362],[-60,-296],'santai'),...(t>b?kanan([104,-376],[104,-462+goy(t,6)*8],'genggam',{bawahR:q('02',b+.3)}):O.santai(1))},1.02);
 leleL(c,-225,110,{u:1.05,turun:mix(560,0,g),sirip:1,mata:{kelopak:.2,lihat:[.5,.1]}},430,190,{sd:9});di(c,-225,10,60,c=>L.semprot(c,t,a-.1,24,300,620,4,270));
 og(c,'jaya',225,-30,{yaw:-.5,by:-.35,...(t>a?E_.kaget:E_.serius),smile:t>a?.9:-1,talk:bicara(a,b+.8,.5),look:[-.6,0],...(t>b?kiri([-112,-380],[-116,-476+goy(t,7)*8],'genggam',{bawahL:q('01',b)}):kiri([-108,-376],[-104,-466],'buka')),...kanan([112,-364],[70,-296],'santai')},1.06)},
// 14 masuk angin
c=>{km(3050);const n=goy(t,17)*3;blr(c,0,100,470,60,.45);
 di(c,n,-6,100,c=>{c.scale(1,1+.015*goy(t,2));L.samping(c,{goyang:goy(t,2)*.4,mulut:'mual',koyo:t>w('angin')-.1?1:0,mata:{kelopak:.6,miring:.3}})},1.1);for(let i=0;i<4;i++){const u=(t*.7+i/4)%1;di(c,330+goy(t,3,i)*22,-380-u*170,80,c=>{c.globalAlpha=1-u;goresan(c,[[-24,0],[0,-16],[24,0],[48,-16]],10,'#b8d6a0',1);c.globalAlpha=1})}
 og(c,'nia',-330,-150,{yaw:.5,by:.3,...E_.sedih,look:[.6,-.1],...O.dagu(t,1)},1.06);og(c,'dodo',-500,-190,{yaw:.6,by:.3,...E_.sedih,look:[.6,-.1],...O.pegangDepan()},1.06)},
// 15 kerokan tutup panci
c=>{km(2800);const a=w('ngerokin'),u=t-a+.1,n=Math.max(0,Math.min(5,Math.floor(u/.32)+1)),ph=u>0?(u/.32)%1:0,X=-190+Math.min(4,Math.max(0,n-1))*56;blr(c,60,100,470,60,.45);
 di(c,60,-6,100,c=>L.samping(c,{mulut:'mual',koyo:1,goyang:goy(t,6),mata:{kelopak:ph<.5?.75:.35,miring:.25},punggung:c=>{for(let i=0;i<n;i++)goresan(c,[[-130+i*56,-280-i*6],[-142+i*56,-232-i*5],[-134+i*56,-178-i*4]],15,'rgba(214,66,56,.85)',1)}}),1.08);
 og(c,'sum',X-150,-120,{yaw:.45,by:.3,...E_.serius,smile:.5,look:[.5,.1],lean:8,...kanan([100,-370],[150,-400+(u>0?ph*110:0)],'genggam',{bawahR:(c,h)=>{c.save();c.translate(h[0]+26,h[1]-30);L.tutupPanci(c,1.1,.1);c.restore()}}),...kiri([-92,-364],[-54,-300],'santai')},1.12)},
// 16 sendawa, jemuran terbang
c=>{km(3050);const a=w('sendawa'),b=w('jemuran'),d=t-b+.15,aa=t>a-.05&&t<b+1.1;const q=u=>[mix(-160,1240,u),430+Math.sin(u*Math.PI)*60];if(d<.2)goresan(c,[q(0),q(.25),q(.5),q(.75),q(1)],7,'#5a4a44',1);else goresan(c,[q(0),[60,520],[90,640]],7,'#5a4a44',1);
 for(const[i,[j,...f]]of baju.entries()){const p=q(.19+i*.125),v=Math.max(0,d-i*.05),x=p[0]+v*(420+i*60)+v*v*900,y=p[1]+66-v*(170+i*34)+Math.sin(v*7+i)*26;if(x>1500)continue;c.save();c.translate(x,y);c.rotate(goy(t,2.4,i)*.06+(aa?goy(t,24,i)*.06:0)+v*(i%2?3.2:-2.6));c.scale(1.05,1.05);L[j](c,...f);c.restore()}
 og(c,'ratna',mix(420,760,ss(t,b+.25,b+2.2)),420,{...(t>b+.2?O.lari(t,1):{}),yaw:t>b?.6:-.3,by:t>b?.4:-.2,...E_.panik,talk:t>b?.7:0,look:[.3,-.8],...O.sorak(t)},1.02);
 blr(c,-110,100,470,60,.45);di(c,-110+(aa?goy(t,40)*4:0),-6,100,c=>{const s=t<a?1+.05*ss(t,0,a):1;c.scale(s,s);L.samping(c,{mulut:aa?'sendawa':t<a?'mual':'senyum',koyo:1,goyang:goy(t,aa?20:4),mata:{kelopak:aa?.1:t<a?.8:.3,miring:.2},punggung:c=>{for(let i=0;i<5;i++)goresan(c,[[-90+i*56,-284+i*-6],[-102+i*56,-236-i*5],[-94+i*56,-182-i*4]],15,'rgba(214,66,56,.85)',1)}})},1.04);if(aa)di(c,350,-236,90,c=>L.angin(c,t));
 const s=pop(t,a)*(1-ss(t,b+.9,b+1.1));if(s>0){c.save();c.translate(700,800);c.rotate(-.12+goy(t,30)*.012);c.scale(s,s);huruf(c,'EEEEK!',0,0,140,'#ffd65a','#33211c',28);c.restore()}},
// 17 pemilihan RT
c=>{km(3150);const a=w('Hendra'),b=w('lawan');L.umbul(c,370);for(const[i,[g,X]]of[['upi',-180],['ratna',5],['elsa',400]].entries())og(c,g,X,560,{yaw:i==2?-.35:.25,...(t>b?E_.kaget:E_.senang),look:[t>b?.4:-.1,.2],...(t>b?O.kagetTangan():i==1?O.sorak(t+.3):O.diam())},1);
 leleL(c,265,130,{u:1.06*Math.max(.001,1),turun:mix(520,0,pop(t,b-.1,.4)),mulut:'datar',sirip:.2,mata:{kelopak:.42,lihat:[-.4,0]}},390,190,{sd:7});di(c,265,10,60,c=>L.semprot(c,t,b-.1,18,260,480,4,250));
 og(c,'hendraB',mix(-960,-370,ss(t,a-.5,a+.1)),20,{...(t<a+.1?O.jalan(t,1):{}),yaw:.35,by:.2,...E_.ramah,smile:1.1,look:[.5,0],...O.santai(-1),...O.lambai(t,1)},1.1);di(c,-90,0,-120,c=>L.kotakSuara(c,1.25*pop(t,.15)||.001),1);
 const s=pop(t,b-.1);if(s>0){c.save();c.translate(520,690);c.rotate(-.08);c.scale(s,s);huruf(c,'VS',0,0,150,'#ffd65a','#33211c',28);c.restore()}},
// 18 tidak ngomong apa-apa
c=>{km(2050,-20);const a=w('apa-apa');leleL(c,0,40,{u:1.1,mulut:'datar',sirip:.1,mata:{kelopak:t>a+.15&&t<a+.32?1:.42,lihat:[t<a?-.5:.0,.05]}},400,200);balon(c,540,470,[['.  ','. . ','. . .'][Math.min(2,Math.max(0,(t-.35)/.25|0))]],540,680,.2,99,120);og(c,'dodo',330,-60,{yaw:-.6,by:-.4,...E_.penasaran,look:[-.6,-.4],...O.diam()},1.04)},
// 19 menang telak
c=>{km(3150);const a=w('telak'),n=Math.round(212*ss(t,.05,a+.25));for(const[i,[g,X]]of[['wati',-330],['damar',-170],['elsa',0],['karso',150]].entries())og(c,g,X,640,{yaw:.2,...E_.girang,...O.sorak(t+i*.17)},1);
 leleL(c,285,130,{u:1.08,mulut:'datar',sirip:.1,peci:t>a+.2?1:0,mata:{kelopak:.42}},390,190,{sd:7});og(c,'hendraB',-480,20,{yaw:.4,by:.2,...E_.sedih,smile:-.8,look:[.5,-.4],...O.angkatBahu()},1.08);og(c,'dodo',-110,-280,{yaw:.4,by:.2,look:[.5,-.5],...E_.girang,...O.lompat(t)},1.05);skor(c,'1',''+n);PUS.konfetiJatuh(c,t)},
// 20 kata warga
c=>{km(2350);const a=w('Akhirnya'),z=w('janji')+.5;og(c,'jaya',-20,420,{yaw:.1,...E_.senang,nod:.3*Math.abs(goy(t,6)),look:[-.4,0],...O.pinggang()},1.1);og(c,'elsa',290,300,{yaw:-.4,by:-.2,...E_.girang,look:[-.5,0],...(t>z-.5?O.sorak(t):O.pegangDepan())},1.1);
 og(c,'wati',-240,130,{yaw:.25,by:.15,...E_.senang,talk:bicara(a-.05,z,.7),look:[.2,0],...O.telapak(t,1),...O.santai(-1)},1.16);balon(c,540,480,['Akhirnya, ada yang','nggak banyak janji.'],330,740,a-.1,99,62)},
// 21 truk aspal datang
c=>{km(3450);const a=w('aspal'),b=w('Laporannya'),X=mix(-1300,-330,ss(t,.05,a+.35)),jl=t<a+.35;di(c,X,jl?-Math.abs(goy(t,26))*5:0,300,c=>L.truk(c),1.06);leleL(c,390,60,rt({u:1.14,mulut:'datar',sirip:.3,mata:{kelopak:.4,lihat:[-.6,0]},dada:(c,g)=>L.selempang(c,g)}),370,190,{sd:7});
 const m=ss(t,b-.55,b-.1);if(m>0)og(c,'miraP',mix(-260,-60,m),-230,{...(m<1?O.jalan(t,1):{}),yaw:.4,by:.2,...E_.ramah,smile:1,talk:bicara(b-.05,b+2.4,.8),look:[.5,0],...kiri([-104,-366],[-124,-296],'genggam',{bawahL:papanCatat}),...kanan([104,-374],[118,-452+goy(t,5)*6],'buka')},1.08,petugas);balon(c,470,480,['Laporannya sudah','kami proses, Pak.'],480,800,b-.1)},
// 22 mangap, hap, truknya hilang
c=>{km(3450);const a=w('nengok'),b=w('mangap'),d=w('Hap'),e=w('hilang'),k=lin(t,d-.08,d+.16),mg=t>b-.05&&t<d+.18,y=mix(-.7,.7,ss(t,a-.15,a+.2));
 for(const[i,[g,X]]of[['karso',-640],['ratna',-450],['jaya',-250],['wati',-60],['elsa',110]].entries())og(c,g,X,640,{yaw:y,by:y*.6,...(t>b?E_.kaget:E_.bingung),look:[y,0],...(t>d?O.kagetTangan():O.diam())},1.06);
 leleL(c,390,60,rt({u:1.14,r:mg?-.1:0,mulut:mg?'mangap':t<d?'datar':'kunyah',pipi:t>d?1.2+.15*goy(t,13):0,gemuk:t>d+.1?mix(.4,1.1,pop(t,d+.1)):.35,tinggi:mg?.07:0,sirip:mg?.9:.4,mata:t>d+.35?{kelopak:1,senang:1}:{kelopak:mg?0:.4,lihat:[-.6,.15]},dada:(c,g)=>mg?L.selempang(c,g,0,-52,.12):L.selempang(c,g)}),380,190,{sd:7});
 sedot(c,-330,0,365,-300,20,k,c=>L.truk(c),1.06);og(c,'nia',-600,-330,{yaw:y+.1,by:y*.5,...(t>b?E_.kaget:E_.bingung),look:[y,-.2],...(t>b?O.kagetTangan():O.diam())},1.06);kejut(c,295,-260,0,d,260);asap(c,-330,-160,200,d+.05,11);
 const r=t-d;if(r>0)di(c,mix(100,-180,lin(r,0,1.2)),-66-Math.abs(Math.cos(r*6))*160*Math.exp(-r*2.4),-150,c=>L.roda(c,.95,-r*5))},
// 23 petugasnya bengong
c=>{km(2550);const b=w('Terus');leleL(c,330,330,rt({u:1.04,mulut:'kunyah',pipi:1.2+.15*goy(t,13),gemuk:1,mata:{kelopak:.45,lihat:[-.6,0]}}),380,180,{sd:7});og(c,'miraP',-150,40,{yaw:.25,by:.1,...E_.kaget,lebar:1.3,talk:bicara(b-.05,b+1.8,.7),look:[.3,0],...(t>b?O.angkatBahu():O.diam())},1.18,petugas);di(c,mix(-560,150,ss(t,.1,b)),-66,-170,c=>L.roda(c,.95,t<b?t*6:6*b),1);balon(c,540,460,['Terus, truk saya','gimana?'],420,700,b-.1)},
// 24 kami tampung dulu, ya
c=>{km(2950);const a=w('buka'),b=w('Kami'),z=b+1.6;og(c,'upi',-640,520,{yaw:.5,by:.3,...E_.kaget,look:[.6,0],...O.kagetTangan()},1.02);og(c,'jaya',680,540,{yaw:-.5,by:-.3,...E_.senang,look:[-.6,0],...O.pinggang()},1.02);
 leleL(c,10,200,rt({u:1.12,mulut:'kunyah',pipi:1.2+.1*goy(t,13)*(t<b?1:0),gemuk:1.1,sirip:.5,mata:{kelopak:1,senang:1},depan:c=>{c.save();c.translate(2,-306);c.rotate(.07+goy(t,6)*.03);rr(c,-62,0,124,52,7,'#fff6e0','#4a2a10',5);huruf(c,'ASPAL',0,40,40,'#33211c');c.restore();goresan(c,[[-90,-306],[-20,-304],[30,-318],[90,-306]],15,'#16222e',1)}}),400,190,{sd:7});
 og(c,'miraP',-385,-110,{yaw:.45,by:.2,...E_.kaget,lebar:1.3,look:[.6,0],...O.angkatBahu()},1.1,petugas);const bk=t>a-.1;og(c,'hendraB',390,-120,{yaw:-.4,by:-.3,smile:1.1,brow:.6,look:[-.5,0],talk:bicara(b-.05,z,.7),...(bk?{...kiri([-104,-352],[-60,-300],'genggam',{atasL:buku}),...kanan([84,-346],[-2,-322+goy(t,t<b?15:0)*7],'jepit',{atasR:pena})}:O.diam())},1.12);
 blr(c,-120,-300,80,16,.4);di(c,-120,-66,-300,c=>L.roda(c,.95,.3),1);balon(c,560,440,['Kami tampung dulu, ya.'],800,690,b-.1,99,70)}
].map(ADG);
