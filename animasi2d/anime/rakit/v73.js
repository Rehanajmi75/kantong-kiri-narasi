// ===== Short 73 nasgor keliling, latar 3D (tiga-d/tempat3d.py: gang_malam). Tokoh tetap 2D. Pose penjual dan Upi dari gambar kunci yang disetujui; gerobak dan label rekaan sendiri =====
ganti('rio','nasgor',{kulit:'#b9805a',kulitB:'#8a5a3c',baju:'#c8503c',bajuB:'#983a2c',garisB:'#4a1814',celana:'#4a4450',celanaB:'#322e38',garisL:'#18161c'});
const L73='#4a2f20',jual=(c,t,p)=>bercelemek3(c,'nasgor',{t,blink:kedip(t%8),brow:.7,...p}),upi=(c,t,p,s=1.14)=>orang3(c,'upi',{t,blink:kedip((t+.9)%8),...p},s);
const masak=(c,t,p={})=>jual(c,t,{yaw:-.12+.12*Math.sin(t*.9),by:-.05,smile:1.1,talk:.1,look:[-.45,.4],nod:.28,tilt:.02*Math.sin(t*2.1),...POSE_ADUK(t),...p});
const nasiTelur=(c,w)=>{c.save();c.translate(w[0]-22,w[1]-20);el(c,0,4,74,17,'#fffaf0','#4a3a3a',3.6);el(c,0,0,54,11,'#e6dccb');cel(c,J2('M-46 0 Q-40 -46 0 -50 Q40 -46 46 0Z'),'#e2a03c','#b8742c','#6a3a14',3.4,8);el(c,0,-50,26,9,'#fffdf2','#8a7a5a',2.4);el(c,2,-52,9,6,'#f5b02c');c.restore()};
const piringUpi=(t,w0=0)=>({sendiL:[[-104,-366],[-116,-400+Math.sin(t*1.7)*3]],depanL:1,poseL:'buka',cerminL:1,atasL:nasiTelur,sendiR:[[92,-362],[70,-288]],depanR:1,poseR:'santai',cerminR:-1});
const tanya73=(c,x,y,u,r=0)=>{if(u<2)return;c.save();c.translate(x,y);c.rotate(r);huruf(c,'?',0,0,u,'#ffd65a',L73,u*.14);c.restore()};
const label73=(c,x,y,q,a)=>{if(q<=.01)return;c.save();c.translate(x,y);c.scale(q*1.42,q*1.42);PUS.labelHarga(c,...a);c.restore()};
const tempel=(c,p,t,a,teks,w=0)=>{const[x,y]=layar3(...p,t),q=pop(t,a);if(q>.01)kar(c,x,y,q,-.03,teks,w?{w}:{})};
TOKOH=[
{nasgor:(c,t)=>masak(c,t,{look:[t>2.6&&t<4.4?.7:-.45,t>2.6&&t<4.4?.1:.4],nod:t>2.6&&t<4.4?.05:.28}),
 upi:(c,t)=>upi(c,t,{yaw:-.5,by:-.3,...EKSPRESI.penasaran,lean:0,maju:0,lebar:.7,alisNaik:.9,smile:.8,look:[-.6,.05],tilt:-.06+.02*Math.sin(t*1.7),nod:.1,talk:omong(t),...piringUpi(t)})},
{nasgor:(c,t)=>masak(c,t,t>1.0&&t<2.6?{look:[-.3,0],yaw:-.25,nod:.04,smile:1.3}:{})},
{nasgor:(c,t)=>masak(c,t,t>1.2?{look:[.45,0],yaw:.22,nod:.05,smile:.5,brow:.4}:{})},
{upi:(c,t)=>upi(c,t,{yaw:-.5,by:-.1,lean:0,maju:0,nod:.35,lebar:.5,alisNaik:.8,smile:.9,look:[-.6,.3],talk:.1,...POSE.dagu(t)})},
{nasgor:(c,t)=>masak(c,t,{...EKSPRESI.girang,talk:.3,look:[.3,.1],nod:.1}),
 mira:(c,t)=>orang3(c,'mira',{t,blink:kedip(t),yaw:-.5,by:-.3,smile:1,brow:.6,look:[-.5,.1],talk:0,...POSE.santai(1),...POSE.santai(-1)}),
 ratna:(c,t)=>orang3(c,'ratna',{t,blink:kedip(t+1),yaw:-.45,by:-.3,smile:1.1,brow:.7,look:[-.5,.1],talk:.3*Math.abs(Math.sin(t*6)),...POSE.telapak(t,-1),...POSE.santai(1)}),
 dodo:(c,t)=>orang3(c,'dodo',{t,blink:kedip(t+2),yaw:.35,by:.2,smile:1.3,brow:1,look:[.4,-.3],talk:.2,...POSE.sorak(t)})},
{nasgor:(c,t)=>jual(c,t,{yaw:.05+.06*Math.sin(t*1.3),by:0,...EKSPRESI.girang,talk:.15,look:[t<1.2?.15:.3,.05],sendiL:[[-112,-362],[-150,-418+goy(t,3)*6]],depanL:1,poseL:'genggam',cerminL:1,atasL:(c,q)=>{c.save();c.translate(q[0]-2,q[1]-4);c.scale(.66,.66);PUS.kipasUang(c,t);c.restore()},...POSE.santai(1)})},
{nasgor:(c,t)=>jual(c,t,{yaw:-.3,by:-.1,...EKSPRESI.lesu,talk:0,look:[-.5,.1],...POSE.diam()})},
{nasgor:(c,t)=>jual(c,t,{yaw:.15+.05*Math.sin(t),by:0,...EKSPRESI.sedih,talk:0,look:[t>2.3?-.35:.2,.35],nod:.2,sendiL:[[-104,-366],[-86,-432+goy(t,2)*4]],depanL:1,poseL:'genggam',cerminL:1,atasL:t>2.2?(c,q)=>{c.save();c.translate(q[0]-6,q[1]-46);nota(c,0,0,118*pop(t,2.2),-.12+goy(t,2)*.03,50);c.restore()}:null,...POSE.santai(1)})},
{wati:(c,t)=>orang3(c,'wati',{t,blink:kedip(t+1),yaw:-.4,by:-.25,nod:.35,...EKSPRESI.ramah,look:[-.45,.55],talk:0,sendiL:[[-102,-366],[-130,-398+goy(t,2)*4]],depanL:1,poseL:'buka',cerminL:1,atasL:(c,w)=>{c.save();c.translate(w[0]-14,w[1]-14);el(c,0,6,64,15,'#d8e2e6','#4a4a52',3.4);cel(c,J2('M-44 2 Q-34 -30 0 -32 Q34 -30 44 2Z'),'#f2c05a','#d09434','#6a4214',3,6);c.restore()},sendiR:[[100,-366],[20-20*Math.max(0,goy(t,3.2)),-384-26*Math.max(0,goy(t,3.2))]],depanR:1,poseR:'buka',cerminR:-1})},
{upi:(c,t)=>upi(c,t,{yaw:.12,by:.05,smile:.8,brow:.6,look:[.05,0],talk:omong(t),nod:.06*goy(t,3),...POSE.telapak(t,-1),...POSE.santai(1)})},
{nasgor:(c,t)=>masak(c,t,{smile:1.2}),
 upi:(c,t)=>upi(c,t,{yaw:t<2.6?-.5:-.08,by:t<2.6?-.3:0,...EKSPRESI.penasaran,lean:0,maju:0,nod:0,smile:.9,look:[t<2.6?-.6:0,0],talk:omong(t),...(t<2.6?{...POSE.telapak(t,-1),...POSE.santai(1)}:POSE.bukaDua(t))})},
{nasgor:(c,t)=>jual(c,t,{yaw:.1,...EKSPRESI.girang,talk:0,look:[.1,0],...POSE.lambai(t,-1),...POSE.santai(1)}),
 upi:(c,t)=>upi(c,t,{yaw:-.12,by:-.05,...EKSPRESI.girang,look:[0,0],talk:omong(t),...POSE.lambai(t)})}];
