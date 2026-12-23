let ENV=[],C,cx,bloom,grain=[],vig,vigU,tmp,ray,parts=[];const DUR=14.2,D=.2;
const env=t=>{const f=t*60,i=f|0;return mix(ENV[i]||0,ENV[i+1]||0,f-i)};
function cam(c,o,d,fn){c.save();c.translate(540,960);const z=1+(o.z-1)*d;c.scale(z,z);c.rotate((o.r||0)*d);c.translate(-540-o.x*d,-960-o.y*d);fn(c);c.restore()}
const blink=t=>{for(const b of[.95,2.1,8.45,9.55,11.3,12.95]){const x=Math.abs(t-b);if(x<.09)return 1-x/.09}return 0};
function pond(c,k,x,y,t,fn){const p=ART[k];c.drawImage(p.s,x-p.X,y-p.Y);c.save();c.beginPath();c.ellipse(x,y+3,p.rx-16,p.ry-10,0,0,TAU);c.clip();
  const q=p.rx/500;c.drawImage(ART.water,x-700*q-80+Math.sin(t*.8)*40,y-p.ry-20,1400*q+160,p.ry*2+40);c.globalAlpha=.45;c.drawImage(ART.water,x-700*q-80-Math.sin(t*.6)*60,y-p.ry-60+Math.sin(t)*8,1400*q+160,p.ry*2+110);c.globalAlpha=1;
  c.fillStyle=lg(c,0,y-p.ry,0,y+p.ry*.2,[[0,'rgba(10,40,50,.6)'],[1,'rgba(10,40,50,0)']]);c.fillRect(x-p.rx,y-p.ry,p.rx*2,p.ry*2);
  for(let i=0;i<9;i++){const a=i*2.4,u=Math.sin(t*1.3+i*1.9);c.globalAlpha=.35+.35*u;el(c,x+Math.cos(a)*p.rx*.62,y+Math.sin(a)*p.ry*.6,(26+u*14)*q+8,3,'#fff3c4')}c.globalAlpha=1;if(fn)fn(c);c.restore()}
function rings(c,x,y,t,t0,s=1){for(let i=0;i<3;i++){const u=lin(t,t0+i*.12,t0+i*.12+.9);if(u>0&&u<1){c.globalAlpha=(1-u)*.8;el(c,x,y,(30+u*230)*s,(9+u*52)*s,null,'#fff6d8',7*(1-u)+1)}}c.globalAlpha=1}
function splash(c,x,y,t,t0,s=1,sd=1){const a=t-t0;if(a<0||a>1)return;seed(900+sd);
  const h=Math.sin(Math.PI*cl(a/.42))*170*s;if(a<.42){for(let i=-3;i<=3;i++){const l=h*(1-Math.abs(i)*.2)*(.8+R()*.4);taper(c,[x+i*20*s,y+6],[x+i*34*s,y-l*.6],[x+i*52*s,y-l],34*s,6*s,i%2?'#d8f0e2':'#8fcfc6',0)}}
  for(let i=0;i<34;i++){const vx=R(-330,330)*s,vy=R(-820,-300)*Math.sqrt(s),r=R(4,15)*s,px=x+R(-70,70)*s+vx*a,py=y+vy*a+1100*a*a;if(py>y+20||a<.05)continue;el(c,px,py,r*(1-a*.5),r*(1.25-a*.5),i%3?'#c9ece0':'#fffbe6','rgba(30,70,80,.55)',2)}}
function yard(c,o,t){
  cam(c,o,.25,c=>c.drawImage(ART.sky,-210,-140));
  cam(c,o,.25,c=>{c.globalCompositeOperation='lighter';for(let i=0;i<5;i++){c.fillStyle=lg(c,170,620,900,1500,[[0,`rgba(255,225,150,${.13+.05*Math.sin(t+i)})`],[1,'rgba(255,200,120,0)']]);const a=.35+i*.27+Math.sin(t*.25+i)*.02;poly(c,[[170,620],[170+Math.cos(a)*1700,620+Math.sin(a)*1700],[170+Math.cos(a+.1)*1700,620+Math.sin(a+.1)*1700]],c.fillStyle)}});
  cam(c,o,.5,c=>c.drawImage(ART.house,-210,-140));
  cam(c,o,.62,c=>{c.save();c.translate(80,1130);c.rotate(Math.sin(t*1.1)*.012);c.drawImage(ART.banana,-450,-1300);c.restore()});
  cam(c,o,.8,c=>c.drawImage(ART.ground,-210,-140))}
