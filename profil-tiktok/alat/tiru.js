// contoh tampilan: latar + foto B di atas tangkapan layar profilnya sendiri
const fs=require('fs');const {createCanvas,loadImage,GlobalFonts}=require('@napi-rs/canvas');GlobalFonts.registerFromPath('/home/user/repo/animasi2d/baloo.woff2','Baloo');
(async()=>{const ss=await loadImage('/mnt/user-data/uploads/d005517e-IMG_125745.jpg'),B=await loadImage('out/B.png');
const N=process.argv.slice(2),Hh=1100,Kh=790,Jd=110;const S=createCanvas(1080,N.length*(Kh+Jd)),k=S.getContext('2d');k.fillStyle='#fdf6e6';k.fillRect(0,0,1080,S.height);
for(let i=0;i<N.length;i++){const im=await loadImage(`out/latar-${N[i]}.png`);const a=createCanvas(1080,Hh),c=a.getContext('2d');c.fillStyle='#fff';c.fillRect(0,0,1080,Hh);
 const h=1080/2.55;c.imageSmoothingQuality='high';c.drawImage(im,0,(1080-752)/2,1920,752,0,0,1080,h);const g=c.createLinearGradient(0,h*.55,0,h);g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(.55,'rgba(255,255,255,.72)');g.addColorStop(1,'#fff');c.fillStyle=g;c.fillRect(0,h*.55,1080,h*.45+1);
 const u=createCanvas(1080,Hh),z=u.getContext('2d');z.drawImage(ss,0,0,1080,Hh,0,0,1080,Hh);z.fillStyle='#fff';z.fillRect(735,262,345,370);z.fillRect(30,670,800,100);z.fillRect(150,120,110,100);
 for(const[x,y]of[[82,170],[765,170],[888,170],[1000,168]]){c.beginPath();c.arc(x,y,50,0,7);c.fillStyle='rgba(255,255,255,.72)';c.fill()}
 c.globalCompositeOperation='multiply';c.drawImage(u,0,0);c.globalCompositeOperation='source-over';c.save();c.beginPath();c.arc(200,169,31,0,7);c.clip();c.drawImage(ss,163,133,74,74,163,133,74,74);c.restore();
 c.beginPath();c.arc(900,468,146,0,7);c.fillStyle='#fff';c.fill();c.save();c.beginPath();c.arc(900,468,135,0,7);c.clip();c.drawImage(B,765,333,270,270);c.restore();
 c.fillStyle='#161823';c.font='38px "DejaVu Sans","Liberation Sans",sans-serif';c.fillText('Berapa untungnya? Kok bisa? Cerita uang,',46,700);c.fillText('usaha kecil & benda sehari-hari',46,752);
 const y=i*(Kh+Jd);k.fillStyle='#2b1a16';k.font='800 58px Baloo';k.fillText('Latar '+(i+1),46,y+76);k.drawImage(a,0,0,1080,Kh,0,y+Jd,1080,Kh)}
fs.writeFileSync('out/tiru.png',S.toBuffer('image/png'));fs.writeFileSync(process.env.O+'/contoh-latar-dengan-foto-B.jpg',S.toBuffer('image/jpeg',93));for(const[n,f]of[['kampung','latar-1-kampung-ramai'],['benda','latar-2-benda'],['malam','latar-3-siang-ke-malam']]){const m=await loadImage(`out/latar-${n}.png`),q=createCanvas(1920,1080);q.getContext('2d').drawImage(m,0,0);fs.writeFileSync(`${process.env.O}/${f}.jpg`,q.toBuffer('image/jpeg',95))}})()