LAYAR=[
(c,t)=>{label73(c,248,1706,pop(t,w('sepiring')),['DULU, SEMALAM','Rp1,2 juta',290,'#2f7f78',.03]);label73(c,690,1738,pop(t,w('Semalam')),['SEKARANG?','Rp ...',240,'#c8402c',-.03]);tanya73(c,905,1700,150*pop(t,w('berapa')),.1+.05*goy(t,3))},
(c,t)=>{kar(c,540,425,pop(t,w('Bang')-.1),-.02,[['BANG DODI',112,M_]],{w:640});kar(c,540,565,pop(t,w('Sunter')-.1),.02,[['SUNTER, JAKARTA',54,H_]],{w:520})},
(c,t)=>{kar(c,540,440,pop(t,-.02),-.02,[['MODAL SEMALAM',62,C_],[t>w('empat')-.15?'Rp400 RIBU':'...',124,M_]],{w:800});const a=w('empat');for(const[i,x,r]of[[0,300,-.12],[1,455,.05],[2,620,-.05],[3,780,.11]]){const q=pop(t,a+i*.11);if(q>.01){c.save();c.translate(x,1640+i%2*26);c.scale(q,q);nota(c,0,0,230,r,100);c.restore()}}},
(c,t)=>{tempel(c,[-13.7,6.5,6.1],t,w('beras')-.05,[['BERAS',44,C_],['4 LITER',82,M_]]);tempel(c,[-11.9,6.3,4.75],t,w('telur')-.05,[['TELUR',44,C_],['2 KILO',82,M_]]);tempel(c,[-10.1,6.5,6.05],t,w('minyak')-.05,[['MINYAK',44,C_],['1,5 LITER',82,M_]]);tempel(c,[-8.95,6.3,4.75],t,w('bumbu')-.05,[['BUMBU',82,H_]])},
(c,t)=>{const a=w('satu koma');kar(c,540,440,pop(t,-.02),-.02,[['DULU, WAKTU RAMAI',62,C_],[t>a-.15?'Rp1,2 JUTA':'...',130,H_]],{w:840})},
(c,t)=>{const a=w('bersih'),b=w('Berasnya'),d=w('delapan');kar(c,540,440,pop(t,a-.25)*(1-ss(t,b-.15,b)),-.03,[['UDAH BERSIH!',118,H_]],{w:800});kar(c,540,440,pop(t,b),.02,[['BERASNYA AJA',62,C_],[t>d-.15?'8 LITER':'...',130,M_]],{w:740})},
(c,t)=>{const a=w('dua ribu'),b=w('beda');kar(c,540,440,pop(t,a-.3)*(1-ss(t,b-.45,b-.3)),-.02,[['TAHUN',62,C_],['2023',170,M_]],{w:560});kar(c,540,440,pop(t,b-.28),.02,[['CERITANYA',66,C_],['BEDA',140,M_]],{w:640})},
(c,t)=>{const a=w('susah'),b=w('Sisa'),d=w('berat');kar(c,540,440,pop(t,-.02)*(1-ss(t,b-.15,b)),-.02,[['CARI Rp400 RIBU',80,C_],[t>a-.15?'SUSAH':'...',130,M_]],{w:820});kar(c,540,440,pop(t,b),.02,[['SISA Rp50 RIBU',80,C_],[t>d-.2?'UDAH BERAT':'...',116,M_]],{w:820})},
(c,t)=>{const a=w('habis'),b=w('tetangga'),d=w('bebek');kar(c,540,440,pop(t,-.02)*(1-ss(t,b-.5,b-.35)),-.02,[['NASINYA',62,C_],['NGGAK HABIS?',112,M_]],{w:820});kar(c,540,440,pop(t,b-.33),.02,[['DIKASIH TETANGGA',62,C_],[t>d-.15?'BUAT BEBEK & AYAM':'...',84,H_]],{w:860})},
(c,t)=>{const a=w('satu'),b=w('Tempat');kar(c,540,440,pop(t,a-.3)*(1-ss(t,b-.2,b-.05)),-.02,[['INI CERITA',62,C_],['1 PEDAGANG',124,H_]],{w:800});kar(c,540,440,pop(t,b-.03),.02,[['TEMPAT LAIN',62,C_],['BISA BEDA',124,M_]],{w:760})},
(c,t)=>{const a=w('tim A'),b=w('tim B'),k=w('bunyi');kar(c,540,440,pop(t,k-.1)*(1-ss(t,a-.35,a-.2)),-.03+.02*goy(t,16)*Math.max(0,1-(t-k)),[['TEK! TEK! TEK!',112,M_]],{w:820});lencana(c,235,420,pop(t,a),'A','#c8483a');lencana(c,845,420,pop(t,b),'B','#2f7f78');kar(c,270,590,pop(t,a+.2),-.02,[['LANGSUNG BELI',50,M_]]);kar(c,805,590,pop(t,b+.2),.02,[['MASAK SENDIRI',50,H_]])},
(c,t)=>{kar(c,540,430,pop(t,-.02),-.02,[['JAWAB DI KOMEN',96,H_]],{w:840});kar(c,540,1706,pop(t,w('Follow')),.02,[['KANTONG KIRI',100,M_]],{w:720})}];
