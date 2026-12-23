const TEAL=[46,140,136];
function sky25(c){c.save();c.imageSmoothingQuality='medium';const sh=-CAM.a*1050-CAM.x*.05;c.translate(540+sh,CAM.hz);c.scale(1.5,1.5);const m=MIP.sky25[1];c.drawImage(m,-750,-1085,1500,2200);c.restore();c.fillStyle=lg(c,0,0,0,CAM.hz-60,[[0,'rgba(84,178,208,.9)'],[.45,'rgba(120,190,190,.5)'],[1,'rgba(255,220,160,0)']]);c.fillRect(0,0,W,CAM.hz)}
function beams(c,t){c.save();c.globalCompositeOperation='lighter';const sx=150-CAM.a*900,sy=CAM.hz-270;for(let i=0;i<6;i++){const a=.3+i*.24+Math.sin(t*.25+i)*.03;poly(c,[[sx,sy],[sx+Math.cos(a)*1900,sy+Math.sin(a)*1900],[sx+Math.cos(a+.1)*1900,sy+Math.sin(a+.1)*1900]],lg(c,sx,sy,sx+750,sy+950,[[0,'rgba(255,225,150,0)'],[.18,`rgba(255,225,150,${.15+.05*Math.sin(t+i)})`],[1,'rgba(255,200,120,0)']]))}c.restore();
  c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,sx,sy,10,480,[[0,'rgba(255,236,170,.7)'],[.3,'rgba(255,205,120,.2)'],[1,'rgba(255,190,110,0)']]);c.fillRect(0,0,W,H);c.restore()}
function garden(c,t,near){ // everything behind the action, far to near
  sky25(c);plane(c,'lawn',-1300,-1400,9000);
  c.fillStyle=lg(c,0,CAM.hz-60,0,CAM.hz+190,[[0,'rgba(255,214,150,0)'],[.28,'rgba(255,214,150,.75)'],[1,'rgba(255,214,150,0)']]);c.fillRect(0,CAM.hz-60,W,250);
  const L=[];const S=(Z,f)=>L.push([Z,f]);
  for(const[x,z,s,f]of[[-1500,3300,2.1,0],[-650,3500,1.7,1],[1500,2700,2.3,1],[2500,2900,2.4,0],[620,3000,2.2,0],[-2400,3000,2.4,0]])S(z,()=>spr(c,'tree',x,20,z,s,.5,.98,{flip:f}));
  S(1900,()=>{const d=P3(300,0,1900)[3];dyn(c,d,c=>quad3(c,ART.side,215,2500,215,1701,-900,0,20))});S(1700,()=>spr(c,'house',30,0,1700,2.05,0,.95));
  for(const[x,z,s]of[[420,1560,.95],[1130,1540,1],[1650,1500,.9],[250,1450,.8]])S(z,()=>{shade(c,x,z,75*s,40*s,.3);spr(c,'pot',x,0,z,s*1.1,.5,.98)});
  // fence runs away from the lens
  for(let i=0;i<13;i++){const z=-60+i*150,x=-640-i*4;S(z,()=>{spr(c,'post',x,0,z,.95,.5,.98)});if(i<12)S(z+74,()=>{const z2=z+150;for(const y of[-320,-170]){const a=P3(x,y,z),b=P3(x-4,y,z2);if(a[3]<120)continue;const wa=9*a[2],wb=9*b[2];poly(c,[[a[0],a[1]-wa],[b[0],b[1]-wb],[b[0],b[1]+wb],[a[0],a[1]+wa]],'#c0904a',INK,2.5*a[2])}})}
  for(const[x,z,s,f]of[[-470,620,.86,0],[-900,1250,1.0,1],[760,900,.9,1]])S(z,()=>{shade(c,x+30,z-40,170,90,.35);spr(c,'banana',x,0,z,s,.5,.867,{flip:f,sk:Math.sin(t*1.1+z)*.012})});
  for(const[x,z,k,s,p]of ART.tufts)if(z>near)S(z,()=>spr(c,'tuft'+k,x,4,z,s,.5,.98,{sk:Math.sin(t*1.6+p)*.05}));
  L.sort((a,b)=>b[0]-a[0]).forEach(q=>q[1]());beams(c,t)}
