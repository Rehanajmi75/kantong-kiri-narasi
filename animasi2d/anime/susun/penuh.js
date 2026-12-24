// node penuh.js teks | node penuh.js <mulai> <langkah> [adegan:frame,...]   lapisan tokoh short 33, margin 160x120
const fs=require('fs');const D='/home/claude/kantong-kiri-narasi/animasi2d';const {GlobalFonts}=require('@napi-rs/canvas');GlobalFonts.registerFromPath('/tmp/kerja/baloo.ttf','Baloo');
const j=require('./jalan.js')([D,D+'/anime'],['lib.js','world25.js','tokoh.js','dunia.js','pentol.js','lukis.js','dua.js','pentol33.js']);const S=1.5,J=JSON.parse(fs.readFileSync('penuh.json'));j.ev('ASLI=1;GARIS=.8');
if(process.argv[2]=='teks'){fs.rmSync('teks33',{recursive:true,force:true});fs.mkdirSync('teks33');J.teks.forEach((q,i)=>{j.ev(`MAIN.width=1080;MAIN.height=300;caption1(MAIN.getContext('2d'),${JSON.stringify(q.w)},185)`);fs.writeFileSync(`teks33/${i}.png`,j.main.toBuffer('image/png'))});process.exit()}
j.ev(`buatGerobak();lapTeras();siap33();MAIN.width=${1400*S};MAIN.height=${2160*S}`);let L=[];
if(process.argv[4])L=process.argv[4].split(',').map(x=>x.split(':').map(Number));else J.mulai.slice(0,-1).forEach((a,n)=>{const N=Math.ceil((J.mulai[n+1]-a+.22)*60);for(let i=0;i<N;i++)L.push([n,i])});
L=L.filter((q,i)=>i%+process.argv[3]==+process.argv[2]);let kini=-1;
for(const[n,i]of L){if(n!=kini){j.ev('W33='+JSON.stringify(J.W[n]));fs.mkdirSync('gp/'+n,{recursive:true});kini=n}
  j.ev(`{const c=MAIN.getContext('2d');c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,${1400*S},${2160*S});c.setTransform(${S},0,0,${S},${160*S},${120*S});ADEGAN33[${n}](c,${i/60-.1})}`);fs.writeFileSync(`gp/${n}/${String(i).padStart(4,'0')}.png`,j.main.toBuffer('image/png'))}
