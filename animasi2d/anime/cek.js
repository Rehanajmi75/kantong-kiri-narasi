const {GlobalFonts}=require('@napi-rs/canvas');GlobalFonts.registerFromPath(''+__dirname+'/baloo.ttf','Baloo');const fs=require('fs');const D=require('path').join(__dirname,'..');
const j=require('./jalan.js')([D,D+'/anime'],['lib.js','world25.js','tokoh.js','dunia.js','pentol.js']);
const [,,build,fn,out,...ts]=process.argv;let a=Date.now();j.ev(build);console.log('siap',Date.now()-a);
(async()=>{for(const t of ts){a=Date.now();j.ev(`{const c=MAIN.getContext('2d');c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,W,H);${fn}(c,${t})}`);fs.writeFileSync(out+(ts.length>1?'-'+t:'')+'.png',j.main.toBuffer('image/png'));console.log(t,Date.now()-a)}})()