function fore(c,t,near){for(const[x,z,k,s,p]of ART.tufts)if(z<=near&&Math.abs(x)>330)spr(c,'tuft'+k,x,4,z,s,.5,.98,{sk:Math.sin(t*1.6+p)*.05});
  for(let i=0;i<46;i++){const q=parts[i],X=(q.x-.5)*1500+CAM.x+Math.sin(t*q.w+i)*40,Z=CAM.z+200+q.v*1100,Y=-1250+((q.y*1300-t*30*q.v)%1300+1300)%1300;spr(c,'dot',X,Y,Z,.22*q.a+.1,.5,.5,{al:.35+.5*Math.abs(Math.sin(t*q.w+i))})}}
function leafy(c,X,Y,Z,s,t,f,r=0){spr(c,'fgsharp',X,Y,Z,s,.07,.99,{flip:f,rot:Math.sin(t*.9+X)*.025+r})}
function g1(c,t){const u=eo(t,0,2.3),dv=ei(t,2.1,2.56);orbit(0,-40,mix(1820,1190,u)-dv*420,mix(.34,-.13,ss(t,0,2.25)));CAM.y=mix(-560,-690,ss(t,0,2.2))+dv*260;CAM.hz=mix(840,800,u)-dv*250;
  const dp=P3(0,0,0)[3];CAM.focus=mix(620,dp-90*ss(t,1.5,1.8),ss(t,.02,.36));CAM.ap=mix(13,5.5,ss(t,1.4,1.75));garden(c,t,-60);
  const up=back(t,-.16,.42,1.1),m=env(t),nod=Math.sin(t*3.2)*.02,wave=Math.sin(t*13)*.32*(1-ss(t,1.2,1.5)),tap=ss(t,1.2,1.42),tp=Math.sin(lin(t,1.42,2.1)*TAU*2)*8*tap,lk=ss(t,1.72,1.88);
  pakW(c,0,-90+(1-up)*420,20,1.2,{yaw:mix(.05,-.02,tap)+lk*.42-(1-ss(t,.1,.5))*.45,pit:.12-lk*.1,tilt:nod,sq:Math.sin(lin(t,.18,.75)*TAU)*.05*(1-lin(t,.18,.75))-m*.018,mouth:m,round:t>1.6&&t<1.75?.5:0,blink:blink(t),brow:.35+m*.5+lk*.7,look:[lk*.5,.05+lk*mix(-.5,.6,ss(t,1.8,2.3))],cap:-m*5-(1-lin(t,.2,.7))*14*(t>.15?1:0),
    R:{x:-262,y:-128,a:-.25+wave,p:'open',b:-46},L:{x:mix(250,120,tap),y:mix(150,78,tap)+tp,a:mix(2.6,-1.35,tap),p:tap>.5?'open':'rest',b:mix(-30,-95,tap),f:-1}});
  dyn(c,P3(0,0,-440)[3],c=>{tank(c,0,-440,325,340,t,c=>{rings3(c,250,-322,-380,t,1.7,.7);rings3(c,120,-322,-590,t,2.34,1.1)})});
  const j=lin(t,1.7,2.36);splash3(c,262,-322,-380,t,1.72,.5,1);
  if(j>0&&j<1){const X=mix(268,120,j),Z=mix(-380,-600,j),Y=-300-Math.sin(Math.PI*j)*190,d=P3(X,Y,Z)[3];dyn(c,d,c=>{c.save();const w=P3(X,-322,Z)[1];c.beginPath();c.rect(-500,-900,2100,900+w+6);c.clip();fish3(c,'big',{X,Y,Z,s:.27,yaw:Math.PI+.75,rot:mix(-1.0,1.05,j)*1,ph:t*20,amp:110,look:[.3,.1]});c.restore()});for(let i=0;i<14;i++){const v=j-.03*i;if(v>0){const q=P3(mix(268,120,v)+Math.sin(i*7)*26,-300-Math.sin(Math.PI*v)*190+i*9+j*40,mix(-380,-600,v)+Math.cos(i*5)*30);el(c,q[0],q[1],5.5*q[2]*(1-i*.05),7*q[2]*(1-i*.05),i%3?'#cdeee3':'#fffbe6','rgba(30,70,80,.5)',2)}}}
  splash3(c,120,-322,-590,t,2.34,.85,2);
  fore(c,t,-60);leafy(c,-360,300,-1010,.62,t,0);leafy(c,500,330,-1080,.66,t,1);leafy(c,-640,170,-760,.6,t,0,.1);leafy(c,680,170,-700,.6,t,1,-.1);
  if(t<.75){leafy(c,-120,60,-1450,.42,t,0,.1)}}
