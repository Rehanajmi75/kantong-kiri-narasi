const W=1080,H=1920,TAU=Math.PI*2;
let _s=7;const seed=s=>_s=s;
function R(a=1,b){if(b===undefined){b=a;a=0}_s|=0;_s=_s+0x6D2B79F5|0;let t=Math.imul(_s^_s>>>15,1|_s);t=t+Math.imul(t^t>>>7,61|t)^t;return a+(b-a)*(((t^t>>>14)>>>0)/4294967296)}
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,k)=>a+(b-a)*k;
const lin=(t,a,b)=>cl((t-a)/(b-a)),ss=(t,a,b)=>{t=lin(t,a,b);return t*t*(3-2*t)};
const back=(t,a,b,s=1.9)=>{t=lin(t,a,b)-1;return t*t*((s+1)*t+s)+1};
const eo=(t,a,b)=>1-Math.pow(1-lin(t,a,b),3),ei=(t,a,b)=>Math.pow(lin(t,a,b),2.4);
const INK='#2b1a16';
function cv(w,h){const c=document.createElement('canvas');c.width=w;c.height=h;return c}
function rgb(h){return[parseInt(h.slice(1,3),16),parseInt(h.slice(3,5),16),parseInt(h.slice(5,7),16)]}
// Painterly pass: repaint a flat guide with bristle strokes that follow its edges
function paint(w,h,draw,o={}){
  const g=cv(w,h),c=g.getContext('2d',{willReadFrequently:true});draw(c);
  const d=c.getImageData(0,0,w,h).data;
  const q=cv(w>>2,h>>2),qc=q.getContext('2d',{willReadFrequently:true});qc.filter='blur(2px)';qc.drawImage(g,0,0,w>>2,h>>2);
  const e=qc.getImageData(0,0,w>>2,h>>2).data,qw=w>>2,qh=h>>2;
  const L=(x,y)=>{x=cl(x|0,0,qw-1);y=cl(y|0,0,qh-1);const i=(y*qw+x)*4;return e[i]*.3+e[i+1]*.59+e[i+2]*.11+e[i+3]*.3};
  const A=(x,y)=>x<0||y<0||x>=w||y>=h?0:d[((y|0)*w+(x|0))*4+3];
  const out=cv(w,h),k=out.getContext('2d');k.drawImage(g,0,0);k.lineCap='round';
  const flow=o.flow||((x,y)=>Math.sin(x*.004+y*.003)*.7+Math.sin(y*.007)*.4);
  for(const[size,dens,jit]of(o.passes||[[26,1.3,20],[13,1.1,20],[6,.55,24]])){
    const n=w*h/(size*size)*dens;
    for(let i=0;i<n;i++){
      const x=R(w),y=R(h);if(A(x,y)<248)continue;
      const X=x/4,Y=y/4,gx=L(X+1.5,Y)-L(X-1.5,Y),gy=L(X,Y+1.5)-L(X,Y-1.5),m=Math.hypot(gx,gy);
      let a=m>7?Math.atan2(gx,-gy):flow(x,y)+R(-.25,.25);
      let l=size*R(1.2,3.2)*(m>22?.7:1),dx=Math.cos(a)*l/2,dy=Math.sin(a)*l/2;
      if(A(x+dx*1.3,y+dy*1.3)<200||A(x-dx*1.3,y-dy*1.3)<200){dx*=.35;dy*=.35;if(A(x+dx,y+dy)<200||A(x-dx,y-dy)<200)continue}
      const p=((y|0)*w+(x|0))*4,j=R(-jit,jit),wv=R(-7,7),r=d[p]+j+wv,gg=d[p+1]+j,b=d[p+2]+j-wv;
      const bx=R(-.18,.18)*l*-dy/(l/2),by=R(-.18,.18)*l*dx/(l/2);
      const st=(ox,oy,lw,al,q)=>{k.strokeStyle=`rgba(${r+q|0},${gg+q|0},${b+q|0},${al})`;k.lineWidth=lw;k.beginPath();k.moveTo(x-dx+ox,y-dy+oy);k.quadraticCurveTo(x+bx+ox,y+by+oy,x+dx+ox,y+dy+oy);k.stroke()};
      st(0,0,size*R(.6,1),.62,0);
      const nx=-dy/(l/2)*size*.28,ny=dx/(l/2)*size*.28;
      if(size>5){st(nx,ny,size*.14,.4,16);st(-nx,-ny,size*.14,.4,-16)}
    }}
  if(o.ink)o.ink(k);
  if(o.blur){const f=cv(w,h),z=f.getContext('2d');z.filter=`blur(${o.blur}px)`;z.drawImage(out,0,0);return f}
  return out}