function motes(c,t,n,col){for(let i=0;i<n;i++){const q=parts[i],x=(q.x*1300+t*q.v*40+Math.sin(t*q.w+i)*30)%1300-110,y=(q.y*1900-t*q.v*26+3800)%1900,a=.25+.6*Math.abs(Math.sin(t*q.w+i));c.globalAlpha=a*q.a;el(c,x,y,q.r,q.r,col)}c.globalAlpha=1}
function fgLeaves(c,o,t,m=0){cam(c,o,1.7,c=>{c.save();c.translate(-190,2060);c.rotate(Math.sin(t*.9)*.02);c.drawImage(ART.fgleaf,-60,-1090+m);c.restore();c.save();c.translate(1270,2060);c.scale(-1,1);c.rotate(Math.sin(t*.8+1)*.02);c.drawImage(ART.fgleaf,-60,-1090+m+60);c.restore()})}
// ---- shots ----
function s1(c,t){const dive=ei(t,2.12,2.6),o={x:mix(-46,18,ss(t,0,2.3)),y:mix(26,-6,ss(t,0,2.2))+dive*420,z:mix(1,1.09,ss(t,0,2.3))+dive*1.7,r:dive*.05};
  yard(c,o,t);const up=back(t,-.16,.42,1.0),m=env(t),nod=Math.sin(t*3.2)*.02,look=t<1.62?[0,.05]:[mix(0,.75,ss(t,1.7,1.85)),mix(0,.35,ss(t,1.7,2.3))];
  const wave=Math.sin(t*13)*.32*(1-ss(t,1.2,1.5)),tap=ss(t,1.2,1.42),tp=Math.sin(lin(t,1.42,2.1)*TAU*2)*8*tap;
  cam(c,o,1,c=>{pak(c,{x:540,y:975+(1-up)*620,s:1.32,tilt:nod+(t>1.7?.05*ss(t,1.7,1.9):0),sq:Math.sin(lin(t,.18,.75)*Math.PI*2)*.05*(1-lin(t,.18,.75))+m*-.018,mouth:m,round:t>1.6?.5:0,blink:blink(t),brow:.35+m*.5+(t>1.75?.7:0),look,cap:-m*5-(1-lin(t,.2,.7))*18*(t>.15?1:0),capr:nod*-1,
      R:{x:-262,y:-128,a:-.25+wave,p:'open',b:-46},L:{x:mix(250,120,tap),y:mix(150,78,tap)+tp,a:mix(2.6,-1.35,tap),p:tap>.5?'open':'rest',b:mix(-30,-95,tap),f:-1}});
    pond(c,'P1',540,1345,t,c=>{rings(c,960,1335,t,1.72);rings(c,770,1370,t,2.36,1.4)});
    // jumping catfish
    const j=lin(t,1.72,2.38);if(j>0&&j<1){const x=mix(1010,770,j),y=1345-Math.sin(Math.PI*j)*600+20*j;c.save();c.beginPath();c.rect(-400,-600,2000,1960);c.clip();fish(c,'big',{x,y,s:.36,flip:1,rot:mix(1.15,-1.2,j)*-1,ph:t*20,amp:70,look:[.2,.2]});c.restore();for(let i=0;i<10;i++){const u=j-.03*i;if(u>0)el(c,mix(1010,770,u)+Math.sin(i*7)*40,1345-Math.sin(Math.PI*u)*600+i*16+j*60,7-i*.4,9-i*.5,'#d9f2e6')}}
    splash(c,975,1338,t,1.74,.75,1);splash(c,770,1365,t,2.36,1.5,2)});
  fgLeaves(c,o,t);motes(c,t,34,'#fff2b8')}