function sea(c,t,near,k=1){c.drawImage(MIP.ub25[1],-790-CAM.a*380,-60+(CAM.hz-900)*.5,2700*.95,2000);
  const z=ray.getContext('2d');z.setTransform(1,0,0,1,0,0);z.clearRect(0,0,108,192);z.scale(.1,.1);for(let i=0;i<8;i++){const x=((i*230-CAM.a*700-CAM.x*.12)%1840+1840)%1840-300,a=.12+.08*Math.sin(t*1.3+i*2.1);poly(z,[[x,-60],[x+80+30*Math.sin(t+i),-60],[x-140+60*Math.sin(t*.7+i),1700],[x-440,1700]],lg(z,0,-50,0,1600,[[0,`rgba(225,255,190,${a*1.6})`],[1,'rgba(120,230,190,0)']]))}
  plane(c,'sand',0,0,4200);c.fillStyle=lg(c,0,CAM.hz+40,0,CAM.hz+560,[[0,'rgba(38,128,126,1)'],[.25,'rgba(38,128,126,.85)'],[1,'rgba(20,92,94,.12)']]);c.fillRect(0,CAM.hz+40,W,H);c.fillStyle=lg(c,0,CAM.hz-520,0,CAM.hz+50,[[0,'rgba(38,128,126,0)'],[1,'rgba(38,128,126,1)']]);c.fillRect(0,CAM.hz-520,W,561);
  // caustic net sliding over the sand
  c.save();c.globalCompositeOperation='lighter';for(let i=0;i<16;i++){const p=[];for(let j=0;j<=14;j++){const X=Math.round(CAM.x/200)*200-1400+j*200,Z=Math.round(CAM.z/170)*170+300+i*170;const q=P3(X+Math.sin(t*1.7+j+i*2)*70,0,Z+Math.sin(t*1.3+j*1.7+i)*70);p.push(q)}for(let j=0;j<14;j++){const d=Math.min(p[j][3],p[j+1][3]);if(d>420)poly(c,[p[j],p[j+1]],null,`rgba(215,255,200,${.13*lin(d,420,800)*Math.exp(-d/2600)})`,Math.min(8,6*p[j][2]),0)}}c.restore();
  c.save();c.globalCompositeOperation='lighter';c.imageSmoothingQuality='high';c.drawImage(ray,0,0,W,H);c.restore();
  weeds(c,t,near,1e9)}
