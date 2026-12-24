// ===== Sampul short 33: penjual kaget melihat brosur 300 cup, satu cup pentol besar di meja. Butuh pentol33.js =====
function SAMPUL33(c,t){kelompokBrosur(c,1.2,{adegan:1,tumpuk:1,tanpaSangkar:1,org:{yaw:.72,by:.35,tilt:-.03,nod:-.1,sedih:0,brow:1.6,smile:.2,talk:.75,blink:0,look:[.75,.15],lean:6,sendiL:[[-104,-300],[-92,-392]],depanL:1,poseL:'buka',cerminL:1,putarL:-.1},
  depan:(c,Y)=>{const q=P3(20,Y,-30);c.save();c.filter='blur(7px)';el(c,q[0]-14,q[1]+6,120,26,'rgba(84,44,50,.4)');c.restore();cup(c,q[0],q[1]-128,3.9,1,.03);
    const r=P3(215,Y,-10);c.save();c.filter='blur(7px)';el(c,r[0]-10,r[1],140,24,'rgba(84,44,50,.35)');c.restore();ikat(c,215,Y,-10,7,10,50)}})}
