const ART={};
function flowers(c,n,x0,x1,y0,y1,cols){for(let i=0;i<n;i++){const y=y0+(y1-y0)*Math.pow(R(),.8),s=mix(4,13,(y-y0)/(y1-y0)),x=R(x0,x1);el(c,x,y,s,s*.8,cols[R(cols.length)|0]);el(c,x,y,s*.3,s*.3,'#ffe9a0')}}
function buildYard(){
  const w=1500,h=2200,ox=210,oy=140; // layer origin
  seed(11);
  ART.sky=paint(w,h,c=>{c.translate(ox,oy);
    c.fillStyle=lg(c,0,-140,0,1100,[[0,'#6fb3b8'],[.35,'#a9cdb2'],[.6,'#f3d9a0'],[.85,'#ffbf7d'],[1,'#f7a869']]);c.fillRect(-210,-140,w,h);
    c.fillStyle=rg(c,170,620,10,620,[[0,'rgba(255,250,215,1)'],[.12,'rgba(255,240,180,.95)'],[.5,'rgba(255,214,140,.45)'],[1,'rgba(255,200,120,0)']]);c.fillRect(-210,-140,w,h);
    for(const[x,y,s]of[[760,170,1.5],[980,430,1],[90,260,1.1],[480,520,.8]]){for(let i=0;i<9;i++)el(c,x+R(-150,150)*s,y+R(-22,26)*s,R(50,95)*s,R(20,38)*s,i<4?'#e9c9a4':'#fff0d2')}
    pth(c,'M-210 860 C0 720 160 760 330 830 C520 700 700 690 900 800 C1050 740 1200 760 1300 820 L1300 1200 L-210 1200Z','#93ae94');
    pth(c,'M-210 930 C60 850 240 900 420 900 C640 840 900 870 1300 910 L1300 1300 L-210 1300Z','#7b9c70');
    for(let i=0;i<7;i++)pth(c,`M-210 ${960+i*22} C200 ${940+i*22} 700 ${975+i*22} 1300 ${950+i*22} l0 13 C700 ${986+i*22} 200 ${952+i*22} -210 ${972+i*22}Z`,i%2?'#c9b75c':'#98a94e');
    for(const[x,y,s]of[[20,860,.8],[400,850,.6],[470,880,.45]]){pth(c,`M${x} ${y} q${14*s} ${-120*s} ${6*s} ${-240*s} l${12*s} 0 q${10*s} ${120*s} ${4*s} ${240*s}Z`,'#6b6a4c');for(let i=0;i<9;i++)leaf(c,x+12*s,y-240*s,150*s,-2.9+i*.36+.0,i<4?-1.2:1.2,14*s,'#567a4c','#6d8d55')}
  },{passes:[[34,1.5,12],[17,1.1,14],[8,.4,16]],flow:(x,y)=>Math.sin(x*.003)*.25+Math.sin(y*.01)*.15,blur:3.5});
  ART.house=paint(w,h,c=>{c.translate(ox,oy);
    // trees behind
    for(let i=0;i<60;i++)el(c,R(520,1300),R(430,840),R(40,85),R(34,65),['#5f8a48','#7da04d','#4b7644','#a0b355'][R(4)|0]);
    // wall
    poly(c,[[610,690],[1300,690],[1300,1120],[610,1120]],lg(c,610,0,1200,0,[[0,'#ffe6b4'],[.5,'#f1cf9c'],[1,'#d6a77c']]));
    poly(c,[[610,1020],[1300,1020],[1300,1120],[610,1120]],'#b9634a');
    for(let i=0;i<14;i++)for(let j=0;j<4;j++)rr(c,612+i*52+(j%2)*24,1024+j*24,46,19,3,['#c56f52','#a95541','#cf7f5c'][R(3)|0]);
    poly(c,[[610,690],[1300,690],[1300,735],[610,722]],'rgba(110,60,50,.5)');
    // roof
    pth(c,'M530 712 L700 500 L1300 480 L1300 720Z','#c4553a');
    for(let r=0;r<9;r++){const y=512+r*24,x0=692-r*19.5;for(let x=x0;x<1300;x+=30)pth(c,`M${x} ${y} h28 v15 q-14 14 -28 0Z`,['#d3623f','#b94a35','#e17a4d','#a94434'][R(4)|0])}
    poly(c,[[530,712],[1300,712],[1300,728],[526,728]],'#7a4a33');
    // door and windows
    rr(c,860,800,150,320,6,'#6b3f2c');rr(c,872,812,126,308,4,'#3f7f73');rr(c,888,832,42,120,3,'#2d6258');rr(c,942,832,42,120,3,'#2d6258');rr(c,888,970,96,130,3,'#347064');el(c,984,975,6,6,'#f0c65a');
    rr(c,672,800,140,140,5,'#6b3f2c');rr(c,684,812,116,116,3,'#ffdf8f');poly(c,[[742,812],[742,928]],null,'#6b3f2c',8);poly(c,[[684,870],[800,870]],null,'#6b3f2c',8);
    poly(c,[[640,796],[670,800],[670,940],[640,948]],'#3f8a7a');poly(c,[[845,796],[814,800],[814,940],[845,948]],'#357566');
    rr(c,1070,800,150,140,5,'#6b3f2c');rr(c,1082,812,126,116,3,'#f7cd80');
    // pots
    for(const[x,s,k]of[[650,1,'#ef6a55'],[1040,1.1,'#f6c445'],[830,.8,'#f08a9a']]){for(let i=0;i<22;i++)el(c,x+R(-42,42)*s,1040+R(-60,10)*s,R(10,20)*s,R(8,15)*s,['#4f7f42','#74a04e','#3f6c3d'][R(3)|0]);for(let i=0;i<9;i++)el(c,x+R(-38,38)*s,1035+R(-58,0)*s,8*s,8*s,k);poly(c,[[x-34*s,1050],[x+34*s,1050],[x+24*s,1120],[x-24*s,1120]],'#b8573a')}
  },{passes:[[20,1.4,16],[10,1.2,18],[5,.5,20]],blur:1.6});
  ART.ground=paint(w,h,c=>{c.translate(ox,oy);
    // bamboo fence, left
    for(let i=0;i<13;i++){const x=-200+i*56,H0=R(955,985);rr(c,x,H0,22,190,6,i%2?'#c99a4e':'#b58440');for(let j=0;j<3;j++)poly(c,[[x,H0+40+j*52],[x+22,H0+40+j*52]],null,'#7d5a2c',4,0);poly(c,[[x+5,H0+6],[x+5,H0+180]],null,'#ecc67a',4,0)}
    for(const y of[1010,1085])rr(c,-210,y,740,17,8,'#a97a3c');
    pth(c,'M-210 1118 C100 1090 500 1108 800 1112 C1000 1106 1200 1110 1300 1120 L1300 2070 L-210 2070Z',lg(c,0,1100,0,1900,[[0,'#b7b552'],[.2,'#8ea247'],[.6,'#5e8440'],[1,'#3a6038']]));
    pth(c,'M800 1118 C860 1118 960 1116 1000 1118 C980 1260 860 1420 900 2060 L330 2060 C400 1500 760 1300 800 1118Z','#d9b177');
    for(let i=0;i<60;i++)el(c,R(420,900),R(1200,2000),R(10,30),R(5,13),['#c79a60','#e8c88e','#b98c58'][R(3)|0]);
    for(let i=0;i<900;i++){const y=1120+930*Math.pow(R(),1.2),s=mix(.5,2,(y-1100)/950),x=R(-210,1300);if(x>560-(y-1120)*.1&&x<900&&R()>.12)continue;c.strokeStyle=['#7da042','#a9b84f','#4d7a3c','#c9c663'][R(4)|0];c.lineWidth=5*s;c.beginPath();c.moveTo(x,y);c.quadraticCurveTo(x+R(-8,8)*s,y-18*s,x+R(-20,20)*s,y-34*s);c.stroke()}
    flowers(c,120,-200,480,1130,1900,['#f2694f','#ffd35a','#fff3df','#f08fa5','#ef8f3d']);flowers(c,70,930,1290,1130,1900,['#f2694f','#ffd35a','#fff3df','#f08fa5']);
  },{passes:[[18,1.2,14],[9,1.1,18],[4,.35,22]],flow:(x,y)=>y>1260?.1:1.45});
  ART.banana=paint(900,1500,c=>{ // origin 450,1300 base
    c.translate(450,1300);for(const[x,w0]of[[-30,46],[50,36]]){pth(c,`M${x-w0} 0 C${x-w0+4} -300 ${x-20} -500 ${x-10} -680 L${x+24} -680 C${x+30} -500 ${x+w0-6} -300 ${x+w0} 0Z`,'#a9a65a');pth(c,`M${x+4} 0 C${x+8} -300 ${x+10} -500 ${x+10} -680 L${x+24} -680 C${x+30} -500 ${x+w0-6} -300 ${x+w0} 0Z`,'#7a8145')}
    const L=[[-2.7,-1.5,430],[-2.3,-1.3,480],[-.5,1.4,470],[-.85,1.3,500],[-1.9,-.9,520],[-1.25,.9,530],[-3.0,-1.1,360],[-.15,1.0,360],[-1.58,.35,480]];
    L.forEach(([a,d,l],i)=>leaf(c,5+(i%2)*40,-670+i*3,l,a,d,62,['#5e9144','#7aa94a','#4a7f42','#93b84f'][i%4],'#dbe08a'));
  },{passes:[[16,1.5,16],[8,1.1,18],[4,.4,22]]});
  ART.fgleaf=paint(900,1100,c=>{for(let i=0;i<8;i++)leaf(c,60,1090,R(600,1000),-1.65+i*.19,R(.4,1),R(60,90),['#28492f','#355f35','#1f3d2c','#466f38'][i%4],'#6f8f48')},{passes:[[22,1.3,12]],blur:14});
}
function pondWall(c,cx,cy,rx,ry,h){
  c.beginPath();c.moveTo(cx-rx,cy);c.lineTo(cx-rx+10,cy+h);c.ellipse(cx,cy+h,rx-10,ry,0,Math.PI,0,true);c.lineTo(cx+rx,cy);c.ellipse(cx,cy,rx,ry,0,0,Math.PI);c.closePath();
  c.fillStyle=lg(c,cx-rx,0,cx+rx,0,[[0,'#7ec3d8'],[.12,'#4ba3cb'],[.45,'#2f82b4'],[.8,'#235f92'],[1,'#1b4a78']]);c.fill();c.save();c.clip();
  for(let i=0;i<22;i++){const x=cx+rx*Math.cos(Math.PI*(i+.5)/22);pth(c,`M${x} ${cy} q${R(-14,14)} ${h*.4} ${R(-6,6)} ${h+ry}`,null,i%2?'rgba(16,52,92,.45)':'rgba(150,215,235,.4)',R(4,9))}
  c.fillStyle=lg(c,0,cy+ry,0,cy+h+ry,[[0,'rgba(0,0,0,0)'],[1,'rgba(12,30,50,.55)']]);c.fillRect(cx-rx,cy,2*rx,h+ry*2);c.restore();
  for(const f of[.32,.72]){c.beginPath();c.ellipse(cx,cy+h*f,rx-4,ry,0,0,Math.PI);P(c,null,'#8b6331',20);c.beginPath();c.ellipse(cx,cy+h*f-4,rx-4,ry,0,0,Math.PI);P(c,null,'#d9ab5c',9)}
  for(let i=0;i<7;i++){const a=Math.PI*(i+.5)/7,x=cx+(rx+4)*Math.cos(a),y=cy+ry*Math.sin(a);rr(c,x-12,y-4,24,h+20,10,'#b9873f');rr(c,x-8,y,7,h+10,4,'#edc57c')}
}
function buildPond(key,rx,ry,h){ // sprite origin (rx+40, ry+40) = water centre
  const w=2*rx+80,hh=h+2*ry+90,X=rx+40,Y=ry+40;seed(rx);
  const s=paint(w,hh,c=>{pondWall(c,X,Y,rx,ry,h);el(c,X,Y,rx+8,ry+8,'#8fd0e2');el(c,X,Y+3,rx-14,ry-8,'#1d5a78')},{passes:[[14,1.4,12],[7,1.1,15],[4,.4,18]],flow:()=>1.5,ink:c=>{
    c.beginPath();c.ellipse(X,Y,rx+9,ry+9,0,0,TAU);P(c,null,INK,5);el(c,X,Y+3,rx-14,ry-8,null,INK,4);poly(c,[[X-rx-8,Y],[X-rx+8,Y+h]],null,INK,5,0);poly(c,[[X+rx+8,Y],[X+rx-8,Y+h]],null,INK,5,0);c.beginPath();c.ellipse(X,Y+h,rx-9,ry,0,0,Math.PI);P(c,null,INK,5)}});
  ART[key]={s,X,Y,rx,ry,h}}
