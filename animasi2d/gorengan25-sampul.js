// Sampul gorengan 2.5D: gerobak lengkap siang hari, Pak Kantong besar memegang bakwan, tanpa caption dan stempel.
// Pose dari detik (t mod 10); puluhan detik memilih kamera: 1.4, 11.4, 21.4 = kamera 1, 2, 3.
const _stG=st;st=function(t){const o=_stG(1.4);return Object.assign(o,{roof:1,body:1,wheel:1,rain:0,flame:1,push:0,eta:1,rack:0,sore:.2,dark:0,night:0,lamp:0,glow:0})};
const CAMS=[[150,-60,900,.16,-660,800],[120,-60,780,.08,-680,790],[170,-80,1050,.24,-640,800]];
camG=function(t){const K=CAMS[CV];orbit(K[0],K[1],K[2],K[3]);CAM.y=K[4];CAM.hz=K[5]};
let CV=0;const _frG=frame;frame=function(t){CV=Math.min(2,Math.floor(t/10));return _frG(t%10)};
stamps=function(){};capG=function(){};clockG=function(){};