function under(c,o,t,sc=0){
  cam(c,o,.3,c=>c.drawImage(ART.ub,-500-sc*.3,-40));
  {const m=c,z=ray.getContext('2d');z.setTransform(1,0,0,1,0,0);z.clearRect(0,0,108,192);z.scale(.1,.1);c=z;for(let i=0;i<8;i++){const x=((i*230-sc*.15+400)%1840+1840)%1840-300,a=.10+.07*Math.sin(t*1.3+i*2.1);const g=lg(c,0,-50,0,1500,[[0,`rgba(225,255,190,${a*1.5})`],[1,'rgba(120,230,190,0)']]);poly(c,[[x,-60],[x+70+30*Math.sin(t+i),-60],[x-140+60*Math.sin(t*.7+i),1600],[x-420,1600]],g)}c=m;c.save();c.globalCompositeOperation='lighter';c.imageSmoothingQuality='high';c.drawImage(ray,0,0,W,H);c.restore()}
  cam(c,o,.8,c=>{const x=-700-sc*.8;c.drawImage(ART.um,x,1080);if(x+2700<1400)c.drawImage(ART.um,x+2640,1080)})}
function fgWeed(c,o,t,sc=0){for(let i=0;i<3;i++){const x=((i*1150-sc*1.7)%3450+3450)%3450-1150;c.save();c.translate(x+550,2010);c.transform(1,0,Math.sin(t*1.1+i)*.05,1,0,0);c.globalAlpha=.92;c.drawImage(ART.uf,-550,-900+110);c.restore()}}
function bubbles(c,t,t0,x,y,n,sd,sp=1){seed(sd);for(let i=0;i<n;i++){const d=R(.5),a=t-t0-d,vx=R(-60,60),v=R(260,560)*sp,r=R(6,26),xx=R(-90,90);if(a<0||a>2)continue;const X=x+xx+vx*a+Math.sin(a*7+i)*14,Y=y-v*a;el(c,X,Y,r,r,'rgba(200,245,235,.25)','rgba(235,255,245,.85)',3);el(c,X-r*.35,Y-r*.35,r*.24,r*.2,'#fff')}}
function s2(c,t){const k=ss(t,2.75,4.75),hit=t-4.6,sh=hit>0?Math.exp(-hit*5)*16:0,o={x:Math.sin(t*61)*sh+mix(-40,20,k),y:Math.cos(t*53)*sh,z:mix(1.02,1.16,k)+(hit>0?.05*Math.exp(-hit*3):0)};
  under(c,o,t,mix(0,60,k));
  const s=mix(.34,.86,Math.pow(k,1.4))+(hit>0?.13*back(t,4.6,4.85):0),op=mix(.03,.12,k)+ss(t,4.5,4.72)*.88*(1-.35*ss(t,4.95,5.4));
  const q=tmp.getContext('2d');q.clearRect(0,0,W,H);
  frontFish(q,{x:540+Math.sin(t*1.5)*22*(1-k),y:mix(930,860,k)+Math.sin(t*2)*12,s,open:op,ph:t*5,glow:ss(t,4.4,4.65)*(1-.4*ss(t,4.9,5.4)),rot:Math.sin(t*1.4)*.03});
  q.globalCompositeOperation='source-atop';q.fillStyle=`rgba(22,104,104,${mix(.93,.1,ss(t,2.7,4.4))})`;q.fillRect(0,0,W,H);q.globalCompositeOperation='source-over';
  cam(c,o,1,c=>c.drawImage(tmp,0,0));
  // the unsuspecting little one
  const sc=ss(t,4.42,4.55),fl=ei(t,4.95,5.45),x=mix(250,560,ss(t,2.7,4.4))+fl*900;
  cam(c,o,1.25,c=>fish(c,'small',{x,y:1390+Math.sin(t*3)*14-sc*30+fl*-120,s:.4+.02*sc,ph:t*(t>4.45?16:9),amp:t>4.95?90:46,rot:-.05-sc*.08+Math.sin(t*50)*.03*sc*(1-fl),scare:t>4.45,look:t>4.4?[-.6,-.7]:[.4,0],open:sc*.5}));
  bubbles(c,t,2.5,420,1500,26,3,1.6);bubbles(c,t,4.62,540,1080,16,8);
  fgWeed(c,o,t,mix(0,80,k));motes(c,t,46,'#dff7c4')}