function buildWater(){seed(5);ART.water=paint(1400,420,c=>{c.fillStyle=lg(c,0,0,1400,0,[[0,'#f2cf86'],[.25,'#9fb98a'],[.55,'#4e8d86'],[1,'#25616b']]);c.fillRect(0,0,1400,420);for(let i=0;i<150;i++)el(c,R(1400),R(420),R(30,130),R(3,8),['#ffe9b0','#2c6c70','#7fb39a','#3f7d6c'][R(4)|0])},{passes:[[14,1.3,16],[6,.6,20]],flow:()=>0})}
// ---------- mascot (1 unit: body radius 192 x 240) ----------
function egg(c,g=0){c.beginPath();for(let i=0;i<=90;i++){const a=i/90*TAU,yn=Math.sin(a),x=(192+g)*(1+.09*yn)*Math.cos(a),y=(240+g)*yn;i?c.lineTo(x,y):c.moveTo(x,y)}c.closePath()}
const POCK='M34 38 Q86 47 136 36 L133 96 Q130 124 104 124 L64 126 Q39 124 37 98Z';
function buildPak(){seed(21);const K=2;
  ART.body=paint(960,1160,c=>{c.translate(480,580);c.scale(K,K);egg(c);c.save();c.clip();
    c.fillStyle=rg(c,-70,-90,10,420,[[0,'#ffe766'],[.4,'#f9d03a'],[.72,'#e6a52a'],[1,'#b96f22']]);c.fillRect(-260,-260,520,520);
    c.beginPath();c.moveTo(-260,150);c.quadraticCurveTo(0,192,260,150);c.lineTo(260,300);c.lineTo(-260,300);c.closePath();c.fillStyle=lg(c,-190,0,190,0,[[0,'#4c62b4'],[.4,'#2f3f8c'],[1,'#18204f']]);c.fill();
    c.beginPath();c.moveTo(-260,132);c.quadraticCurveTo(0,176,260,132);P(c,null,'#6a3d22',27);c.beginPath();c.moveTo(-260,127);c.quadraticCurveTo(0,171,260,127);P(c,null,'#9a6236',8);
    // rim light + bounce
    c.save();c.globalCompositeOperation='screen';egg(c,-4);c.strokeStyle=lg(c,-200,-100,-60,60,[[0,'rgba(255,240,170,.85)'],[1,'rgba(255,240,170,0)']]);c.lineWidth=24;c.stroke();c.restore();
    c.fillStyle=rg(c,210,60,20,190,[[0,'rgba(120,50,30,.42)'],[1,'rgba(120,50,30,0)']]);c.fillRect(0,-260,260,520);
    c.fillStyle=lg(c,0,-150,0,-95,[[0,'rgba(130,60,20,.5)'],[1,'rgba(130,60,20,0)']]);c.fillRect(-260,-190,520,100);
    c.restore();
    for(const s of[-1,1])el(c,s*108,-22,27,17,rg(c,s*108,-22,2,27,[[0,'rgba(244,120,90,.75)'],[1,'rgba(244,120,90,0)']]));
    el(c,98,38,29,29,'#f2b632');el(c,98,38,21,21,'#d8921f');
    pth(c,POCK,lg(c,34,36,140,126,[[0,'#f0624f'],[1,'#b73329']]));
    rr(c,-21,136,42,30,6,'#f4c548');rr(c,-11,144,22,14,3,'#6a3d22');
  },{passes:[[15,1.7,11],[8,1.2,13],[4,.5,16]],flow:(x,y)=>.9+Math.sin(x*.01)*.4,ink:c=>{c.translate(480,580);c.scale(K,K);
    egg(c);P(c,null,INK,6);pth(c,POCK,null,INK,4.5);c.setLineDash([8,7]);pth(c,'M45 52 Q86 59 125 50 L123 96 Q120 114 102 114 L66 115 Q48 113 47 96Z',null,'#ffd9b0',2.6);c.setLineDash([]);
    c.beginPath();c.arc(98,38,30,Math.PI*1.02,-.05);P(c,null,INK,4);c.fillStyle='#8a5510';c.font='800 22px Baloo';c.textAlign='center';c.fillText('Rp',98,34);
    c.beginPath();c.moveTo(-178,128-6);c.quadraticCurveTo(0,163,178,122);P(c,null,INK,3);c.beginPath();c.moveTo(-168,151);c.quadraticCurveTo(0,190,168,151);P(c,null,INK,3);rr(c,-21,136,42,30,6,null,INK,3.5);
    pth(c,'M0 178 Q3 210 0 236',null,'rgba(12,14,40,.7)',3);pth(c,'M-150 -60 Q-172 0 -162 60',null,'rgba(255,248,200,.6)',5);
    for(let i=0;i<12;i++){const y=70+i*5;pth(c,`M${150+R(-4,14)} ${y} l${R(14,24)} ${R(-9,-4)}`,null,'rgba(90,40,20,.35)',2)}}});
  ART.cap=paint(960,640,c=>{c.translate(480,400);c.scale(K,K);
    pth(c,'M-170 8 C-176 -118 -92 -164 0 -164 C92 -164 176 -118 170 8 Q0 50 -170 8Z',rg(c,-70,-110,10,300,[[0,'#5c74cc'],[.4,'#33479c'],[1,'#19225a']]));
    pth(c,'M-60 -158 C-100 -100 -110 -40 -104 28',null,'#202c6c',4);pth(c,'M60 -158 C100 -100 110 -40 104 28',null,'#18215a',4);
    el(c,0,-166,17,12,'#e0483a');
    pth(c,'M-168 2 Q0 46 168 2 C182 26 150 62 0 66 C-150 62 -182 26 -168 2Z',lg(c,-160,0,160,40,[[0,'#465cb0'],[.5,'#27357a'],[1,'#141c48']]));
  },{passes:[[14,1.7,10],[7,1.2,12],[4,.4,14]],flow:(x)=>1.5-(x-480)*.002,ink:c=>{c.translate(480,400);c.scale(K,K);
    pth(c,'M-170 4 C-176 -118 -92 -164 0 -164 C92 -164 176 -118 170 4',null,INK,6);pth(c,'M-168 2 Q0 46 168 2 C182 26 150 62 0 66 C-150 62 -182 26 -168 2Z',null,INK,5.5);el(c,0,-167,17,12,null,INK,4.5);
    c.fillStyle='#ffdc5e';c.strokeStyle=INK;c.lineWidth=9;c.lineJoin='round';c.font='800 92px Baloo';c.textAlign='center';c.strokeText('Rp',0,-28);c.fillText('Rp',0,-28);
    pth(c,'M-150 -40 C-146 -100 -110 -134 -72 -146',null,'rgba(190,210,255,.65)',6);pth(c,'M-150 24 Q-60 48 30 50',null,'rgba(170,190,250,.5)',4)}})}
