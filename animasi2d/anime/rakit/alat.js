// ===== Alat bersama video anime draft. Waktu kata: w('frasa') = detik lokal awal frasa itu di adegan yang sedang digambar =====
let KATA=[],MULAI=[],NS=0,ADEGAN=[];const WC={};
const bsh=k=>k.toLowerCase().replace(/[^a-z0-9]/g,'');
function w(f,n=1){const k=NS+f+n;if(k in WC)return WC[k];const q=f.split(' ').map(bsh);let m=0;for(let i=0;i<KATA.length;i++)if(KATA[i][1]>=MULAI[NS]-.06&&q.every((x,j)=>KATA[i+j]&&bsh(KATA[i+j][0])==x)&&++m==n)return WC[k]=KATA[i][1]-MULAI[NS];throw Error('kata '+f+' tidak ada di adegan '+NS)}
const omong=t=>{const T=t+MULAI[NS];return KATA.some(k=>T>k[1]&&T<k[2])?.25+.55*Math.abs(Math.sin(t*9.3)*.7+Math.sin(t*5.7)*.3):.05};
const goy=(t,f=1.7,p=0)=>Math.sin(t*f+p);
// uang rancangan sendiri, bukan tiruan
const UG={100:['#d9604e','#f2a690','#6e2620'],50:['#4a88b0','#a9d0e2','#1f3f58'],20:['#5f9a5a','#bfdcae','#24482a'],10:['#8a6aa8','#d2bfe2','#3e2a56'],5:['#b8894a','#ecd2a0','#5a3a18'],2:['#8a9096','#d2d6d8','#3a4046']};
function nota(c,x,y,W_,ro,nl=50,sk=1){const U=UG[nl]||UG[50];c.save();c.translate(x,y);c.rotate(ro);c.scale(1,sk);const h=W_*.46;c.fillStyle='rgba(60,40,70,.2)';c.fillRect(-W_/2+4,-h/2+5,W_,h);rr(c,-W_/2,-h/2,W_,h,W_*.05,U[0],U[2],W_*.024);rr(c,-W_*.43,-h*.36,W_*.86,h*.72,W_*.03,U[1]);el(c,0,0,W_*.12,h*.3,'#f6efe2',U[2],W_*.014);huruf(c,''+nl,-W_*.29,h*.15,W_*.17,U[2]);huruf(c,''+nl,W_*.29,h*.15,W_*.17,U[2]);c.restore()}
// kartu tulisan: baris = [[teks,ukuran,warna],...]
function kar(c,x,y,s,ro,B,o={}){if(s<=.01)return;B=B.filter(b=>b[0].trim());c.save();c.font='800 100px Baloo';const lb=o.w||Math.max(...B.map(b=>{c.font=`800 ${b[1]}px Baloo`;return c.measureText(b[0]).width}))+56,h=o.h||B.reduce((a,b)=>a+b[1]*.96,0)+34;c.restore();kartu(c,x,y,s,ro,c=>{let Y=-h/2+17;for(const b of B){Y+=b[1]*.96;huruf(c,b[0],0,Y-b[1]*.2,b[1],b[2]||'#4a2f26')}if(o.isi)o.isi(c,lb,h)},lb,h,o.f||'#fff6e0')}
const M_='#c8402c',H_='#2f7f78',C_='#8a6a58',N_='#4a2f26';
function pikir(c,x,y,s,rx,ry,isi,kx=-90,ky=150){if(s<=.01)return;c.save();c.translate(x,y);c.scale(s,s);for(const[u,r]of[[1,13],[.72,20]])el(c,kx*u,ry*.6+ky*u-30,r,r*.85,'#fffaf0','#5b3a2c',5);const b=[];for(let i=0;i<14;i++){const a=i/14*TAU;b.push([Math.cos(a)*rx*.86,Math.sin(a)*ry*.82,(i%2?.3:.36)*ry+rx*.08])}c.strokeStyle='#5b3a2c';c.lineWidth=11;for(const q of b){c.beginPath();c.arc(...q,0,TAU);c.stroke()}c.fillStyle='#fffaf0';for(const q of b){c.beginPath();c.arc(...q,0,TAU);c.fill()}c.beginPath();c.ellipse(0,0,rx*.9,ry*.9,0,0,TAU);c.fill();isi(c);c.restore()}
// orang lewat dan pembeli
TG.ibu={...TG.lasmina,baju:'#5f9a8c',bajuB:'#437568',garisB:'#22443c',celana:'#8a5a6a',celanaB:'#6a4252',garisL:'#3a2030',muka:kerudung('#e2b45c','#b88838','#5a3c14')};
TG.mbak={...TG.lasmina,baju:'#d9708a',bajuB:'#ab4c68',garisB:'#5a2034',celana:'#4f6f9a',celanaB:'#385274',garisL:'#1e2e46',muka:kerudung('#8fb7d9','#6288ac','#26405a')};
TG.mas2={...KU_,kulit:'#b9805a',kulitB:'#8f5c40',rambutT:'#54443c',baju:'#e2b04a',bajuB:'#b8842e',garisB:'#5c3f12',celana:'#5a5f6a',celanaB:'#42464f',garisL:'#202329'};
TG.pak2={...KU_,baju:'#7a8fae',bajuB:'#586c8a',garisB:'#26344a',celana:'#6a5a4a',celanaB:'#4e4236',garisL:'#2a221a',muka:(c,k)=>{topi('#4a4450','#322e38','#18161c')(c,k);kumis(.9)(c,k)}};
const bck=(c,X,Z,s=1)=>blr(c,X,Z-10,84*s,26,.4);
// jalan kaki: f = fase
const jalan=(f,g=1)=>({kakiL:[Math.sin(f)*52*g-14,-20-Math.max(0,Math.cos(f))*22*g],kakiR:[-Math.sin(f)*52*g+18,-20-Math.max(0,-Math.cos(f))*22*g]});
// gelembung penutup A atau B, dan dua lencana tim
function tanya(c,t,x,y,A='A',B='B?',ax=250,ay=10){const s=pop(t,.12)*(1-ss(t,w('Follow')+.2,w('Follow')+.45));if(s>0){c.save();c.translate(x,y+Math.sin(t*2)*5);c.scale(s,s);const r=ax>0?1:-1;const p=J2(r>0?'M-190 -92 Q-190 -120 -162 -120 L162 -120 Q190 -120 190 -92 L190 -30 L250 10 L190 34 L190 48 Q190 76 162 76 L-162 76 Q-190 76 -190 48Z':'M190 -92 Q190 -120 162 -120 L-162 -120 Q-190 -120 -190 -92 L-190 -30 L-250 10 L-190 34 L-190 48 Q-190 76 -162 76 L162 76 Q190 76 190 48Z');c.save();c.translate(7,9);c.fillStyle='rgba(60,40,70,.25)';c.fill(p);c.restore();c.fillStyle='#fffaf0';c.fill(p);c.strokeStyle='#4a2420';c.lineWidth=6;c.lineJoin='round';c.stroke(p);huruf(c,A,-128,30,136,'#c8483a');huruf(c,'atau',-24,12,50,'#8a6a58');huruf(c,B,98,30,136,'#2f7f78');c.restore()}
  const f=pop(t,w('Follow')+.1);if(f>0)kar(c,x,y,f*(1+.03*Math.sin(t*6)),-.03,[['FOLLOW',58,C_],['Kantong Kiri',66,M_]],{f:'#ffe9a8'})}
