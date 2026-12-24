function UJI(c,t){cekWajah(['jaya','elsa','karso','ratna','dodo']);buatGerobak();const J0=JARAK;JARAK=2130;kamera();const n=Math.sin(t*1.7),ox=CAM.x;
  CAM.x=ox+168;CAM.z-=60;blr(c,-140,120,250,80);gerobakBlk(c,t);
  psg(c,'jaya',-62,235,1.12,{t,yaw:.55,by:.3,nod:.1,smile:1,talk:.45,look:[.5,.1],sendiL:[[-104,-268],[-108,-196]],poseL:'genggam',cerminL:1,sendiR:[[122,-292],[192,-338+n*2]],depanR:1,poseR:'buka',cerminR:-1});
  gerobakDpn(c,t);dandang(c,-232,80,t);tumpukCup(c,-92,60,9);botol(c,-30,54,'#c63c2c','#8e2a26');botol(c,4,48,'#7a4326','#4f2a1c');atap(c,t);CAM.z+=60;CAM.x=ox;
  blr(c,290,60,80,26);psg(c,'elsa',288,60,1.12,{t:t+1,yaw:-.5,by:-.3,smile:1,look:[-.4,.1],poseL:'santai'});
  blr(c,398,0,74,24);psg(c,'karso',398,0,1.1,{t:t+2,yaw:-.6,by:-.4,smile:.9,look:[-.5,.1],sendiL:[[-66,-262],[-8,-220]],depanL:1,poseL:'santai',cerminL:1,sendiR:[[66,-258],[12,-212]],depanR:1,poseR:'santai',cerminR:-1});
  blr(c,168,-60,96,28);psg(c,'ratna',168,-60,1.1,{t:t+.6,yaw:-.5,by:-.35,smile:.9,talk:.2,look:[-.5,.2],sendiL:[[-94,-262],[-124,-196]],depanL:0,poseL:'santai',cerminL:1});
  blr(c,44,-90,66,22);psg(c,'dodo',40,-90,1.12,{t:t+1.4,yaw:-.55,by:-.4,nod:-.6,tilt:-.06,smile:1,talk:.7,look:[-.5,-.5],sendiL:[[-104,-330],[-108,-430+n*3]],depanL:1,poseL:'buka',cerminL:1,hadapKaki:-.5});JARAK=J0}