function s3(c,t){const a=t-5.45,gulp=7.28,sc=300+a*1050-ss(t,7.3,8)*350,sh=t>gulp?Math.exp(-(t-gulp)*9)*20:0,o={x:Math.sin(t*70)*sh+Math.sin(t*2)*14,y:Math.cos(t*63)*sh,z:mix(1,1.13,ss(t,6.6,7.35))};
  under(c,o,t,sc);
  c.save();c.globalAlpha=.3*(1-ss(t,7.1,7.35));seed(55);for(let i=0;i<16;i++){const y=R(620,1500),v=R(1500,2600),l=R(140,380),x=1200-((t*v+R(3000))%1700);poly(c,[[x,y],[x+l,y]],null,'#e6ffe6',R(3,6),0)}c.restore();
  const ap=ss(t,5.45,7.2),lunge=ei(t,7.02,gulp),op=t<gulp?.12+.1*Math.sin(t*9)+ss(t,6.75,7.1)*.85:Math.max(0,1-(t-gulp)/.05),after=ss(t,gulp,gulp+.3);
  const bx=mix(-190,380,ap)+lunge*110-after*60,by=1010+Math.sin(t*4)*18,sx=mix(560,850,ss(t,5.45,6.5))-ei(t,6.9,gulp)*95,sy=1000+Math.sin(t*8)*70*(1-ss(t,6.8,7.1))+ss(t,6.85,7.15)*62;
  cam(c,o,1,c=>{
    const small=()=>fish(c,'small',{x:sx,y:sy,s:.3,ph:t*30,amp:95,rot:Math.sin(t*8+1.4)*.16,scare:1,look:[-.8,.1],open:.35+.3*Math.sin(t*14)});
    const big=()=>fish(c,'big',{x:bx,y:by,s:.92,ph:t*(t<gulp?13:5),amp:t<gulp?52:26,rot:t<gulp?-.03*Math.sin(t*4)-ss(t,6.75,7.1)*.07:-.03,open:op,bul:t>gulp?.42*Math.sin(Math.PI*lin(t,gulp,gulp+.62)):0,bp:mix(.8,.38,lin(t,gulp,gulp+.6)),look:t>gulp+.1?[0,.1]:[.5,.05]});
    if(t<gulp){if(t<7.12){big();small()}else{small();big()}}else big();
    if(t<gulp)for(let i=0;i<7;i++){const u=(t*3+i/7)%1;el(c,sx-70-u*220,sy+Math.sin(i*5+t*8)*26,10*(1-u)+2,10*(1-u)+2,'rgba(220,255,240,.35)','rgba(240,255,250,.8)',2)}
    if(t>gulp&&t<gulp+.28){const u=(t-gulp)/.28;c.save();c.translate(bx+370,by);for(let i=0;i<9;i++){const an=-1.3+i*.33;poly(c,[[Math.cos(an)*(70+u*110),Math.sin(an)*(70+u*110)],[Math.cos(an)*(120+u*190),Math.sin(an)*(120+u*190)]],null,`rgba(255,248,200,${1-u})`,12*(1-u)+2,0)}c.restore()}
    bubbles(c,t,7.66,bx+360,by-30,13,14,1.1)});
  fgWeed(c,o,t,sc);motes(c,t*2.2,46,'#dff7c4')}
function calendar(c,x,y,n,flip,t){const w=400,h=440;c.save();c.translate(x,y);
  rr(c,-w/2+14,16,w,h,16,'rgba(40,25,20,.35)');for(let i=2;i>=0;i--)rr(c,-w/2+i*4,i*5,w,h,14,'#e9d9b4',INK,4);
  const pg=(n,sh=0)=>{rr(c,-w/2,0,w,h,14,lg(c,0,0,w,h,[[0,'#fffaea'],[1,'#f1e0ba']]),INK,6);c.fillStyle='#e0483a';c.beginPath();c.roundRect(-w/2+3,3,w-6,92,[12,12,0,0]);c.fill();c.fillStyle='#fff6e0';c.textAlign='center';c.font='800 54px Baloo';c.fillText('UMUR LELE',0,68);c.fillStyle=n==20?'#e0483a':'#3a241c';c.font='800 250px Baloo';c.fillText(n,0,330);c.fillStyle='#7a5a44';c.font='800 58px Baloo';c.fillText('HARI',0,408);if(sh){c.fillStyle=`rgba(60,35,20,${sh})`;c.beginPath();c.roundRect(-w/2,0,w,h,14);c.fill()}};
  pg(Math.min(20,n+(flip>0?2:0)));if(flip>0){const a=flip*Math.PI*.9;c.save();c.transform(1,0,Math.sin(a)*.12,Math.cos(a),0,0);pg(n,Math.sin(a)*.35);c.restore()}
  if(n==20&&t>9.72){const u=eo(t,9.72,10);c.beginPath();c.ellipse(4,245,165,112,-.12,-1.9,-1.9+u*TAU*1.04);P(c,null,'#e0483a',15)}
  for(let i=-3;i<=3;i++){el(c,i*52,10,9,9,INK);pth(c,`M${i*52} 10 q-14 -34 8 -34 q14 4 4 34`,null,'#c9ccd2',7)}c.restore()}
