// node masker.js <keluar-dir>  masker benda (tanpa langit) dari komposisi latar luar ruang, untuk memotong lukisan jadi lapisan
const fs=require('fs'),path=require('path');const X=path.join(__dirname,'..'),D=path.join(X,'..');
const j=require('../draf/jalan.js')([D,X,path.join(X,'draf')],['lib.js','world25.js','tokoh.js','dunia.js','pentol.js','lukis.js','dua.js','latar.js']);
const o=process.argv[2];fs.mkdirSync(o,{recursive:true});
for(const n of ['pasar','pasarsore','kota99','malam','subuh27','pom74','hujankota','kebun','kampung']){j.ev(`{let s=L_${n}.toString().replace(/c\\.drawImage\\((langit|awan)\\([^;]*;/g,'').replace(/kembangApi\\([^;]*;/g,'');if(!['kota99','kampung'].includes('${n}'))s=s.replace(/tiangL\\([^;]*;/,'').replace(/tiangL\\([^)]*\\)/,'');
 if('${n}'=='malam')s=s.replace(/c\\.fillStyle=lg\\(c,0,0,0,1200[^;]*;c\\.fillRect\\(0,0,W,1200\\);seed\\(2\\);kuas[^;]*;for\\(let i=0;i<120[^;]*;[^;]*;[^;]*;/,'').replace(/\\/\\/ lampu untai[\\s\\S]*?tanahL/,'tanahL');
 MAIN.width=768;MAIN.height=1344;const c=MAIN.getContext('2d');c.setTransform(768/1080,0,0,1365.33/1920,0,-10);eval('('+s+')')(c)}`);fs.writeFileSync(`${o}/${n}.png`,j.main.toBuffer('image/png'));if(n=='kampung')fs.copyFileSync(`${o}/${n}.png`,`${o}/kampunghujan.png`)}