function P(c,f,s,lw){if(f){c.fillStyle=f;c.fill()}if(s){c.strokeStyle=s;c.lineWidth=lw;c.lineJoin=c.lineCap='round';c.stroke()}}
function el(c,x,y,rx,ry,f,s,lw,r=0){c.beginPath();c.ellipse(x,y,Math.abs(rx),Math.abs(ry),r,0,TAU);P(c,f,s,lw)}
function poly(c,p,f,s,lw,close=1){c.beginPath();p.forEach((q,i)=>i?c.lineTo(...q):c.moveTo(...q));if(close)c.closePath();P(c,f,s,lw)}
function pth(c,d,f,s,lw){const p=new Path2D(d);if(f){c.fillStyle=f;c.fill(p)}if(s){c.strokeStyle=s;c.lineWidth=lw;c.lineJoin=c.lineCap='round';c.stroke(p)}return p}
function rr(c,x,y,w,h,r,f,s,lw){c.beginPath();c.roundRect(x,y,w,h,r);P(c,f,s,lw)}
function lg(c,x0,y0,x1,y1,st){const g=c.createLinearGradient(x0,y0,x1,y1);st.forEach(([o,k])=>g.addColorStop(o,k));return g}
function rg(c,x,y,r0,r1,st){const g=c.createRadialGradient(x,y,r0,x,y,r1);st.forEach(([o,k])=>g.addColorStop(o,k));return g}
// tapered curve (barbels, whiskers)
function taper(c,p0,p1,p2,w0,w1,f,ink=0){const n=16,a=[],b=[];for(let i=0;i<=n;i++){const t=i/n,u=1-t,x=u*u*p0[0]+2*u*t*p1[0]+t*t*p2[0],y=u*u*p0[1]+2*u*t*p1[1]+t*t*p2[1];
  const tx=2*u*(p1[0]-p0[0])+2*t*(p2[0]-p1[0]),ty=2*u*(p1[1]-p0[1])+2*t*(p2[1]-p1[1]),m=Math.hypot(tx,ty)||1,w=mix(w0,w1,t)/2;a.push([x-ty/m*w,y+tx/m*w]);b.unshift([x+ty/m*w,y-tx/m*w])}
  if(ink)el(c,p0[0],p0[1],w0*.62,w0*.62,INK);poly(c,a.concat(b),f,ink?INK:null,ink);if(ink)el(c,p0[0],p0[1],w0*.42,w0*.42,f)}
function leaf(c,x,y,len,ang,droop,w,col,rib){ // banana leaf with torn edge
  const N=18,a=[],b=[],sp=[];let px=x,py=y,an=ang;for(let i=0;i<=N;i++){const t=i/N,ww=w*Math.sin(Math.PI*Math.pow(t,.7))*(i%3==1?.78:1);sp.push([px,py]);const nx=-Math.sin(an),ny=Math.cos(an);a.push([px+nx*ww,py+ny*ww]);b.unshift([px-nx*ww,py-ny*ww]);px+=Math.cos(an)*len/N;py+=Math.sin(an)*len/N;an+=droop/N}
  poly(c,a.concat(b),col);poly(c,sp.concat(b),'rgba(20,50,30,.22)');poly(c,sp,null,rib,w*.1,0)}