function s4(c,t){const u=ss(t,7.95,10.4),o={x:mix(-30,34,u),y:-10,z:mix(1.03,1.1,u)};yard(c,{x:o.x-190,y:o.y+20,z:o.z+.12},t);
  const f=cl((t-8.55)/1.17,0,.9999)*10,i=f|0,fr=t<8.55?0:t>9.72?0:f-i,n=t<8.55?1:t>=9.72?20:Math.min(19,1+i*2),m=env(t),hit=back(t,9.72,9.95,3);
  cam(c,o,1,c=>{
    el(c,330,1410,230,30,'rgba(40,40,20,.35)');el(c,790,1500,230,32,'rgba(40,40,20,.35)');
    rr(c,772,560,44,900,10,'#8f5f36',INK,6);pth(c,'M784 580 q8 400 0 860',null,'rgba(255,210,150,.4)',6);
    c.save();c.translate(794,620);const z=1+(t>9.72&&t<10.1?.1*Math.sin(lin(t,9.72,10.05)*Math.PI):0);c.scale(z,z);c.rotate(Math.sin(t*5)*.012);calendar(c,0,0,n,fr,t);c.restore();
    // stump + jar with growing fish
    pth(c,'M640 1400 Q640 1370 794 1370 Q948 1370 948 1400 L960 1500 Q800 1530 628 1500Z','#8a5c37',INK,6);el(c,794,1400,154,32,'#d8a869',INK,5);el(c,794,1400,100,19,null,'#a87440',4);el(c,794,1400,50,9,null,'#a87440',4);
    const jy=1270;c.save();rr(c,680,jy-130,228,256,46);c.clip();c.fillStyle='rgba(205,240,225,.45)';c.fillRect(660,jy-140,280,280);c.fillStyle=lg(c,0,jy-80,0,jy+130,[[0,'rgba(120,205,180,.85)'],[1,'rgba(30,115,120,.9)']]);c.fillRect(660,jy-78+Math.sin(t*4)*3,280,220);
    const g=mix(.055,.185,lin(t,8.55,9.75));fish(c,'small',{x:794+Math.sin(t*2.2)*mix(40,12,lin(t,8.55,9.75)),y:jy+30+Math.sin(t*3)*8,s:g,ph:t*12,amp:60,look:[.4,0]});for(let k=0;k<4;k++){const v=(t*.7+k*.27)%1;el(c,730+k*36,jy+110-v*180,4+k,4+k,null,'rgba(255,255,255,.8)',2)}c.restore();
    rr(c,680,jy-130,228,256,46,null,INK,6);rr(c,694,jy-146,200,26,10,'#e0a04a',INK,5);pth(c,`M706 ${jy-70} q-6 80 4 150`,null,'rgba(255,255,255,.8)',10);
    const pt=ss(t,9,9.25),bob=Math.sin(t*3)*6;
    pak(c,{x:338,y:1010+bob*.4,s:1.17,legs:1,tilt:.02+Math.sin(t*2.6)*.018+pt*.04,sq:-m*.018,mouth:m,round:t>9.5&&t<9.9?.5:0,blink:blink(t),brow:.3+m*.5+pt*.3,look:[mix(0,.75,ss(t,8.6,8.75)*(1-ss(t,9.95,10.1))),mix(0,-.12,pt)],cap:-m*4,
      L:{x:mix(205,222,pt),y:mix(-70,-88,pt)+bob,a:mix(.1,.95,pt),p:pt>.3?'point':'open',b:-34,f:-1},R:{x:-190,y:138,a:1.9,p:'grip',b:62}})});
  fgLeaves(c,o,t,130);motes(c,t,34,'#fff2b8')}