function hand(c,x,y,a,pose,flip=1,s=1){c.save();c.translate(x,y);c.rotate(a);c.scale(flip*s,s);
  const F={open:[[-.62,58],[-.22,66],[.16,64],[.54,54],[-1.35,46]],point:[[-.05,78],[1.3,30],[-1.2,34]],thumb:[[-.12,56],[1.05,40],[1.5,43],[1.95,40]],rest:[[-.3,42],[.1,44],[.45,40],[-1.1,34]],grip:[[-.2,30],[.4,30],[-1,32]]}[pose];
  for(const p of[0,1]){c.lineCap='round';for(const[t,l]of F){c.strokeStyle=p?'#f7cb3c':INK;c.lineWidth=p?21:31;c.beginPath();c.moveTo(Math.sin(t)*12,-Math.cos(t)*12);c.lineTo(Math.sin(t)*l,-Math.cos(t)*l);c.stroke()}
    el(c,0,0,p?29:34,p?27:32,p?'#f7cb3c':INK)}
  el(c,6,7,19,15,'rgba(196,112,30,.35)');for(const[t,l]of F){c.strokeStyle='rgba(255,244,170,.75)';c.lineWidth=5;c.beginPath();c.moveTo(Math.sin(t)*22-5,-Math.cos(t)*22);c.lineTo(Math.sin(t)*(l-4)-5,-Math.cos(t)*(l-4));c.stroke()}
  c.restore()}
