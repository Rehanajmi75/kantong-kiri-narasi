const fs=require('fs');const {GlobalFonts,createCanvas}=require('@napi-rs/canvas');
GlobalFonts.registerFromPath('/home/user/repo/animasi2d/baloo.woff2','Baloo');console.log(GlobalFonts.has('Baloo'));
const D='/home/user/repo/animasi2d';const j=require('./jalan.js')([D,__dirname],['lib.js','art.js','world25.js','profil.js']);
(async()=>{j.ev('buildPak25();rapi()');const L=(process.argv[2]||'A,B,C').split(',');for(const n of L){j.ev(`globalThis.__c=cv(1080,1080);{const c=__c.getContext('2d');FP.${n}(c)}`);const im=j.ev('__c');fs.writeFileSync(`out/${n}.png`,im.toBuffer('image/png'))}
const s=createCanvas(L.length*480,640),c=s.getContext('2d');c.fillStyle='#fff';c.fillRect(0,0,s.width,640);c.imageSmoothingQuality='high';
for(let i=0;i<L.length;i++){const im=await require('@napi-rs/canvas').loadImage(`out/${L[i]}.png`);let q=im;const dr=(x,y,d)=>{let t=createCanvas(d,d),z=t.getContext('2d');z.imageSmoothingQuality='high';z.beginPath();z.arc(d/2,d/2,d/2,0,7);z.clip();z.drawImage(im,0,0,d,d);c.drawImage(t,x,y)};dr(i*480+20,20,440);dr(i*480+120,500,96);dr(i*480+280,524,48)}
fs.writeFileSync('out/lihat.png',s.toBuffer('image/png'))})().catch(e=>{console.log(e);process.exit(1)});
