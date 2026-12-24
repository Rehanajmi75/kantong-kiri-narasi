const fs=require('fs');const N='/opt/node-tools/node_modules/@napi-rs/canvas';const {GlobalFonts}=require(N);
const D='/tmp/w/kantong-kiri-narasi/animasi2d';GlobalFonts.registerFromPath(D+'/baloo.woff2','Baloo');
const j=require('./jalan.js')([D,__dirname],['lib.js','art.js','world25.js','keranjang.js']);
j.ev('buildPak25();rapi()');j.ev(`globalThis.__c=cv(1080,1920);sampulKompos(__c.getContext('2d'),{x:540,y:862,s:1.28,ky:1130,w:510,h:195})`);
fs.writeFileSync('kp.png',j.ev('__c').toBuffer('image/png'));
