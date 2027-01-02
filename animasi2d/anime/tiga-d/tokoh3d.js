// Tokoh 2D untuk set 3D. TOKOH[n]={nama:(c,t)=>orang3(c,'upi',{...})}, LAYAR[n]=(c,t)=>{kartu di atas gambar}. t = detik sejak adegan mulai, w('kata') seperti biasa.
let TOKOH=[],LAYAR=[],KAM3=[],DUR3=[];
const nol3=()=>{CAM.a=0;CAM.x=0;CAM.y=0;CAM.z=-1e6;CAM.f=1e6;CAM.hz=0;CAM.ap=0;CAHAYA.x=-.8;CAHAYA.y=-.6;CAHAYA.rim=globalThis.RIM3||'#ffcf8a';LUKIS=0};
// asal (0,0) = telapak kaki. s = besar, sama untuk semua orang dalam satu adegan
function orang3(c,k,p,s=1.14,sesudah){nol3();c.save();c.translate(-540,0);psg(c,k,0,0,s,{t:0,...p},sesudah);c.restore()}
// orang bercelemek: celemek digambar di bawah tangan, supaya tangannya tidak tertutup
const _T3={};function bercelemek3(c,k,p,s=1.16,warna=['#fff6e0','#d8cbb0']){const gbr=(c,T)=>{cel(c,halus([[-30,-150],[30,-150],[34,-70],[50,-40],[52,90],[-52,90],[-50,-40],[-34,-70]].map(q=>T(...q)),1,.35),warna[0],warna[1],'#5a4a34',3,7);goresan(c,[T(-30,-150),T(-20,-176)],6,warna[1],1);goresan(c,[T(30,-150),T(20,-176)],6,warna[1],1);rr(c,...T(-26,-20),52,40,5,'#f2e6c8','#5a4a34',2.6)};
  if(!_T3[k]){orang3(c,k,p,s,(c,T,S)=>{_T3[k]={T,g:S.tinggi||1}});c.save();c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,9999,9999);c.restore()}
  const ada=p.depanL?'bawahL':p.depanR?'bawahR':null,lama=ada&&p[ada],T=(c,w)=>{const q=_T3[k];c.save();c.scale(1/q.g,1/q.g);gbr(c,q.T);c.restore();if(lama)lama(c,w)};
  orang3(c,k,ada?{...p,[ada]:T}:p,s,(c,T_,S)=>{_T3[k]={T:T_,g:S.tinggi||1};if(!ada)gbr(c,T_)})}
// tangan kiri (di layar) penjual yang mengaduk wajan; sama dengan ADUK di gerak3d.py
const aduk3=t=>[-150+15*Math.sin(t*4.2),-472+9*Math.cos(t*4.2)];
const POSE_ADUK=t=>{const a=aduk3(t);return{sendiL:[[-112+.3*(a[0]+150),-366],a],depanL:1,poseL:'genggam',cerminL:1,sendiR:[[114,-364],[92,-296]],depanR:1,poseR:'santai',cerminR:-1}};
// titik 3D (x,y,z) ke layar, memakai kamera adegan yang sedang digambar: [x,y,piksel per satuan 3D]
function layar3(x,y,z,t){const[a,b]=KAM3[NS],u=Math.min(1,Math.max(0,t/DUR3[NS])),e=u*.35+.65*u*u*(3-2*u),q=a.map((v,i)=>v+(b[i]-v)*e),r=Math.atan2(q[3]-q[0],q[4]-q[1]),dx=x-q[0],dy=y-q[1],X=dx*Math.cos(r)-dy*Math.sin(r),D=dx*Math.sin(r)+dy*Math.cos(r);return[540+X/D*q[5],q[6]-(z-q[2])/D*q[5],q[5]/D]}