function arm(c,sx,sy,hx,hy,bend){const mx=(sx+hx)/2,my=(sy+hy)/2,dx=hx-sx,dy=hy-sy,m=Math.hypot(dx,dy)||1,qx=mx-dy/m*bend,qy=my+dx/m*bend;
  for(const[w,k,o]of[[43,INK,0],[32,'#f2c033',0],[12,'rgba(190,105,25,.4)',8],[7,'rgba(255,245,175,.8)',-8]]){c.strokeStyle=k;c.lineWidth=w;c.lineCap='round';c.beginPath();c.moveTo(sx+o*.5,sy+o);c.quadraticCurveTo(qx+o*.5,qy+o,hx+o*.5,hy+o);c.stroke()}
  return Math.atan2(hy-qy,hx-qx)+Math.PI/2}
function pak(c,p){ // hands in local units; origin = body centre
  c.save();c.translate(p.x,p.y);c.scale(p.s,p.s);
  if(p.legs)for(const s of[-1,1]){pth(c,`M${s*70} 205 Q${s*80} 260 ${s*74} 312`,null,INK,45);pth(c,`M${s*70} 205 Q${s*80} 260 ${s*74} 312`,null,'#2c3a82',34);
    pth(c,`M${s*74-46} 338 q-6 -44 40 -46 q34 0 50 24 q22 10 20 26 q-54 12 -110 -4Z`,'#e85a48',INK,6);pth(c,`M${s*74-46} 338 q56 16 110 4`,null,'#ffe6cf',9)}
  c.rotate(p.tilt||0);const q=p.sq||0;c.translate(0,240);c.scale(1+q*.6,1-q);c.translate(0,-240);
  const A=(h,s)=>{const a=arm(c,s*172,40,h.x,h.y,h.b===undefined?-s*40:h.b);hand(c,h.x,h.y,h.a===undefined?a:h.a,h.p||'rest',h.f||-s)};
  if(p.R&&p.R.behind)A(p.R,-1);if(p.L&&p.L.behind)A(p.L,1);
  c.drawImage(ART.body,-240,-290,480,580);
  const lx=(p.look||[0,0])[0],ly=(p.look||[0,0])[1],bl=p.blink||0,br=p.brow||0,m=p.mouth||0;
  c.save();c.translate(lx*7,ly*4);
  for(const s of[-1,1]){const x=s*60,y=-80,wk=(s==1&&p.wink)?1:bl;
    if(wk<=.75){c.save();el(c,x,y,46,55*(1-.9*wk)+2,INK);c.beginPath();c.ellipse(x,y,41,50*(1-.94*wk)+.5,0,0,TAU);c.fillStyle='#fffaf0';c.fill();c.clip();
    c.fillStyle='rgba(120,90,120,.22)';c.fillRect(x-50,y-56,100,24);
    const px=x+lx*15-s*5,py=y+ly*18+4;el(c,px,py,25,30,'#5a2f1a');el(c,px,py+6,18,20,'#8d5426');el(c,px,py,15,18,'#160d10');el(c,px-8,py-12,8,9,'#fff');el(c,px+8,py+11,4,4,'rgba(255,255,255,.8)');c.restore()}
    else pth(c,`M${x-40} ${y+2} q40 ${s==1&&p.wink?-26:16} 80 0`,null,INK,9);
}
  // mouth
  const mh=8+m*46,mw=40+m*6-(p.round||0)*14;c.save();c.beginPath();c.moveTo(-mw,24);c.quadraticCurveTo(0,34,mw,24);c.quadraticCurveTo(mw*.8,26+mh*1.25,0,28+mh*1.25);c.quadraticCurveTo(-mw*.8,26+mh*1.25,-mw,24);c.closePath();
  c.fillStyle='#5a1420';c.fill();c.save();c.clip();el(c,0,38+mh*1.15,28,18,'#ee7d78');rr(c,-30,18,60,15,5,'#fff8ea');c.restore();P(c,null,INK,5);c.restore();
  // moustache
  const mu=m*5;for(const s of[-1,1]){c.save();c.scale(s,1);c.translate(0,-mu*.4);pth(c,`M0 -10 C22 -26 60 -22 78 ${2-mu} C90 ${14-mu} 104 ${6-mu} 108 ${-8-mu} C112 ${18-mu} 88 ${36-mu} 62 30 C38 30 14 24 0 10Z`,lg(c,0,-20,0,34,[[0,'#8a5430'],[1,'#4d2816']]),INK,4.5);
    for(let i=0;i<5;i++)pth(c,`M${8+i*13} ${-8-i} q14 12 ${26} ${18-i*1.5}`,null,i%2?'rgba(210,150,95,.55)':'rgba(50,22,12,.5)',2.6);c.restore()}
  el(c,0,-34,31,27,rg(c,-8,-42,2,40,[[0,'#ffd08a'],[.4,'#f0a04a'],[1,'#c26a2c']]),INK,5);el(c,-9,-44,8,5,'rgba(255,255,255,.8)');
  c.restore();
  c.save();c.translate(lx*3,-206+(p.cap||0));c.rotate((p.capr||0)-.03);c.scale(.93,.9);c.drawImage(ART.cap,-240,-200,480,320);c.restore();
  for(const s of[-1,1]){const x=s*60+lx*7,y=-140+ly*4-br*16;pth(c,`M${x-38} ${y+(s<0?5:0)} Q${x} ${y-22-br*8} ${x+38} ${y+(s>0?5:0)}`,null,INK,17);pth(c,`M${x-30} ${y-1} Q${x} ${y-20-br*8} ${x+20} ${y-5}`,null,'#6b4128',5)}
  if(p.R&&!p.R.behind)A(p.R,-1);if(p.L&&!p.L.behind)A(p.L,1);
  c.restore()}