function weeds(c,t,lo,hi){const L=[],s=Math.sin(CAM.a),co=Math.cos(CAM.a);for(const[a,b,n,w,p]of ART.weeds){const X=((a-CAM.x)%4400+4400)%4400-2200+CAM.x,Z=((b-CAM.z)%3600+3600)%3600-500+CAM.z,d=(X-CAM.x)*s+(Z-CAM.z)*co;if(d<=lo||d>hi||d<100)continue;const xc=(X-CAM.x)*co-(Z-CAM.z)*s;if(d<hi&&d<1500&&Math.abs(xc)<(d<lo+1?0:d<900?170:0))continue;L.push([d,()=>spr(c,n,X,14,Z,w*(n[0]=='r'?.8:.62),.5,.98,{al:cl(1.15-d/2900,0,1),sk:n[0]=='w'?Math.sin(t*1.3+p)*.09:0})])}L.sort((x,y)=>y[0]-x[0]).forEach(q=>q[1]())}
function dust(c,t,n=60){for(let i=0;i<n;i++){const q=parts[i%60],X=CAM.x+((q.x*1900+i*37-CAM.x*1.0+t*20)%1900+1900)%1900-950,Z=CAM.z+180+(i*83%1300),Y=CAM.y-700+((q.y*1300-t*36*q.v)%1300+1300)%1300;spr(c,'dot',X,Y,Z,.12+.16*q.a,.5,.5,{al:.5*q.a})}}
function bub3(c,t,t0,X,Y,Z,n,sd,sp=1){seed(sd);for(let i=0;i<n;i++){const d=R(.5),a=t-t0-d,vx=R(-60,60),v=R(260,520)*sp,r=R(5,20),x=R(-80,80),z=R(-160,160);if(a<0||a>2)continue;const q=P3(X+x+vx*a+Math.sin(a*7+i)*14,Y-v*a,Z+z);if(q[3]<120)continue;const k=r*q[2];el(c,q[0],q[1],k,k,'rgba(200,245,235,.22)','rgba(235,255,245,.85)',3);el(c,q[0]-k*.35,q[1]-k*.35,k*.24,k*.2,'#fff')}}
const hz=(d,m=2700)=>[...TEAL,cl((d-900)/m,0,.94).toFixed(3)];
function g2(c,t){const k=ss(t,2.7,4.7),hit=t-4.6,sh=hit>0?Math.exp(-hit*5)*15:0;CAM.a=mix(.26,-.05,ss(t,2.56,4.6));CAM.x=mix(-430,40,ss(t,2.56,4.6))+Math.sin(t*61)*sh;CAM.z=mix(-1420,-1250,k);CAM.y=mix(-560,-400,ss(t,2.56,3.6))+Math.cos(t*53)*sh;CAM.hz=mix(760,900,ss(t,2.56,3.6));CAM.ap=12;
  const zb=mix(2700,-240,Math.pow(k,.92))-(hit>0?150*back(t,4.6,4.85,2):0),xb=mix(330,0,k),B=P3(xb,-480,zb);
  const sc=ss(t,4.42,4.55),fl=ei(t,4.9,5.4),X=mix(-250,-40,ss(t,2.6,4.4))+fl*260,Z=-500-fl*640,Sm=P3(X,-150,Z);CAM.focus=mix(Sm[3],B[3],ss(t,3.5,3.95));CAM.ap=mix(13,5,ss(t,4.2,4.5));
  sea(c,t,Math.max(B[3],200));poly(c,ring3(xb,0,zb,230),`rgba(5,40,45,${.4*k})`);
  const op=mix(.03,.12,k)+ss(t,4.5,4.72)*.88*(1-.35*ss(t,4.95,5.4));
  dyn(c,B[3],c=>frontFish25(c,{x:B[0],y:B[1]+Math.sin(t*2)*10,s:.66*B[2],open:op,ph:t*5,glow:ss(t,4.4,4.65)*(1-.4*ss(t,4.9,5.4)),rot:Math.sin(t*1.4)*.035,par:(CAM.a*260+Math.sin(t*1.9)*40)}),hz(B[3]));
  bub3(c,t,2.5,-120,-150,-560,24,3,1.2);bub3(c,t,4.62,0,-380,zb-220,16,8);
  weeds(c,t,Math.min(Sm[3],B[3]),B[3]);poly(c,ring3(X,0,Z,90),'rgba(5,40,45,.35)');
  if(Sm[3]>170)dyn(c,Sm[3],c=>fish3(c,'small',{X,Y:-170+Math.sin(t*3)*12-sc*26-fl*150,Z,s:.27,yaw:mix(.35,-.15,ss(t,2.6,4.3))-ss(t,4.4,4.5)*.35-ss(t,4.85,5)*.55,ph:t*(t>4.45?17:9),amp:t>4.9?170:95,bob:20,rot:Math.sin(t*50)*.03*sc*(1-fl),scare:t>4.45,look:t>4.4?[-.6,-.7]:[.4,0],open:sc*.5}));
  weeds(c,t,0,Math.min(Sm[3],B[3]));dust(c,t)}
