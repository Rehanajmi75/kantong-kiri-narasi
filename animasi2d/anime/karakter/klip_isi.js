// klip uji gerak: A 0-5 dtk berdiri, bicara, jalan; B 5-10 dtk duduk dan jalan
const langkah=(X0,X1,a,b,t)=>{const u=lin(t,a,b),g=ss(t,a-.15,a+.15)*(1-ss(t,b-.15,b+.15));return{X:mix(X0,X1,u),g}};
const bic=(t,a,b)=>t>a&&t<b?.25+.55*Math.abs(Math.sin(t*9.3)*.7+Math.sin(t*5.7)*.3):0;
// jalan kaki: langkah mengikuti jarak, jadi kaki tidak meluncur. X0 ke X1 dari detik a sampai b, lalu berdiri
function lewat(c,g,X0,X1,a,b,t,Z,p={}){const q=langkah(X0,X1,a,b,t),f=X1>X0?1:-1,G=q.g,A=48,w=Math.abs(q.X-X0)/(A*1.1*TG[g].badanT.tinggi),S=Math.sin(w),C=Math.cos(w),B=S*G;blr(c,q.X,Z,70,22);const o={t:t+X0*.01,yaw:f*mix(.35,.65,G),by:f*mix(.2,.45,G),hadapKaki:mix(.3,1,G)*f*.6,smile:.8,blink:kedip(t+X0*.013),nod:Math.abs(C)*.25*G,...(G>.02?{tanganL:[-58+f*B*54,-280+Math.abs(B)*-10],tanganR:[58-f*B*54,-280+Math.abs(B)*-10],sikuL:f>0?1:-1,sikuR:f>0?1:-1}:{})};
  o.kakiL=[mix(-26,f*-S*A,G),-20-Math.max(0,-C)*24*G];o.kakiR=[mix(26,f*S*A,G),-20-Math.max(0,C)*24*G];psg(c,g,q.X,Z,1.1,{...o,...(typeof p=='function'?p(t,G):p)})}
function KLIP(c,T){const J0=JARAK;JARAK=2130;kamera();const n=Math.sin(T*1.7),ox=CAM.x;
 if(T<5){const t=T;lewat(c,'hendra',620,-640,1.2,5.6,t,330);CAM.x=ox+168;CAM.z-=60;blr(c,-140,120,250,80);gerobakBlk(c,t);psg(c,'jaya',-62,235,1.12,{t,yaw:.5,by:.3,nod:.1+n*.1,smile:1,talk:bic(t,.4,2.2)+bic(t,3.6,4.8),blink:kedip(t),look:[.5,.1],sendiL:[[-92,-372],[-104,-284]],poseL:'genggam',cerminL:1,sendiR:[[112,-366],[180,-398+Math.sin(t*3)*8]],depanR:1,poseR:'buka',cerminR:-1});gerobakDpn(c,t);dandang(c,-232,80,t);tumpukCup(c,-92,60,9);botol(c,-30,54,'#c63c2c','#8e2a26');botol(c,4,48,'#7a4326','#4f2a1c');atap(c,t);CAM.z+=60;CAM.x=ox;
  lewat(c,'elsa',760,330,.2,2.6,t,60,(t,g)=>g>.02?{}:{talk:bic(t,3,3.6)});lewat(c,'ratna',560,190,0,2,t,-60,(t,g)=>g>.02?{}:{talk:bic(t,2.2,3.5)});
  lewat(c,'dodo',430,50,0,1.9,t,-100,(t,g)=>{const h=ss(t,2.1,2.4);return h>0?{smile:1,talk:bic(t,2.4,3.6),nod:-.5,sendiL:[[mix(-62,-100,h),mix(-366,-368,h)],[mix(-64,-106,h),mix(-276,-458,h)+Math.sin(t*9)*9]],depanL:1,poseL:'buka',cerminL:1}:{}})}
 else{const t=T-5;lewat(c,'damar',-640,640,0,4.4,t,330);lewat(c,'wati',660,-640,.3,5.4,t,280);
  const ddk=(g,X,f,p,Z=60)=>{blr(c,X,Z,90,26);bangku(c,X,Z,.8);psg(c,g,X-4*f,Z,1.1,{t:t+X*.01,yaw:f*.55,by:f*.4,blink:kedip(t+X*.01),smile:.9,duduk:1,hip:[-6*f,-164],kakiL:[f>0?70:-112,-20],kakiR:[f>0?112:-70,-20],lututL:-f,lututR:-f,kakiDepan:1,hadapKaki:.9*f,...p})};
  ddk('karso',-370,1,{talk:bic(t,.3,1.8),look:[.5,0],sendiR:[[104,-262],[mix(120,164,ss(t,.3,.7)),-250+Math.sin(t*4)*10]],depanR:1,poseR:'buka',cerminR:-1,sendiL:[[-40,-246],[36,-190]],depanL:1});
  ddk('sum',-60,-1,{talk:bic(t,2,3.4),look:[-.5,0],nod:.2+.3*Math.sin(t*3),sendiL:[[-70,-250],[-96,-186]],depanL:1,cerminL:1,sendiR:[[50,-246],[-40,-190]],depanR:1,cerminR:-1});
  ddk('nia',150,-1,{talk:bic(t,3.4,4.6),look:[-.4,0],smile:1,sendiL:[[-70,-250],[-70,-186]],depanL:1,cerminL:1},0);
  lewat(c,'rio',760,425,.2,2,t,40,(t,g)=>g>.02?{}:{sedih:0,brow:.6,talk:bic(t,2.6,3.2)});lewat(c,'mira',880,300,0,2.6,t,-90,(t,g)=>g>.02?{}:{smile:1})}
 JARAK=J0}
