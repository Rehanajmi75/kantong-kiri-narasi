const fs=require('fs');const {GlobalFonts,createCanvas,loadImage}=require('@napi-rs/canvas');GlobalFonts.registerFromPath('/home/user/repo/animasi2d/baloo.woff2','Baloo');
const O=process.argv[2];
function kecil(im,d){let q=im,w=im.width;while(w/2>=d*1.02){const n=Math.round(w/2),t=createCanvas(n,n),z=t.getContext('2d');z.imageSmoothingQuality='medium';z.drawImage(q,0,0,n,n);q=t;w=n}const t=createCanvas(d,d),z=t.getContext('2d');z.imageSmoothingQuality='medium';z.beginPath();z.arc(d/2,d/2,d/2,0,7);z.clip();z.drawImage(q,0,0,d,d);return t}
(async()=>{const s=createCanvas(1500,800),c=s.getContext('2d');c.fillStyle='#fffdf8';c.fillRect(0,0,1500,800);c.textAlign='center';let i=0;
for(const [n,f] of [['A','A-wajah'],['B','B-saku-merah'],['C','C-koin-tanya']]){const im=await loadImage(`out/${n}.png`);const x=i++*500+250;c.fillStyle='#2b1a16';c.font='800 64px Baloo';c.fillText(n,x,70);c.drawImage(kecil(im,440),x-220,96);c.drawImage(kecil(im,96),x-110,606);c.drawImage(kecil(im,48),x+50,630);
 fs.writeFileSync(`${O}/foto-profil-${f}.jpg`,(()=>{const t=createCanvas(1080,1080);t.getContext('2d').drawImage(im,0,0);return t.toBuffer('image/jpeg',95)})())}
fs.writeFileSync(`${O}/tiga-pilihan.jpg`,s.toBuffer('image/jpeg',94));fs.writeFileSync('out/lembar.png',s.toBuffer('image/png'))})()
