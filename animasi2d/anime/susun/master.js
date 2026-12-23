const fs=require('fs');const D='/home/claude/kantong-kiri-narasi/animasi2d';const {GlobalFonts}=require('@napi-rs/canvas');GlobalFonts.registerFromPath('/tmp/kerja/baloo.ttf','Baloo');
const j=require('./jalan.js')([D,D+'/anime'],['lib.js','world25.js','tokoh.js','dunia.js','pentol.js','lukis.js']);fs.mkdirSync('mst',{recursive:true});
j.ev('siapUtama();MAIN.width=1240;MAIN.height=2204');const go=(f,n)=>{j.ev(`{const c=MAIN.getContext('2d');c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,1240,2204);c.setTransform(1240/1080,0,0,2204/1920,0,0);${f}}`);fs.writeFileSync('mst/'+n+'.png',j.main.toBuffer('image/png'))};
for(const n of ['langit','awan','gunung','tanah','sd','pagar','pohon','depan'])go(`lapisUtama(c,'${n}')`,n);