function g3(c,t){const a=t-5.45,gulp=7.28,V=a*1000-ss(t,7.3,8)*300,sh=t>gulp?Math.exp(-(t-gulp)*9)*18:0,ang=mix(-.74,-.1,ss(t,5.45,7.1))+.12*ss(t,7.3,8);
  orbit(V+Math.sin(t*70)*sh,0,mix(1290,1130,ss(t,5.6,7.3)),ang);CAM.y=mix(-300,-430,ss(t,5.45,7))+Math.cos(t*63)*sh;CAM.hz=mix(1000,900,ss(t,5.45,7));CAM.ap=11;
  const ap=ss(t,5.45,7.15),lu=ei(t,7.02,gulp),op=t<gulp?.12+.1*Math.sin(t*9)+ss(t,6.75,7.1)*.85:Math.max(0,1-(t-gulp)/.05),af=ss(t,gulp,gulp+.3);
  const bx=V+mix(-560,-170,ap)+lu*110-af*40,by=-440+Math.sin(t*4)*14,sx=V+mix(130,305,ss(t,5.45,6.5))-ei(t,6.9,gulp)*95,sy=-450+Math.sin(t*8)*60*(1-ss(t,6.8,7.1))+ss(t,6.85,7.15)*62;
  const B=P3(bx+200,by,0),S=P3(sx,sy,0);CAM.focus=mix(S[3],B[3],ss(t,5.9,6.6));sea(c,t,B[3]+120);poly(c,ring3(bx,0,0,260),'rgba(5,40,45,.34)');poly(c,ring3(sx,0,0,90),'rgba(5,40,45,.3)');
  const small=()=>dyn(c,S[3],c=>fish3(c,'small',{X:sx,Y:sy,Z:0,s:.3,ph:t*30,amp:190,bob:26,rot:Math.sin(t*8+1.4)*.15,scare:1,look:[-.8,.1],open:.35+.3*Math.sin(t*14)}));
  const big=()=>dyn(c,B[3],c=>fish3(c,'big',{X:bx,Y:by,Z:0,s:.86,ph:t*(t<gulp?12:5),amp:t<gulp?170:80,bob:22,rot:t<gulp?-.03*Math.sin(t*4)-ss(t,6.75,7.1)*.07:-.03,open:op,bul:t>gulp?.42*Math.sin(Math.PI*lin(t,gulp,gulp+.62)):0,bp:mix(.8,.38,lin(t,gulp,gulp+.6)),look:t>gulp+.1?[0,.1]:[.5,.05]}));
  if(t<7.12){big();small()}else if(t<gulp){small();big()}else big();
  if(t<gulp)for(let i=0;i<9;i++){const u=(t*3+i/9)%1,q=P3(sx-90-u*300,sy+Math.sin(i*5+t*8)*26,Math.cos(i*3)*50),r=10*(1-u)*q[2]+2;el(c,q[0],q[1],r,r,'rgba(220,255,240,.3)','rgba(240,255,250,.8)',2)}
  if(t>gulp&&t<gulp+.28){const u=(t-gulp)/.28,q=P3(bx+345,by,0);c.save();c.translate(q[0],q[1]);for(let i=0;i<9;i++){const an=-1.3+i*.33;poly(c,[[Math.cos(an)*(70+u*110),Math.sin(an)*(70+u*110)],[Math.cos(an)*(120+u*190),Math.sin(an)*(120+u*190)]],null,`rgba(255,248,200,${1-u})`,12*(1-u)+2,0)}c.restore()}
  bub3(c,t,7.6,bx+340,by-20,0,13,14,1.1);weeds(c,t,0,640);dust(c,t)}
function jar(c,t){pth(c,'',null);const jy=1270;c.save();rr(c,680,jy-130,228,256,46);c.clip();c.fillStyle='rgba(205,240,225,.45)';c.fillRect(660,jy-140,280,280);c.fillStyle=lg(c,0,jy-80,0,jy+130,[[0,'rgba(120,205,180,.8)'],[1,'rgba(30,115,120,.88)']]);c.fillRect(660,jy-78+Math.sin(t*4)*3,280,220);
  const g=mix(.055,.185,lin(t,8.55,9.75)),px=-CAM.a*70;el(c,794+px,jy-76,112,10,'rgba(225,255,240,.6)');fish(c,'small',{x:794+px+Math.sin(t*2.2)*mix(40,12,lin(t,8.55,9.75)),y:jy+30+Math.sin(t*3)*8,s:g,ph:t*12,amp:60,look:[.4,0]});for(let k=0;k<4;k++){const v=(t*.7+k*.27)%1;el(c,730+k*36+px*.6,jy+110-v*180,4+k,4+k,null,'rgba(255,255,255,.8)',2)}c.restore();
  rr(c,680,jy-130,228,256,46,null,INK,6);rr(c,694,jy-146,200,26,10,'#e0a04a',INK,5);const h=706-CAM.a*90+16;pth(c,`M${h} ${jy-70} q-6 80 4 150`,null,'rgba(255,255,255,.85)',10);pth(c,`M${h+168} ${jy-30} q4 50 -2 90`,null,'rgba(255,255,255,.4)',6)}
