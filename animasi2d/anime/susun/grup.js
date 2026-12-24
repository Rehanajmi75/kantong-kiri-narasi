// node grup.js outdir t0 fps n langkah mulai  -> PNG RGBA per frame
const {GlobalFonts}=require('@napi-rs/canvas');GlobalFonts.registerFromPath('/tmp/kerja/baloo.ttf','Baloo');const fs=require('fs');const D='/home/claude/kantong-kiri-narasi/animasi2d';
const j=require('./jalan.js')([D,D+'/anime'],['lib.js','world25.js','tokoh.js','dunia.js','pentol.js','lukis.js']);
const S=1.5;j.ev(`MAIN.width=${1080*S};MAIN.height=${1920*S}`);const [,,out,fps,a,b,st]=process.argv;fs.mkdirSync(out,{recursive:true});j.ev('buatGerobak()');if(process.env.SET)j.ev(process.env.SET);
for(let i=+a;i<+b;i+=+(st||1)){j.ev(`{const c=MAIN.getContext('2d');c.setTransform(${S},0,0,${S},0,0);kelompok(c,${i/ +fps})}`);fs.writeFileSync(`${out}/${String(i).padStart(4,'0')}.png`,j.main.toBuffer('image/png'))}
