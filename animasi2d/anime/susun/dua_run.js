const fs=require('fs');const D='/home/claude/kantong-kiri-narasi/animasi2d';const {GlobalFonts}=require('@napi-rs/canvas');GlobalFonts.registerFromPath('/tmp/kerja/baloo.ttf','Baloo');
const j=require('./jalan.js')([D,D+'/anime'],['lib.js','world25.js','tokoh.js','dunia.js','pentol.js','lukis.js','dua.js']);j.ev('buatGerobak();GARIS=.8;ASLI='+(process.env.ASLI||0));
const S=1.5,mode=process.argv[2];
if(mode!='g'){j.ev('lapTeras();lapKampung()');for(const n of['Brosur','Sepi']){j.ev(`MAIN.width=1240;MAIN.height=2204;{const c=MAIN.getContext('2d');c.setTransform(1240/1080,0,0,2204/1920,0,0);latar${n}(c)}`);fs.writeFileSync('U-'+n+'.png',j.main.toBuffer('image/png'))}}
else j.ev('lapTeras()');
for(const n of['Brosur','Sepi']){j.ev(`MAIN.width=${1080*S};MAIN.height=${1920*S};{const c=MAIN.getContext('2d');c.setTransform(${S},0,0,${S},0,0);kelompok${n}(c,1.2)}`);if(mode=='g'||1)fs.mkdirSync('g'+n,{recursive:true});fs.writeFileSync('g'+n+'/0072.png',j.main.toBuffer('image/png'))}