// ---------- catfish ----------
function buildFish(key,o){seed(o.seed);const M=120,w=1240,h=660,cy=330;
  const top=`M110 -46 C300 -70 430 -128 620 -132 C760 -136 900 -104 988 -28`,BODY=top+` Q1000 -10 980 2 Q920 26 850 28 C856 70 840 104 790 122 C690 158 560 160 440 118 C320 80 220 56 110 44Z`;
  const s=paint(w,h,c=>{c.translate(M,cy);
    pth(c,'M640 -124 C600 -205 420 -190 300 -150 C230 -126 170 -100 130 -70 L150 -40 L600 -100Z',lg(c,0,-190,0,-60,[[0,o.fin2],[1,o.fin]]));
    pth(c,'M480 118 C440 190 300 160 220 120 C180 100 150 80 135 60 L200 30 L460 90Z',lg(c,0,60,0,170,[[0,o.fin],[1,o.fin2]]));
    pth(c,'M130 -44 C70 -110 -40 -120 -78 -40 C-92 0 -80 50 -60 80 C0 120 80 90 130 44Z',lg(c,-90,0,130,0,[[0,o.fin2],[1,o.fin]]));
    pth(c,'M560 140 q-30 70 -90 74 q0 -50 30 -86Z',o.fin2);
    const p=new Path2D(BODY);c.save();c.clip(p);c.fillStyle=lg(c,0,-140,0,165,[[0,o.c[0]],[.38,o.c[1]],[.62,o.c[2]],[.8,o.c[3]],[1,o.c[4]]]);c.fillRect(-100,-200,1200,400);
    for(let i=0;i<120;i++){const y=-130+190*Math.pow(R(),1.3);el(c,R(120,960),y,R(8,34),R(5,16),R()>.45?o.spot:o.spot2)}
    c.fillStyle=rg(c,700,-120,5,300,[[0,'rgba(255,248,200,.5)'],[1,'rgba(255,248,200,0)']]);c.fillRect(300,-200,800,200);
    c.restore();
  },{passes:[[13,1.8,12],[7,1.3,16],[3.5,.5,20]],flow:(x,y)=>(y-330)*-.0012*(x<400?1:-.3),ink:c=>{c.translate(M,cy);
    pth(c,BODY,null,INK,6);pth(c,'M640 -124 C600 -205 420 -190 300 -150 C230 -126 170 -100 130 -70',null,INK,5);pth(c,'M480 118 C440 190 300 160 220 120 C180 100 150 80 135 60',null,INK,5);pth(c,'M130 -44 C70 -110 -40 -120 -78 -40 C-92 0 -80 50 -60 80 C0 120 80 90 130 44',null,INK,5);
    for(let i=0;i<22;i++){const x=170+i*20;pth(c,`M${x+10} ${-62-i*3.2} l-22 ${-34-Math.sin(i/21*3)*26}`,null,'rgba(25,20,18,.4)',2.6)}for(let i=0;i<14;i++)pth(c,`M${190+i*19} ${74+i*3} l-16 ${40+Math.sin(i/13*3)*20}`,null,'rgba(25,20,18,.4)',2.6);
    for(let i=0;i<8;i++)pth(c,`M100 ${-32+i*9} Q30 ${-50+i*14} ${-56+Math.abs(i-3.5)*6} ${-66+i*19}`,null,'rgba(25,20,18,.42)',2.8);
    pth(c,'M716 -72 C690 -20 700 60 742 110',null,'rgba(25,18,16,.75)',5);pth(c,'M330 -8 Q560 -20 700 -18',null,'rgba(240,230,170,.35)',4);
    for(let i=0;i<14;i++)pth(c,`M${520+i*16} ${128+Math.sin(i)*4} l12 -16`,null,'rgba(40,25,20,.28)',2.4)}});
  const j=paint(320,240,c=>{c.translate(120,90);pth(c,'M-90 -10 L0 -6 Q70 0 128 -34 Q150 -14 124 26 C90 70 20 104 -90 100Z',lg(c,0,-20,0,100,[[0,o.c[2]],[.5,o.c[3]],[1,o.c[4]]]))},{passes:[[11,1.8,12],[6,1.2,14]],flow:()=>.1,ink:c=>{c.translate(120,90);pth(c,'M-90 -10 L0 -6 Q70 0 128 -34 Q150 -14 124 26 C90 70 20 104 -90 100',null,INK,6)}});
  ART[key]={s,j,M,cy,o}}
