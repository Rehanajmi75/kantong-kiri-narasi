// ===== Alat bersama video Pak Kantong 2.5D draft (di atas lib, art, film, world25, gorengan25, pk) =====
let KATA=[],MULAI=[],NS=0,ADEGAN=[];const WC={};
const bsh=k=>k.toLowerCase().replace(/[^a-z0-9]/g,'');
function w(f,n=1){const k=NS+f+n;if(k in WC)return WC[k];const q=f.split(' ').map(bsh);let m=0;for(let i=0;i<KATA.length;i++)if(KATA[i][1]>=MULAI[NS]-.06&&q.every((x,j)=>KATA[i+j]&&bsh(KATA[i+j][0])==x)&&++m==n)return WC[k]=KATA[i][1]-MULAI[NS];throw Error('kata '+f+' tidak ada di adegan '+NS)}
const goy=(t,f=1.7,p=0)=>Math.sin(t*f+p),pop=(t,a,d=.28)=>{const u=cl((t-a)/d);return u<=0?0:1+2.2*Math.pow(u-1,3)+1.2*Math.pow(u-1,2)};
const M_='#c8402c',H_='#2f7f78',C_='#8a6a58',N_='#4a2f26';
function hrf(c,s,x,y,u,f,t,l=0,al='center'){c.textAlign=al;c.lineJoin='round';c.font=`800 ${u}px Baloo`;if(l){c.strokeStyle=t;c.lineWidth=l;c.strokeText(s,x,y)}c.fillStyle=f;c.fillText(s,x,y)}
function kar(c,x,y,s,ro,B,o={}){if(s<=.01)return;B=B.filter(b=>b[0].trim());c.save();const lb=o.w||Math.max(...B.map(b=>{c.font=`800 ${b[1]}px Baloo`;return c.measureText(b[0]).width}))+60,h=B.reduce((a,b)=>a+b[1]*.96,0)+36;c.translate(x,y);c.rotate(ro);c.scale(s,s);rr(c,-lb/2+8,-h/2+10,lb,h,18,'rgba(40,24,30,.35)');rr(c,-lb/2,-h/2,lb,h,18,o.f||'#fff6e0',INK,7);let Y=-h/2+18;for(const b of B){Y+=b[1]*.96;hrf(c,b[0],0,Y-b[1]*.2,b[1],b[2]||N_)}c.restore()}
function silang(c,x,y,s,r=80){if(s<=.01)return;c.save();c.translate(x,y);c.scale(s,s);c.lineCap='round';for(const[f,l]of[[INK,44],['#e0382c',28]])for(const k of[-1,1]){c.strokeStyle=f;c.lineWidth=l;c.beginPath();c.moveTo(-r,-r*k);c.lineTo(r,r*k);c.stroke()}c.restore()}
function lenc(c,x,y,s,h,f,j='TIM'){if(s<=0)return;c.save();c.translate(x,y);c.scale(s,s);el(c,8,10,100,100,'rgba(40,24,30,.35)');el(c,0,0,100,100,f,INK,8);el(c,0,0,82,82,null,'rgba(255,250,236,.85)',5);hrf(c,j,0,-24,46,'#fffaf0');hrf(c,h,0,58,108,'#fffaf0');c.restore()}
function gelembung(c,x,y,s,isi,r=1,wd=200,h=110){if(s<=.01)return;c.save();c.translate(x,y);c.scale(s,s);const D=`M${-wd} ${-h+28} Q${-wd} ${-h} ${-wd+28} ${-h} L${wd-28} ${-h} Q${wd} ${-h} ${wd} ${-h+28} L${wd} ${h-28} Q${wd} ${h} ${wd-28} ${h} L${r*70+30} ${h} L${r*130} ${h+74} L${r*70-30} ${h} L${-wd+28} ${h} Q${-wd} ${h} ${-wd} ${h-28}Z`;c.save();c.translate(8,10);pth(c,D,'rgba(40,24,30,.3)');c.restore();pth(c,D,'#fffaf0',INK,8);isi(c);c.restore()}
const kdp=t=>{for(let x=1.3;x<9;x+=2.7){const q=Math.abs(t-x);if(q<.09)return 1-q/.09}return 0};
// Pak Kantong; bicara=1 mulut ikut suara dan mata ke kamera, 0 = sedang bekerja
function pak(c,t,X,Z,S,o={}){const m=env(t+MULAI[NS]);pakShadow(c,X,Z,S,o.lift||0);pakW(c,X,-(o.lift||0),Z,S,{legs:1,blink:kdp(t),yaw:-.1,pit:.12+goy(t,1.6)*.02,tilt:goy(t,1.3)*.015,brow:.5+m*.4,look:o.bicara?[0,.05]:[-.4,.4],...o,mouth:o.bicara?Math.max(.08,m):(o.mouth||.12)})}
const halaman=(c,t,o={})=>{CAM.f=1300;CAM.hz=o.hz||800;CAM.y=o.cy||-640;CAM.ap=9;CAM.focus=o.fokus||1240;orbit(o.x||0,-60,o.d||1290,o.a||0);c.fillStyle='#000';c.fillRect(0,0,W,H);skyG(c,t,0,0);bgG(c,t,-100)};
function mendung(c,k){if(k<=0)return;c.save();c.globalCompositeOperation='multiply';c.fillStyle=`rgba(120,140,170,${.55*k})`;c.fillRect(0,0,W,H);c.restore()}
function hujan(c,t,k=1,y1=H){if(k<=0)return;seed(77);c.lineCap='round';for(let i=0;i<120*k;i++){const x=R(-60,1180),v=R(1500,2300),l=R(40,90),y=((R()*2200+t*v)%(y1+260))-200;if(y+l>y1)continue;c.strokeStyle=`rgba(214,238,250,${R(.35,.75)})`;c.lineWidth=R(3,6);c.beginPath();c.moveTo(x-y*.08,y);c.lineTo(x-(y+l)*.08,y+l);c.stroke()}}
function gelapkan(c,a){c.fillStyle=`rgba(20,14,20,${a})`;c.fillRect(0,0,W,H)}