let CALC;
function g4(c,t){const u=ss(t,7.95,10.4);orbit(0,-60,mix(1400,1190,u),mix(-.36,.24,ss(t,7.9,10.3)));CAM.y=mix(-700,-650,u);CAM.hz=mix(800,830,u);CAM.ap=14;
  const f=cl((t-8.55)/1.17,0,.9999)*10,i=f|0,fr=t<8.55||t>9.72?0:f-i,n=t<8.55?1:t>=9.72?20:Math.min(19,1+i*2),m=env(t),pt=ss(t,9,9.25),bob=Math.sin(t*3)*6,ps=1.08,PX=-235,cx0=225,cz=-40,be=-.2;
  const dP=P3(PX,0,0)[3],dC=P3(cx0,0,cz-60)[3];CAM.focus=mix(dP,dC,ss(t,9.55,9.8)*.9);garden(c,t,40);
  pakShadow(c,PX,0,ps);shade(c,cx0+90,cz-150,190,130,.36);
  const tn=ss(t,8.62,8.82)*(1-ss(t,9.98,10.15));
  const drawPak=()=>pakW(c,PX,0,0,ps,{legs:1,yaw:.05+tn*.5-ss(t,10,10.2)*.1,pit:.12-tn*.1,tilt:.02+Math.sin(t*2.6)*.018+pt*.03,sq:-m*.018,mouth:m,round:t>9.5&&t<9.9?.5:0,blink:blink(t),brow:.3+m*.5+pt*.3,look:[tn*.5,-tn*.12],cap:-m*4,L:{x:mix(215,238,pt),y:mix(-60,-86,pt)+bob,a:mix(.1,.95,pt),p:pt>.3?'point':'open',b:-34,f:-1},R:{x:-190,y:138,a:1.9,p:'grip',b:62}});
  // calendar board: painted flat, then stood up as a panel in space
  const z=CALC.getContext('2d');z.setTransform(1,0,0,1,0,0);z.clearRect(0,0,520,1000);const zz=1+(t>9.72&&t<10.1?.08*Math.sin(lin(t,9.72,10.05)*Math.PI):0);calendar(z,260,480,n,fr,t);
  dyn(c,dC+60,c=>{cyl(c,ART.bark,cx0,cz+22,20,-890,0,{n:12,ink:4});const w=212*zz,X0=cx0-w*Math.cos(be),X1=cx0+w*Math.cos(be),Z0=cz-w*Math.sin(be),Z1=cz+w*Math.sin(be),top=-845,sc=.815*zz,Yt=top-480*sc,Yb=top+520*sc;
    for(let j=5;j>0;j--){const o=j*3,a=P3(X0+34+o*.2,top+8*sc,Z0+o),b=P3(X1-34+o*.2,top+8*sc,Z1+o),d=P3(X1-34+o*.2,top+446*sc,Z1+o),e=P3(X0+34+o*.2,top+446*sc,Z0+o);poly(c,[a,b,d,e],j==5?'#6b4a30':'#d8c69c',INK,2)}quad3(c,CALC,X0,Z0,X1,Z1,Yt,Yb,48)});
  drawPak();
  const sX=cx0+22,sZ=-230;shade(c,sX+30,sZ-50,160,95,.4);dyn(c,P3(sX,0,sZ)[3],c=>{const k=P3(sX,0,sZ)[2],T=cyl(c,ART.bark,sX,sZ,112,-112,0,{Rb:126,ink:5});poly(c,T,'#d8a869',INK,5*k);for(const r of[80,48,20])poly(c,ring3(sX,-112,sZ,r,40),null,'#a87440',4*k);poly(c,ring3(sX+14,-112,sZ-8,84,40),'rgba(60,30,15,.35)');const q=P3(sX,-108,sZ);c.save();c.translate(q[0],q[1]);c.scale(.76*q[2],.76*q[2]);c.translate(-794,-1398);jar(c,t);c.restore()});
  fore(c,t,40);leafy(c,-420,110,-1000,.55,t,0);leafy(c,560,130,-900,.6,t,1);if(t<9.1)leafy(c,-760,-240,-900,.55,t,0,.35)}