function fish(c,k,p){const F=ART[k],o=F.o,op=p.open||0;c.save();c.translate(p.x,p.y);c.scale(p.s*(p.flip?-1:1),p.s);c.rotate(p.rot||0);c.translate(-600,0);
  const ph=p.ph||0,am=p.amp===undefined?34:p.amp,bar=(x,y,dx,dy,l,w,i)=>{const sw=Math.sin(ph*.8+i*1.3);taper(c,[x,y],[x+dx*l*.5+sw*8,y+dy*l*.3-20],[x+dx*l-Math.abs(dy)*30,y+dy*l+sw*26],w,2,o.bar,3)};
  bar(972,-26,.35,-1,150,13,0);
  if(op>.02){const a=op*.72;c.save();c.beginPath();c.moveTo(846,22);c.lineTo(984,-14);c.lineTo(850+Math.cos(a-.2)*136,28+Math.sin(a-.2)*136);c.lineTo(840,70);c.closePath();c.fillStyle='#4a0f1a';c.fill();c.clip();el(c,900,28+op*62,52,18,'#d9606a',null,0,a*.7);c.restore();
    for(let i=0;i<9;i++){const x=882+i*11;poly(c,[[x,20-i*3.6],[x+9,17-i*3.6],[x+4,32-i*3]],'#fff3d8')}}
  c.save();c.translate(850,28);c.rotate(op*.72);c.drawImage(F.j,-120,-90);
  if(op>.02)for(let i=0;i<8;i++)poly(c,[[40+i*11,-6-i*3],[49+i*11,-9-i*3],[44+i*11,-22-i*3]],'#fff3d8');
  taper(c,[112,18],[120,70],[96+Math.sin(ph)*18,130],10,2,o.bar,3);taper(c,[70,44],[70,90],[40+Math.sin(ph+1)*16,140],9,2,o.bar,3);c.restore();
  const n=6,sp=F.s;for(let x=0;x<sp.width;x+=n){const u=cl((x-F.M)/1000,-.1,1),f=Math.pow(1-cl(u),1.5),dy=am*f*Math.sin(ph-u*5),b=p.bul?1+p.bul*Math.exp(-Math.pow((u-p.bp)/.09,2)):1;
    c.drawImage(sp,x,0,Math.min(n+1.5,sp.width-x),sp.height,x-F.M,dy-F.cy*b,n+1.5,sp.height*b)}
  // pectoral fin
  c.save();c.translate(735,82);c.rotate(.5+Math.sin(ph*.7)*.35);pth(c,'M0 -14 C-60 -10 -130 30 -150 76 C-90 90 -20 60 12 16Z',o.fin,INK,5);for(let i=0;i<5;i++)pth(c,`M-8 ${i*4} L${-120+i*18} ${52+i*7}`,null,'rgba(20,15,15,.4)',3);c.restore();
  bar(945,6,.1,1,210,14,2);
  const e=o.eye,ex=872,ey=-50;el(c,ex,ey,24*e,24*e,INK);el(c,ex,ey,19*e,19*e,o.iris);const lk=p.look||[.3,0];el(c,ex+lk[0]*8*e,ey+lk[1]*8*e,(p.scare?6:10)*e,(p.scare?6:10)*e,'#140c0c');el(c,ex-5*e+lk[0]*5,ey-6*e,4*e,4*e,'#fff');
  if(o.angry)pth(c,`M${ex-30} ${ey-34} L${ex+30} ${ey-12}`,null,INK,13);else if(p.scare)pth(c,`M${ex-34} ${ey-40} Q${ex} ${ey-66} ${ex+28} ${ey-52}`,null,INK,8);
  c.restore()}