function sign(c,x,y,tx,k,r){c.save();c.translate(x,y);c.rotate(r);rr(c,-128,-46,256,96,14,'rgba(20,20,30,.4)');rr(c,-132,-54,264,96,14,lg(c,0,-54,0,42,[[0,'#e9bd78'],[1,'#c08a47']]),INK,6);for(let i=0;i<3;i++)pth(c,`M-116 ${-30+i*24} q110 ${8-i*6} 230 0`,null,'rgba(110,65,30,.35)',4);c.textAlign='center';c.font='800 66px Baloo';c.fillStyle=k;c.fillText(tx,0,17);for(const s of[-1,1])el(c,s*116,-38,6,6,'#5a4030');c.restore()}
function hop(c,k,t,t0,x1,y1,s,rs){const j=lin(t,t0,t0+.62);if(j<=0||j>=1)return;const x=mix(540,x1,j),y=mix(1290,y1,j)-Math.sin(Math.PI*j)*330,d=x1<540;c.save();c.beginPath();c.rect(-300,-500,1700,j<.5?1795:y1+510);c.clip();const vy=-Math.cos(Math.PI*j);fish(c,k,{x,y,s:s*mix(.75,1,lin(j,0,.3)),flip:d,rot:vy*1.0,ph:t*24,amp:70,look:[.3,0],open:.25});c.restore()}
function s5(c,t){const u=ss(t,10.55,13.2),o={x:mix(26,0,u),y:mix(20,-4,u),z:mix(1.1,1.0,eo(t,10.5,11.6))+.05*ss(t,12.7,14.2)};yard(c,o,t);const m=env(t);
  const gl=ss(t,11.3,11.55)*(1-ss(t,12.05,12.25)),gr=ss(t,12.0,12.2)*(1-ss(t,12.72,12.9)),th=back(t,12.85,13.15);
  cam(c,o,1,c=>{
    const b=Math.sin(t*3)*5,hp=Math.sin(lin(t,12.85,13.25)*Math.PI)*34;
    if(t>12.9)for(let i=0;i<26;i++){seed(400+i);const a=t-12.9-R(.15),an=R(-2.7,-.45),v=R(500,1050);if(a<0||a>1.5)continue;const X=540+Math.cos(an)*v*a,Y=760+Math.sin(an)*v*a+650*a*a;c.save();c.translate(X,Y);c.rotate(a*R(3,9));c.globalAlpha=1-ss(a,1,1.5);el(c,0,0,18,18*Math.abs(Math.cos(a*8+i))+2,'#f7c53a',INK,3.5);c.restore()}
    pak(c,{x:540,y:880-hp,s:1.18,legs:1,tilt:-gl*.07+gr*.07+Math.sin(t*2.4)*.015,sq:-m*.018+Math.sin(lin(t,13.2,13.55)*Math.PI)*.05,mouth:Math.max(m,th*.42),blink:blink(t),wink:t>13.3&&t<13.85,brow:.35+m*.4+th*.4,look:[-gl*.8+gr*.8,(gl+gr)*.45],cap:-m*4-hp*.3,
      R:{x:mix(-215,-292,gl),y:mix(100,-10,gl)+b,a:mix(2.4,-1.25,gl)*1,p:gl>.4?'open':'rest',b:mix(40,-20,gl)},
      L:{x:mix(mix(215,292,gr),232,th),y:mix(mix(100,-10,gr),-88,th)+b,a:th>.1?.12:mix(-2.4,1.25,gr),p:th>.1?'thumb':gr>.4?'open':'rest',b:mix(-40,20,gr)-th*45,f:-1}});
    for(const x of[236,844])el(c,x,1690,275,62,'rgba(30,35,15,.45)');el(c,540,1288,150,20,'rgba(30,35,15,.4)');
    pond(c,'P2',236,1370,t,c=>{rings(c,236,1375,t,12.02,.8);for(let i=0;i<2;i++){const a=t*.8+i*3;c.globalAlpha=.55*ss(t,12.4,12.8);el(c,236+Math.cos(a)*120,1372+Math.sin(a)*22,58,11,'#1f3a34',null,0,Math.cos(a)*.2)}c.globalAlpha=1});
    pond(c,'P2',844,1370,t,c=>{rings(c,844,1375,t,12.62,.55);for(let i=0;i<4;i++){const a=-t*1.3+i*1.6;c.globalAlpha=.5;el(c,844+Math.cos(a)*110,1372+Math.sin(a)*22,24,6,'#1f3a34')}c.globalAlpha=1});
    sign(c,236,1560,'BESAR','#7c2417',-.03);sign(c,844,1560,'KECIL','#1d4f7c',.03);
    // bucket
    el(c,540,1520,130,24,'rgba(30,30,15,.4)');hop(c,'big',t,11.4,236,1372,.44);hop(c,'small',t,12.0,844,1372,.2);
    el(c,540,1290,122,30,'#a33d1c',INK,6);el(c,540,1297,106,21,'#2f7f86');
    if(t<11.4)fish(c,'big',{x:560,y:1300,s:.2,rot:-1.2,ph:t*8,amp:20});if(t<12.0)fish(c,'small',{x:505,y:1292+Math.sin(t*9)*6,s:.15,rot:-1.1,ph:t*8,amp:20,scare:1});
    c.beginPath();c.moveTo(418,1290);c.ellipse(540,1290,122,30,0,Math.PI,0,true);c.lineTo(634,1500);c.ellipse(540,1500,94,22,0,0,Math.PI);c.closePath();P(c,lg(c,418,0,662,0,[[0,'#ffb066'],[.3,'#f07c3a'],[1,'#a9431f']]),INK,6);pth(c,'M428 1345 Q540 1392 652 1345',null,'rgba(120,45,20,.55)',9);pth(c,'M446 1330 l14 160',null,'rgba(255,230,180,.7)',10);
    c.beginPath();c.arc(540,1300,122,.12,Math.PI-.12);P(c,null,INK,11);c.beginPath();c.arc(540,1300,122,.12,Math.PI-.12);P(c,null,'#d9dcd8',5);
    splash(c,540,1290,t,11.4,.6,4);splash(c,540,1290,t,12.0,.4,5);splash(c,236,1375,t,12.02,1.15,6);splash(c,844,1375,t,12.62,.55,7);});
  fgLeaves(c,o,t,230);motes(c,t,34,'#fff2b8')}