function g5(c,t){const u=eo(t,10.55,11.9),dr=ss(t,11.6,14.2);orbit(0,-90,mix(900,1330,u)-dr*110,mix(.42,.1,ss(t,10.55,11.9))-dr*.16);CAM.y=mix(-980,-690,u);CAM.hz=mix(470,790,u)+dr*10;CAM.ap=13;const m=env(t),Z0=90;
  const gl=ss(t,11.3,11.55)*(1-ss(t,12.05,12.25)),gr=ss(t,12.0,12.2)*(1-ss(t,12.72,12.9)),th=back(t,12.85,13.15),hp=Math.sin(lin(t,12.85,13.25)*Math.PI)*46,b=Math.sin(t*3)*5;
  const dB=P3(0,0,-430)[3],dP=P3(0,0,Z0)[3];CAM.focus=mix(dB,dP-150*(1-ss(t,12.6,12.9)),ss(t,10.95,11.35));CAM.ap=mix(14,4.5,ss(t,11.0,11.35))+6*ss(t,12.7,13);garden(c,t,60);pakShadow(c,0,Z0,1.1,hp);
  const coins=fr=>{if(t>12.9)for(let i=0;i<34;i++){seed(400+i);const a=t-12.9-R(.12),an=R(TAU),v=R(120,420),up=R(620,1150),vz=R(-900,260),w=R(4,10);if(a<0||a>1.5)continue;const Z=Z0+vz*a;if((Z<Z0)!=fr)continue;const Y=-640-up*a+900*a*a;if(Y>0)continue;spr(c,'coin',Math.sign(Math.cos(an))*(70+(140+Math.abs(Math.cos(an))*v)*a*1.5),Y,Z,.42,.5,.5,{sx:Math.max(.12,Math.abs(Math.cos(a*w+i))),rot:a*w*.4,al:1-ss(a,1.1,1.5)})}};coins(false);
  pakW(c,0,-hp,Z0,1.1,{legs:1,yaw:-gl*.5+gr*.5-.02,pit:.12+(gl+gr)*.35,tilt:-gl*.05+gr*.05+Math.sin(t*2.4)*.015,sq:-m*.018+Math.sin(lin(t,13.2,13.55)*Math.PI)*.05,mouth:Math.max(m,th*.42),blink:blink(t),wink:t>13.3&&t<13.85,brow:.35+m*.4+th*.4,look:[-gl*.5+gr*.5,(gl+gr)*.4],cap:-m*4-hp*.3,
    R:{x:mix(-215,-292,gl),y:mix(100,-10,gl)+b,a:mix(2.4,-1.25,gl),p:gl>.4?'open':'rest',b:mix(40,-20,gl)},L:{x:mix(mix(215,292,gr),232,th),y:mix(mix(100,-10,gr),-88,th)+b,a:th>.1?.12:mix(-2.4,1.25,gr),p:th>.1?'thumb':gr>.4?'open':'rest',b:mix(-40,20,gr)-th*45,f:-1}});
  const TX=232,TZ=-300,TR=172,TH=235,wy=-TH+20;
  for(const s of[-1,1]){shade(c,s*TX+60,TZ-70,TR*1.15,TR*1.1,.42);dyn(c,P3(s*TX,0,TZ)[3],c=>{tank(c,s*TX,TZ,TR,TH,t,c=>{rings3(c,s*TX,wy,TZ,t,s<0?12.02:12.62,s<0?.7:.42);const N=s<0?2:4;for(let i=0;i<N;i++){const a=s*t*(s<0?.8:1.3)+i*TAU/N,q=P3(s*TX+Math.cos(a)*105,wy,TZ+Math.sin(a)*100);c.globalAlpha=.5*(s<0?ss(t,12.4,12.8):1);el(c,q[0],q[1],(s<0?48:20)*q[2],(s<0?10:5)*q[2],'#143230',null,0,Math.cos(a)*-.3)}c.globalAlpha=1});
    const q=P3(s*TX*.98,-TH*.45,TZ-TR-6);c.save();c.translate(q[0],q[1]);c.scale(.78*q[2],.78*q[2]);sign(c,0,0,s<0?'BESAR':'KECIL',s<0?'#7c2417':'#1d4f7c',s*.03);c.restore()})}
  const bz=-440,bh=165,hop3=(k,t0,x1,s,yw)=>{const j=lin(t,t0,t0+.62);if(j<=0||j>=1)return;const X=mix(0,x1,j),Z=mix(bz,TZ,j)-Math.sin(Math.PI*j)*110,Y=mix(-bh,wy,j)-Math.sin(Math.PI*j)*175;dyn(c,P3(X,Y,Z)[3],c=>{c.save();const w=j<.5?P3(0,-bh+8,bz)[1]:P3(x1,wy,TZ)[1];c.beginPath();c.rect(-500,-900,2100,900+w+4);c.clip();fish3(c,k,{X,Y,Z,s:s*mix(.75,1,lin(j,0,.3)),yaw:yw+mix(-.5,.4,j)*(x1<0?-1:1),rot:-Math.cos(Math.PI*j)*1.0,ph:t*24,amp:120,look:[.3,0],open:.25});c.restore()})};
  shade(c,30,bz-30,95,70,.42);dyn(c,P3(0,0,bz)[3],c=>{const k=P3(0,-bh,bz)[2],T=cyl(c,ART.buck,0,bz,84,-bh,0,{Rb:64,n:40,ink:5*k});poly(c,T,'#a33d1c',INK,9*k);poly(c,ring3(0,-bh+14,bz,76),'#2f7f86');
    if(t<11.4)fish3(c,'big',{X:14,Y:-bh+4,Z:bz,s:.13,rot:-1.1,ph:t*8,amp:40});if(t<12)fish3(c,'small',{X:-26,Y:-bh+Math.sin(t*9)*4,Z:bz-10,s:.1,rot:-1.1,ph:t*8,amp:40,scare:1});
    const F=ring3(0,-bh,bz,84,30,viewA(0,bz)-1.5,viewA(0,bz)+1.5);poly(c,F,null,INK,12*k,0);poly(c,F,null,'#ffb87c',7*k,0);const h=ring3(0,-bh+8,bz,88,30,viewA(0,bz)-1.35,viewA(0,bz)+1.35).map((p,i)=>[p[0],p[1]+Math.sin(i/30*Math.PI)*46*k]);poly(c,h,null,INK,9*k,0);poly(c,h,null,'#dfe2de',4*k,0)});
  splash3(c,0,-bh+10,bz,t,11.4,.42,4);splash3(c,0,-bh+10,bz,t,12.0,.3,5);
  hop3('big',11.4,-TX,.33,Math.PI);hop3('small',12.0,TX,.17,0);splash3(c,-TX,wy,TZ,t,12.02,.9,6);splash3(c,TX,wy,TZ,t,12.62,.45,7);
  coins(true);fore(c,t,60);leafy(c,-470,140,-960,.55,t,0);leafy(c,520,140,-980,.55,t,1)}
