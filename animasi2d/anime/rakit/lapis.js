// node lapis.js <vid> teks | node lapis.js <vid> <mulai> <langkah> [adegan:frame,...]   lapisan tokoh, margin 160x120
const fs=require('fs'),path=require('path');const X=path.join(__dirname,'..'),D=path.join(X,'..'),K=process.env.KERJA||'/tmp/kerja';const {GlobalFonts}=require((process.env.NM||K+'/node_modules')+'/@napi-rs/canvas');GlobalFonts.registerFromPath(K+'/baloo.ttf','Baloo');
const v=process.argv[2],O=`${K}/v${v}`;const S=1.5,J=JSON.parse(fs.readFileSync(O+'/video.json'));
const j=require('../draf/jalan.js')([D,X,path.join(X,'draf'),path.join(X,'karakter'),__dirname],['lib.js','world25.js','tokoh.js','dunia.js','pentol.js','lukis.js','dua.js','pentol33.js','gambar.js','alat.js','karakter.js','pemain.js','wajah.js',...(+v>45?['gambar46.js']:[]),...(process.argv[3]=='teks'?[]:[`v${v}.js`])]);
if(process.argv[3]=='teks'){fs.rmSync(O+'/teks',{recursive:true,force:true});fs.mkdirSync(O+'/teks');J.teks.forEach((q,i)=>{j.ev(`MAIN.width=1080;MAIN.height=300;caption1(MAIN.getContext('2d'),${JSON.stringify(q.w)},185)`);fs.writeFileSync(`${O}/teks/${i}.png`,j.main.toBuffer('image/png'))});process.exit()}
j.ev(`KATA=${JSON.stringify(J.kata)};MULAI=${JSON.stringify(J.mulai)};MAIN.width=${1400*S};MAIN.height=${2160*S};if(typeof siapV=='function')siapV()`);if(process.env.SAMPUL)j.ev('kar=lencana=kartu=()=>{}');let L=[];
if(process.argv[5])L=process.argv[5].split(',').map(x=>x.split(':').map(Number));else J.mulai.slice(0,-1).forEach((a,n)=>{const N=Math.ceil((J.mulai[n+1]-a+.22)*60);for(let i=0;i<N;i++)L.push([n,i])});
L=L.filter((q,i)=>i%+process.argv[4]==+process.argv[3]);
for(const[n,i]of L){fs.mkdirSync(`${O}/gp/${n}`,{recursive:true});const f=`${O}/gp/${n}/${String(i).padStart(4,'0')}.png`;
  j.ev(`{NS=${n};const c=MAIN.getContext('2d');c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,${1400*S},${2160*S});c.setTransform(${S},0,0,${S},${160*S},${120*S});c.imageSmoothingQuality='high';ADEGAN[${n}](c,${i/60-.1})}`);fs.writeFileSync(f,j.main.toBuffer('image/png'))}