const GTV=['#9c4230','#bd5a3a','#d67a4c','#eba06a'];
// kembang api bergerak
function kembang(c,x,y,r,f,t,a,sd=1){const u=t-a;if(u<-.7||u>1.9)return;seed(sd*31+7);if(u<0){const v=(u+.7)/.7,Y=mix(y+620,y,1-(1-v)*(1-v));goresan(c,[[x+(1-v)*30,Y+90],[x+(1-v)*14,Y+40],[x,Y]],7,'#ffe9b0',1);return}
  const k=1-Math.pow(1-cl(u/1.1),3),al=1-ss(u,.8,1.9);c.save();c.globalAlpha=al;c.fillStyle=rg(c,x,y,4,r*1.5,[[0,f+'99'],[1,f+'00']]);c.fillRect(x-r*1.5,y-r*1.5,r*3,r*3);for(let i=0;i<30;i++){const g=i/30*TAU+R(-.08,.08),l=r*k*R(.7,1);for(let j=0;j<7;j++){const q=1-j*.1;if(q<0)break;const X=x+Math.cos(g)*l*q,Y=y+Math.sin(g)*l*q+u*u*70*q;el(c,X,Y,(6-j*.6),(6-j*.6),j<2?'#fff6d8':f)}}c.restore()}
const FA=['#ffc14d','#ff6f61','#6fd0c8','#c79bff','#8fe07a'];
const pesta=(c,t,sd=0,n=6)=>{for(let i=0;i<n;i++)kembang(c,[250,830,560,180,900,480][i]+sd*20,[430,560,360,700,380,620][i],[230,200,260,170,190,210][i],FA[(i+sd)%5],t,.1+i*.62,i+sd)};
function hujanL(c,t,k=1){if(k<=0)return;seed(77);c.lineCap='round';for(let i=0;i<150*k;i++){const x=R(-160,1300),v=R(1500,2300),l=R(40,96),y=((R()*2400+t*v)%2300)-260;c.strokeStyle=`rgba(206,226,250,${R(.3,.7)})`;c.lineWidth=R(3,6);c.beginPath();c.moveTo(x-y*.08,y);c.lineTo(x-(y+l)*.08,y+l);c.stroke()}}
// sepatu untuk tokoh dewasa yang punya G.sepatu (kaki bawaan bersandal)
const kaki0_=kaki;kaki=function(c,G,h,f,arah,o){kaki0_(c,G,h,f,arah,o);if(!G.sepatu||G.pendek)return;const L=(o.duduk?[128,150]:[152,146]).map(v=>v*(o.sk||1)),[,a]=sendi2(h,f,L[0],L[1],arah),d=o.hadap||0,z=d<0?-1:1,D=Math.abs(d)*30;rr(c,a[0]-13,a[1]-34,26,30,6,'#2a262e','#120f14',2);cel(c,halus([[-17,-12],[-19,18],[D*.5,21],[D+18,20],[D+17,6],[15,-13]].map(q=>[a[0]+z*q[0],a[1]+q[1]]),1,.8),G.sepatu,'#1c181e','#120f14',2.6,5)};
