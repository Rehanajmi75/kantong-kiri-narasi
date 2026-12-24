// node latar_run.js <keluar-dir> [nama...]  acuan 768x1344
const fs=require('fs'),path=require('path');const X=path.join(__dirname,'..'),D=path.join(X,'..');const M=process.env.NM||'/tmp/kerja/node_modules';const {GlobalFonts}=require(M+'/@napi-rs/canvas');GlobalFonts.registerFromPath(process.env.FONT||'/tmp/kerja/baloo.ttf','Baloo');
const j=require('./jalan.js')([D,X,__dirname],['lib.js','world25.js','tokoh.js','dunia.js','pentol.js','lukis.js','dua.js','latar.js']);
const o=process.argv[2];fs.mkdirSync(o,{recursive:true});for(const n of process.argv.slice(3)){j.ev(`MAIN.width=768;MAIN.height=1344;{const c=MAIN.getContext('2d');c.setTransform(768/1080,0,0,1365.33/1920,0,-10);L_${n}(c)}`);fs.writeFileSync(`${o}/${n}.png`,j.main.toBuffer('image/png'));console.log(n)}
