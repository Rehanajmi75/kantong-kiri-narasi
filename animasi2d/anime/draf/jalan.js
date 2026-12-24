// node jalan.js halaman-dir "a.js,b.js" out.jpg evalExpr
const {createCanvas,Path2D,GlobalFonts,loadImage}=require((process.env.NM||'/tmp/kerja/node_modules')+'/@napi-rs/canvas');const fs=require('fs'),vm=require('vm'),path=require('path');
module.exports=function(dirs,files){
 const main=createCanvas(1080,1920);
 const ctx={console,Math,setTimeout,Path2D,Uint8ClampedArray,loadImage,readFile:p=>fs.readFileSync(p),
  document:{createElement:()=>createCanvas(1,1),getElementById:()=>main,fonts:{add(){}}},
  FontFace:class{async load(){}},fetch:async f=>({json:async()=>{for(const d of dirs){const p=path.join(d,f);if(fs.existsSync(p))return JSON.parse(fs.readFileSync(p))}return{env:[],e:[]}}}),MAIN:main};
 ctx.window=ctx;vm.createContext(ctx);
 let src='';for(const f of files){const p=dirs.map(d=>path.join(d,f)).find(p=>fs.existsSync(p));src+=fs.readFileSync(p,'utf8')+'\n'}
 vm.runInContext(src+'\nglobalThis.__e=s=>eval(s);',ctx,{filename:'gab.js'});
 return{main,ev:s=>ctx.__e(s)}}
