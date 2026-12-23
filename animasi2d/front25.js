function frontFish25(c,p){const PX=p.par||0;c.save();c.translate(p.x,p.y);c.scale(p.s,p.s);c.rotate(p.rot||0);const o=p.open,b=ART.big.o.bar;
  c.save();c.translate(Math.sin(p.ph)*26-PX*1.1,-30);c.drawImage(ART.fb,-450,-420);c.restore();
  for(const s of[-1,1]){c.save();c.translate(s*300,110);c.scale(s,1);c.rotate(Math.sin(p.ph*.8)*.25);pth(c,'M0 -20 C90 -30 210 30 250 120 C150 150 40 110 -10 40Z','#5e5d46',INK,6);for(let i=0;i<6;i++)pth(c,`M14 ${i*6} L${210-i*22} ${98+i*6}`,null,'rgba(20,15,15,.45)',4);c.restore()}
  const jd=o*230;c.translate(PX*.12,0);
  if(o>.02)poly(c,[[-400,10],[400,10],[380,40+jd],[-380,40+jd]],'#5a1520');
  for(const s of[-1,1])pth(c,`M${s*375} 0 L${s*438} 8 Q${s*446} ${60+jd*.5} ${s*372} ${50+jd} L${s*352} ${46+jd} Q${s*392} ${40+jd*.5} ${s*375} 0Z`,'#77784f',INK,6);
  c.drawImage(ART.fj,-450,-110+30+jd);
  if(o>.02){c.save();const q=new Path2D(`M-395 15 C-250 ${40} 250 ${40} 395 15 C400 ${15+jd*.7} 330 ${30+jd} 0 ${62+jd} C-330 ${30+jd} -400 ${15+jd*.7} -395 15Z`);c.fillStyle=rg(c,0,60+jd*.4,20,400,[[0,'#17040a'],[.5,'#4a0f1c'],[1,'#7a2230']]);c.fill(q);c.clip(q);el(c,0,70+jd,190,70*o+14,'#d8656c');el(c,0,60+jd,110,34*o,'#ea8a86');
    for(let i=-15;i<=15;i++){const x=i*24;poly(c,[[x-10,58+jd-Math.abs(i)*1.7],[x+10,58+jd-Math.abs(i)*1.7],[x,58+jd-Math.abs(i)*1.7-26*o]],'#f6e7c4')}c.restore();c.strokeStyle=INK;c.lineWidth=6;c.stroke(q)}
  for(const s of[-1,1])for(const[x,y,dx,dy,i]of[[120,150,130,190,0],[220,130,190,150,1]]){const w=Math.sin(p.ph+i+s);taper(c,[s*x,y+jd],[s*(x+dx*.6),y+jd+30],[s*(x+dx)+w*26,y+jd+dy+w*20],17,3,b,4)}
  c.drawImage(ART.fh,-550,-320);
  for(let i=-15;i<=15;i++)if(o>.02){const x=i*24;poly(c,[[x-10,72-Math.abs(i)*1.8],[x+10,72-Math.abs(i)*1.8],[x,72-Math.abs(i)*1.8+24*o]],'#fff1cf')}
  for(const s of[-1,1]){const w=Math.sin(p.ph*.9+s);taper(c,[s*380,20],[s*560,-10+w*20],[s*(690)+w*20,190+w*50],26,3,b,5);taper(c,[s*90,-20],[s*170,-150],[s*(300)+w*30,-250+w*30],18,3,b,4);
    el(c,s*300,-76,44,40,INK);const g=p.glow||0;if(g>0){c.save();c.globalCompositeOperation='lighter';el(c,s*300,-76,150*g,150*g,rg(c,s*300,-76,5,150*g+1,[[0,`rgba(255,220,90,${.75*g})`],[1,'rgba(255,190,60,0)']]));c.restore()}
    el(c,s*300,-76,36,32,g>.3?'#ffe36a':'#d8c05a');el(c,s*296,-72,11,20,'#120a0a');el(c,s*300-12,-88,8,8,'#fff');pth(c,`M${s*358} -132 L${s*236} -92`,null,INK,22)}
  c.restore()}
