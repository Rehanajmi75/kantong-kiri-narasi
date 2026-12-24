// Pak Kantong transparan untuk latar (pak25 asli)
const fs=require('fs');const {GlobalFonts}=require('@napi-rs/canvas');GlobalFonts.registerFromPath('/home/user/repo/animasi2d/baloo.woff2','Baloo');
const j=require('./jalan.js')(['/home/user/repo/animasi2d',__dirname],['lib.js','art.js','world25.js','profil.js']);j.ev('buildPak25();rapi()');
const P={sapa:"{pit:.12,psi:-.06,tilt:.03,mouth:.8,brow:.7,look:[0,0],legs:1,L:{x:262,y:-96,a:.5,p:'open',b:-40,f:-1},R:{x:-236,y:96,p:'rest',b:46}}",
 tegak:"{pit:.12,psi:0,tilt:.02,mouth:.8,brow:.8,look:[0,0],legs:1,L:{x:236,y:104,p:'rest',b:-46},R:{x:-236,y:104,p:'rest',b:46}}",
 dua:"{pit:.12,psi:0,tilt:0,mouth:.8,brow:.8,look:[0,0],legs:1,L:{x:268,y:-70,a:.5,p:'open',b:-40,f:-1},R:{x:-268,y:-70,a:-.5,p:'open',b:40,f:1}}",
 senter:"{pit:.12,psi:.3,tilt:-.03,mouth:.35,round:1,brow:1,look:[.6,.05],legs:1,L:{x:232,y:110,p:'rest',b:-46},R:{x:-232,y:110,p:'rest',b:46}}"};
for(const n in P){j.ev(`globalThis.__c=cv(1000,1000);pak25(__c.getContext('2d'),{x:500,y:560,s:1.25,...${P[n]}})`);fs.writeFileSync(`out/pk-${n}.png`,j.ev('__c').toBuffer('image/png'))}