function waterWipe(c,y,t){ // teal sheet covering from y downwards
  for(const[d,k]of[[0,'#e9fff0'],[26,'#8fd8c4'],[70,'#3fa39b']]){c.beginPath();c.moveTo(-10,H+20);for(let x=-10;x<=W+10;x+=20)c.lineTo(x,y+d+Math.sin(x*.011+t*9)*34+Math.sin(x*.027-t*13)*16);c.lineTo(W+10,H+20);c.closePath();c.fillStyle=k;c.fill()}}
const CAP=[[.02,1.15,['Halo!']],[1.24,2.1,['Saya','*PAK KANTONG*']],[2.85,3.72,['Tahu nggak?']],[3.84,4.36,['Lele itu…']],[4.38,5.34,['Lele itu','*KANIBAL!*']],[5.43,6.0,['Yang *BESAR*']],[6.0,6.48,['bisa makan']],[6.48,7.68,['yang *KECIL!*']],[8.05,8.98,['Makanya…']],[9.09,10.3,['umur','*20 HARI*']],[10.9,11.35,['pisahkan']],[11.35,12.02,['lele *BESAR*']],[12.02,14,['dan *KECIL,* ya!']]];
function caption(c,t){const v=t-D;for(const[a,b,ls]of CAP){if(v<a-.03||v>b)continue;const s=.7+.3*back(v,a-.03,a+.14,2.6),al=lin(v,a-.03,a+.04)*(1-lin(v,b-.1,b-.035));c.save();c.globalAlpha=al;c.translate(540,ls.length>1?235:320);c.scale(s,s);c.rotate(-.012);c.lineJoin='round';
    ls.forEach((l,i)=>{const big=/^\*/.test(l)&&ls.length>1,sz=big?142:110;c.font=`800 ${sz}px Baloo`;c.textAlign='left';const w=l.split('*').map((x,k)=>[x,k%2]),tw=w.reduce((q,[x])=>q+c.measureText(x).width,0);
      for(const p of[0,1,2]){let x=-tw/2;for(const[s0,h]of w){const y=i*138+(p==0?10:0);if(p<2){c.strokeStyle=p?INK:'rgba(30,14,10,.55)';c.lineWidth=p?26:30;c.strokeText(s0,x,y)}else{c.fillStyle=h?'#ffd23c':'#fffaf0';c.fillText(s0,x,y)}x+=c.measureText(s0).width}}});c.restore()}}