function buildFront(){seed(77);const o=ART.big.o;
  ART.fh=paint(1100,640,c=>{c.translate(550,320);const p=new Path2D('M-440 10 C-450 -90 -330 -180 0 -190 C330 -180 450 -90 440 10 C420 60 300 70 0 78 C-300 70 -420 60 -440 10Z');c.save();c.clip(p);
    c.fillStyle=lg(c,0,-190,0,90,[[0,'#7d8456'],[.35,'#5d6846'],[.8,'#48533e'],[1,'#8f8a62']]);c.fillRect(-460,-200,920,300);for(let i=0;i<150;i++)el(c,R(-430,430),R(-180,40),R(8,36),R(5,15),R()>.5?'#3c4836':'#79805a');
    c.fillStyle=rg(c,-60,-190,5,330,[[0,'rgba(250,245,190,.6)'],[1,'rgba(250,245,190,0)']]);c.fillRect(-460,-200,920,300);c.restore()},{passes:[[14,1.7,12],[7,1.2,16],[4,.5,20]],flow:(x)=>(x-550)*.0014,ink:c=>{c.translate(550,320);
    pth(c,'M-440 10 C-450 -90 -330 -180 0 -190 C330 -180 450 -90 440 10',null,INK,7);pth(c,'M-440 10 C-420 60 -300 70 0 78 C300 70 420 60 440 10',null,INK,8);pth(c,'M-410 22 C-380 50 -290 54 0 60 C290 54 380 50 410 22',null,'rgba(235,220,170,.55)',7);
    for(const s of[-1,1]){pth(c,`M${s*60} 10 q${s*12} -16 ${s*28} -4`,null,INK,7);pth(c,`M${s*30} -150 Q${s*60} -80 ${s*40} -20`,null,'rgba(25,20,18,.4)',4)}}});
  ART.fj=paint(900,420,c=>{c.translate(450,110);pth(c,'M-385 -20 C-250 30 250 30 385 -20 C380 110 250 210 0 214 C-250 210 -380 110 -385 -20Z',lg(c,0,-20,0,210,[[0,'#b9ad7e'],[.5,'#e9d9ab'],[1,'#a08d68']]))},{passes:[[14,1.6,10],[7,1.2,14]],flow:()=>0,ink:c=>{c.translate(450,110);pth(c,'M-385 -20 C-250 30 250 30 385 -20 C380 110 250 210 0 214 C-250 210 -380 110 -385 -20Z',null,INK,7)}});
  ART.fb=paint(900,760,c=>{c.translate(450,420);pth(c,'M-20 -240 C-60 -330 -20 -400 10 -400 C40 -390 50 -320 26 -240Z','#5b5a44');el(c,0,0,330,270,lg(c,0,-270,0,270,[[0,'#59633f'],[.5,'#3c4836'],[1,'#8f8562']]))},{passes:[[16,1.6,12],[8,1,14]],ink:c=>{c.translate(450,420);el(c,0,0,330,270,null,INK,6)}})}