function frame(t){const c=cx;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.filter='none';CAM.f=1300;
  const U=t>=2.56&&t<8.0;if(t<2.56)g1(c,t);else if(t<5.45)g2(c,t);else if(t<8.0)g3(c,t);else if(t<10.62)g4(c,t);else g5(c,t);
  if(t>2.3&&t<2.56)waterWipe(c,mix(2000,-160,ei(t,2.3,2.55)),t);if(t>=2.56&&t<2.9){c.fillStyle=`rgba(63,163,155,${1-ss(t,2.56,2.88)})`;c.fillRect(0,0,W,H)}
  if(t>7.82&&t<8.0){c.fillStyle=`rgba(63,163,155,${ss(t,7.8,7.99)})`;c.fillRect(0,0,W,H)}if(t>=8.0&&t<8.32)waterWipe(c,mix(-160,2050,eo(t,8.0,8.3)),t);
  if(t>5.45&&t<5.62){c.save();c.globalAlpha=.6*(1-lin(t,5.45,5.62));c.fillStyle='#d8fff0';c.fillRect(0,0,W,H);c.restore()}
  if(t>10.36&&t<10.92){const u=lin(t,10.36,10.62),v=lin(t,10.62,10.92),s=mix(.9,6.2,u*u*u);c.save();c.translate(mix(760,540,u)-v*v*2600,mix(800,900,u)-v*500);c.transform(Math.cos((1-u)*.9+v*1.1),Math.sin((1-u)*.5)*.2,0,1,0,0);c.rotate(mix(0,-.35,u)-v*.7);c.scale(s,s);rr(c,-200,-220,400,440,14,'#fbf0d2',INK,4);c.fillStyle='#e0483a';c.fillRect(-197,-217,394,90);c.font='800 250px Baloo';c.textAlign='center';c.fillText('20',0,110);c.restore()}
  const b=bloom.getContext('2d');b.globalCompositeOperation='copy';b.filter='blur(7px) contrast(1.3) brightness(.86)';b.drawImage(C,0,0,270,480);b.filter='none';
  c.save();c.globalCompositeOperation='screen';c.globalAlpha=.24;c.drawImage(bloom,0,0,W,H);c.restore();c.drawImage(U?vigU:vig,0,0,W,H);
  c.save();c.globalCompositeOperation='overlay';c.globalAlpha=.13;const g=(t*12)|0;c.drawImage(grain[g%3],-((g*97)%200),-((g*61)%200));c.restore();caption(c,t)}
const init0=init;async function init25(){await init0();buildWorld();buildPak25();const s0=ART.sky;MIP.sky25=[s0];mips('sky25',s0,3);mips('ub25',ART.ub,3);
  seed(12);mips('fgsharp',paint(900,1100,c=>{for(let i=0;i<8;i++)leaf(c,60,1090,R(600,1000),-1.65+i*.19,R(.4,1),R(60,90),['#2f5a35','#457a3c','#264a30','#5b8a45'][i%4],'#a9c066')},{passes:[[18,1.4,14],[8,1,16]]}));CALC=cv(520,1000);return 1}