function frame(t){const c=cx;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.filter='none';
  const U=t>=2.56&&t<8.0;
  if(t<2.56)s1(c,t);else if(t<5.45)s2(c,t);else if(t<8.0)s3(c,t);else if(t<10.62)s4(c,t);else s5(c,t);
  if(t>2.3&&t<2.56)waterWipe(c,mix(2000,-160,ei(t,2.3,2.55)),t);
  if(t>=2.56&&t<2.95){c.fillStyle=`rgba(63,163,155,${1-ss(t,2.56,2.92)})`;c.fillRect(0,0,W,H)}
  if(t>7.82&&t<8.0){c.fillStyle=`rgba(63,163,155,${ss(t,7.8,7.99)})`;c.fillRect(0,0,W,H)}
  if(t>=8.0&&t<8.32)waterWipe(c,mix(-160,2050,eo(t,8.0,8.3)),t);
  if(t>5.45&&t<5.62){c.save();c.globalAlpha=.7*(1-lin(t,5.45,5.62));c.fillStyle='#d8fff0';c.fillRect(0,0,W,H);c.restore()}
  // calendar page flies through the lens
  if(t>10.36&&t<10.92){const u=lin(t,10.36,10.62),v=lin(t,10.62,10.92),s=mix(1,6.2,u*u*u);c.save();c.translate(mix(794,540,u)-v*v*2600,mix(840,900,u)-v*500);c.rotate(mix(0,-.35,u)-v*.7);c.scale(s,s);rr(c,-200,-220,400,440,14,'#fbf0d2',INK,4);c.fillStyle='#e0483a';c.fillRect(-197,-217,394,90);c.font='800 250px Baloo';c.textAlign='center';c.fillText('20',0,110);c.restore()}
  // bloom, grade, vignette, grain
  const b=bloom.getContext('2d');b.globalCompositeOperation='copy';b.filter='blur(7px) contrast(1.3) brightness(.86)';b.drawImage(C,0,0,270,480);b.filter='none';
  c.save();c.globalCompositeOperation='screen';c.globalAlpha=.24;c.imageSmoothingQuality='medium';c.drawImage(bloom,0,0,W,H);c.restore();
  c.drawImage(U?vigU:vig,0,0,W,H);
  c.save();c.globalCompositeOperation='overlay';c.globalAlpha=.16;const g=(t*12)|0;c.drawImage(grain[g%3],-((g*97)%200),-((g*61)%200));c.restore();
  caption(c,t)}
async function init(){ENV=await(await fetch('env.json')).json();const f=new FontFace('Baloo','url(baloo.woff2)',{weight:'800'});await f.load();document.fonts.add(f);
  C=document.getElementById('c');cx=C.getContext('2d');bloom=cv(270,480);tmp=cv(W,H);ray=cv(108,192);
  buildYard();buildPond('P1',500,112,500);buildPond('P2',246,58,300);buildWater();buildPak();
  buildFish('big',{seed:3,c:['#333f33','#4f5c42','#7b8058','#cbbd8a','#efe0b4'],spot:'#36422f',spot2:'#828a58',fin:'#4c553f',fin2:'#77704f',bar:'#6d6548',eye:1,iris:'#e8c848',angry:1});
  buildFish('small',{seed:4,c:['#6d6a58','#99917a','#c4b493','#f1dcb4','#fff0d0'],spot:'#7b745c',spot2:'#b3a680',fin:'#9d8f70',fin2:'#c9b48a',bar:'#a08e6c',eye:2.05,iris:'#fffdf2'});
  buildFront();buildUnder();seed(8);for(let i=0;i<60;i++)parts.push({x:R(),y:R(),v:R(.3,1.4),w:R(.5,2.2),r:R(1.5,5.5),a:R(.3,.9)});
  for(let k=0;k<3;k++){const g=cv(1300,2130),q=cv(650,1065),z=q.getContext('2d'),d=z.createImageData(650,1065);for(let i=0;i<d.data.length;i+=4){const v=128+R(-90,90);d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}z.putImageData(d,0,0);g.getContext('2d').drawImage(q,0,0,1300,2130);grain.push(g)}
  const V=(a,k)=>{const v=cv(270,480),z=v.getContext('2d');z.scale(270/W,480/H);z.fillStyle=rg(z,540,900,480,1250,[[0,'rgba(0,0,0,0)'],[1,a]]);z.fillRect(0,0,W,H);z.fillStyle=lg(z,0,0,0,560,[[0,k],[1,'rgba(0,0,0,0)']]);z.fillRect(0,0,W,H);return v};
  vig=V('rgba(70,26,20,.45)','rgba(60,60,70,.06)');vigU=V('rgba(2,24,34,.8)','rgba(4,50,50,.25)');return 1}
