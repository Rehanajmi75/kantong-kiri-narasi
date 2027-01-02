// node cari.js pasar pagi | node cari.js "pasar pagi, payung, kucing" (beberapa sekaligus) | node cari.js kulkas --pk | node cari.js duduk --anime --pose | node cari.js --ekspresi --anime
// node cari.js "gerobak, rumah, malam" --3d = bagian dan tempat 3D (../tiga-d, panduan/latar-3d.md). Tanpa pilihan gaya, 2D dan 3D dicari sekaligus.
// Mencetak hanya isi daftar.txt yang cocok, beserta cara panggilnya.
const fs=require('fs');const E=fs.readFileSync(__dirname+'/daftar.txt','utf8').split('\n').filter(q=>q.trim()&&q[0]!='#').reduce((E,q)=>{if(q[0]=='>')E[E.length-1].catatan=q.slice(1).trim();else{const a=q.split('|').map(s=>s.trim());E.push({nama:a[0],gaya:a[1],jenis:a[2],tag:a[3],panggil:a.slice(4).join('|')})}return E},[]);
const A=process.argv.slice(2).map(s=>s.toLowerCase()),op=A.filter(a=>a.startsWith('--')).map(a=>a.slice(2)),K=A.filter(a=>!a.startsWith('--')).join(' ').split(/\s+/).filter(Boolean);
const J=[...new Set(E.map(e=>e.jenis))],salah=op.filter(o=>!['anime','pk','3d',...J].includes(o));if(!A.length||salah.length){console.log(salah.length?'Pilihan tidak dikenal: '+salah.join(', '):'Tulis kata yang dicari.','\nPilihan: --anime --pk --3d '+J.map(j=>'--'+j).join(' '));process.exit(1)}
const og=op.filter(o=>o=='anime'||o=='pk'||o=='3d'),oj=op.filter(o=>J.includes(o));let asal=0;
const skor=(e,k)=>{const n=e.nama.replace(/([A-Z])/g,' $1').toLowerCase().split(' ');return e.nama.toLowerCase()==k?4:n.includes(k)?3:e.tag.split(' ').includes(k)?2:k.length>3&&(n.concat(e.tag.split(' ')).some(q=>q.startsWith(k)||q.length>3&&k.startsWith(q)))?1:0};
const G=K.join(' ').split(',').map(s=>s.trim().split(/\s+/).filter(Boolean)).filter((g,i)=>g.length||!i);
for(const K of G){let L=E.filter(e=>(!og.length||og.includes(e.gaya))&&(!oj.length||oj.includes(e.jenis))).map(e=>{const s=K.map(k=>skor(e,k));return{...e,kena:s.filter(Boolean).length,s:s.reduce((a,b)=>a+b,0)}});
 if(K.length){const m=Math.max(...L.map(q=>q.kena),0);L=m?L.filter(e=>e.kena==m).sort((a,b)=>b.s-a.s):[]}const n=L.length,max=!K.length?60:G.length>1?4:12;L=L.slice(0,max);if(G.length>1)console.log('# '+K.join(' '));
 if(!n)console.log('Tidak ada yang cocok. Gambar baru, lalu masukkan ke daftar (README.md).');
 for(const e of L){console.log(`${e.nama} [${e.gaya} ${e.jenis}] ${e.panggil}`);if(e.catatan&&(n<4||e==L[0]&&K.length))console.log('   pilihan: '+e.catatan);if(e.gaya=='anime'&&['benda','kartu','uang'].includes(e.jenis)&&!/\b[XxYyZ]\b|hujanUang|banBerjalan|^kar\(|^meja\(|mejaDepan|orangTidur/.test(e.panggil))asal=1}if(n>max)console.log(`... ${n-max} lagi, persempit katanya`)}
if(asal)console.log('(anime tanpa X atau x: asal di tengah bawah, tempatkan dengan di(c,X,Y,Z,c=>{...},besar))');