function frontFish(c,p){c.save();c.translate(p.x,p.y);c.scale(p.s,p.s);c.rotate(p.rot||0);const o=p.open,b=ART.big.o.bar;
  c.save();c.translate(Math.sin(p.ph)*26,-30);c.drawImage(ART.fb,-450,-420);c.restore();
  for(const s of[-1,1]){c.save();c.translate(s*300,110);c.scale(s,1);c.rotate(Math.sin(p.ph*.8)*.25);pth(c,'M0 -20 C90 -30 210 30 250 120 C150 150 40 110 -10 40Z','#5e5d46',INK,6);for(let i=0;i<6;i++)pth(c,`M14 ${i*6} L${210-i*22} ${98+i*6}`,null,'rgba(20,15,15,.45)',4);c.restore()}
  const jd=o*230;
  if(o>.02)poly(c,[[-400,10],[400,10],[380,40+jd],[-380,40+jd]],'#5a1520');
  for(const s of[-1,1])pth(c,`M${s*375} 0 L${s*438} 8 Q${s*446} ${60+jd*.5} ${s*372} ${50+jd} L${s*352} ${46+jd} Q${s*392} ${40+jd*.5} ${s*375} 0Z`,'#77784f',INK,6);
  c.drawImage(ART.fj,-450,-110+30+jd);
  if(o>.02){c.save();const q=new Path2D(`M-395 15 C-250 ${40} 250 ${40} 395 15 C400 ${15+jd*.7} 330 ${30+jd} 0 ${62+jd} C-330 ${30+jd} -400 ${15+jd*.7} -395 15Z`);c.fillStyle=rg(c,0,60+jd*.4,20,400,[[0,'#17040a'],[.5,'#4a0f1c'],[1,'#7a2230']]);c.fill(q);c.clip(q);el(c,0,70+jd,190,70*o+14,'#d8656c');el(c,0,60+jd,110,34*o,'#ea8a86');
    for(let i=-15;i<=15;i++){const x=i*24;poly(c,[[x-10,58+jd-Math.abs(i)*1.7],[x+10,58+jd-Math.abs(i)*1.7],[x,58+jd-Math.abs(i)*1.7-26*o]],'#f6e7c4')}c.restore();c.strokeStyle=INK;c.lineWidth=6;c.stroke(q)}
  for(const s of[-1,1])for(const[x,y,dx,dy,i]of[[120,150,130,190,0],[220,130,190,150,1]]){const w=Math.sin(p.ph+i+s);taper(c,[s*x,y+jd],[s*(x+dx*.6),y+jd+30],[s*(x+dx)+w*26,y+jd+dy+w*20],17,3,b,4)}
  c.drawImage(ART.fh,-550,-320);
  for(let i=-15;i<=15;i++)if(o>.02){const x=i*24;poly(c,[[x-10,72-Math.abs(i)*1.8],[x+10,72-Math.abs(i)*1.8],[x,72-Math.abs(i)*1.8+24*o]],'#fff1cf')}
  for(const s of[-1,1]){const w=Math.sin(p.ph*.9+s);taper(c,[s*380,20],[s*560,-10+w*20],[s*(690)+w*20,190+w*50],26,3,b,5);taper(c,[s*90,-20],[s*170,-150],[s*(300)+w*30,-250+w*30],18,3,b,4);
    el(c,s*300,-76,44,40,INK);const g=p.glow||0;if(g>0){c.save();c.globalCompositeOperation='lighter';el(c,s*300,-76,150*g,150*g,rg(c,s*300,-76,5,150*g+1,[[0,`rgba(255,220,90,${.75*g})`],[1,'rgba(255,190,60,0)']]));c.restore()}
    el(c,s*300,-76,36,32,g>.3?'#ffe36a':'#d8c05a');el(c,s*296,-72,11,20,'#120a0a');el(c,s*300-12,-88,8,8,'#fff');pth(c,`M${s*358} -132 L${s*236} -92`,null,INK,22)}
  c.restore()}
// ---------- underwater ----------
function buildUnder(){seed(31);const w=2700,h=2000;
  ART.ub=paint(w,h,c=>{c.fillStyle=lg(c,0,0,0,h,[[0,'#cfe9a8'],[.12,'#7fc7a0'],[.38,'#2f8f8a'],[.7,'#14595f'],[1,'#0b3338']]);c.fillRect(0,0,w,h);
    for(let i=0;i<14;i++){const x=i*210+R(-60,60),k=R(260,520);pth(c,`M${x-190} ${h} C${x-150} ${h-k} ${x-60} ${h-k-90} ${x} ${h-k-60} C${x+90} ${h-k-60} ${x+170} ${h-k*.6} ${x+230} ${h}Z`,i%2?'rgba(17,78,80,.8)':'rgba(24,95,92,.7)')}
    for(let i=0;i<46;i++){const x=R(w),k=R(300,900);pth(c,`M${x} ${h-150} q${R(-60,60)} ${-k*.5} ${R(-40,40)} ${-k} q${R(10,40)} ${k*.5} 24 ${k}Z`,'rgba(20,92,78,.65)')}
  },{passes:[[42,1.6,11],[20,1.1,13],[9,.35,14]],flow:(x,y)=>Math.sin(x*.004+y*.005)*.6,blur:4});
  ART.um=paint(w,900,c=>{pth(c,`M0 560 C300 500 600 590 950 550 C1300 510 1700 600 2100 540 C2400 510 2600 560 ${w} 560 L${w} 900 L0 900Z`,lg(c,0,520,0,900,[[0,'#a99a5c'],[.25,'#6f7a4c'],[1,'#1e3f38']]));
    for(let i=0;i<70;i++){const x=R(w),y=R(570,860),r=R(16,70);el(c,x,y,r,r*.6,['#6f7f66','#4a6358','#8c8a62','#35524c'][R(4)|0]);el(c,x-r*.2,y-r*.2,r*.5,r*.2,'rgba(210,215,150,.55)')}
    for(let i=0;i<60;i++){const x=R(w),y=R(560,720),n=4+R(4)|0;for(let j=0;j<n;j++){const k=R(130,400),b=R(-90,90);pth(c,`M${x+j*9} ${y} q${b} ${-k*.5} ${b*.4} ${-k} q${b*.7+22} ${k*.45} 20 ${k}Z`,['#4f8c4c','#7ba64c','#2f6f4f','#a8b858'][R(4)|0])}}
  },{passes:[[18,1.4,14],[9,1.1,17],[4,.4,18]],flow:(x,y)=>y>560?.05:1.5});
  ART.uf=paint(1100,900,c=>{for(let i=0;i<16;i++){const x=R(20,1080),k=R(300,820),b=R(-160,160);pth(c,`M${x-20} 900 q${b} ${-k*.5} ${b*.5} ${-k} q${b*.7+50} ${k*.45} 60 ${k}Z`,i%2?'#0b3230':'#114840')}},{passes:[[24,1.2,8]],blur:16})}
