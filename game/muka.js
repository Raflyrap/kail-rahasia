// ===== mata dan mulut: digambar sendiri di kanvas waktu game dibuka, terus dicat langsung ke kulit muka lewat bahan =====
// Mata kiri itu cermin mata kanan, jadi selalu lurus dan sama. Kotak: 8 kolom x 5 baris, 256x204
// baris terakhir kolom 3-8 dipotong kecil 12 x 2 (128x102): 0-10 alis, 11-17 isi pipi
// 0-9 mata kebuka (cowo 5, cewe 5), 10-19 setengah merem, 20-21 merem, 22-31 mulut, 32-33 mulut lagi ngomong
// di kotak mata: merah = garis dan bulu mata, hijau = bagian yang kebuka, biru = bayangan kelopak
const MKU={t:{value:null},e:{value:[]}};
const MKB=[// w setengah lebar, t tinggi atas, b dalam bawah, l tebal bulu mata, s ekor, p letak puncak, x y jari-jari iris, c naik turun iris
{w:5.5,t:3.9,b:3.5,l:1.15,s:1.1,p:.05,x:3.5,y:4.1,c:.1},{w:5.5,t:3.0,b:3.4,l:1.05,s:.9,p:.1,x:3.4,y:3.9,c:-.25},{w:5.8,t:3.0,b:2.7,l:1.45,s:1.9,p:.3,x:3.1,y:3.5,c:.1},{w:5.6,t:2.2,b:2.1,l:1.15,s:1.3,p:.12,x:2.8,y:3.0,c:.05},{w:5.7,t:4.6,b:4.2,l:1.15,s:1.0,p:0,x:4.0,y:4.8,c:.05},
{w:5.7,t:4.9,b:4.5,l:1.3,s:1.6,p:.06,x:4.1,y:5.0,c:.1},{w:5.7,t:3.9,b:4.4,l:1.2,s:1.4,p:.1,x:4.0,y:4.8,c:-.35},{w:6.0,t:3.9,b:3.3,l:1.55,s:2.3,p:.3,x:3.7,y:4.3,c:.1},{w:5.8,t:3.0,b:2.7,l:1.3,s:1.8,p:.12,x:3.3,y:3.6,c:.05},{w:6.1,t:5.6,b:5.0,l:1.35,s:1.6,p:0,x:4.6,y:5.7,c:.05}];
function mukaGambar(){const C=document.createElement('canvas');C.width=2048;C.height=1024;const g=C.getContext('2d'),kotak=(i,k,f)=>{g.save();g.beginPath();g.rect(i%8*256,(i>>3)*204,256,204);g.clip();g.translate(i%8*256+128,(i>>3)*204+102);g.scale(k,-k);g.lineCap=g.lineJoin='round';f();g.restore()};
const pts=(a,b,c,d,n=28)=>[...Array(n+1)].map((_,i)=>{const t=i/n,u=1-t;return[0,1].map(j=>u*u*u*a[j]+3*u*u*t*b[j]+3*u*t*t*c[j]+t*t*t*d[j])});
const poli=(L,isi)=>{g.beginPath();L.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));if(isi){g.closePath();g.fillStyle=isi;g.fill()}};
// garis yang tebalnya berubah: w(t) = tebal di titik t
const kuas=(L,w,c)=>{const A=[],B=[];L.forEach((p,i)=>{const a=L[Math.max(0,i-1)],b=L[Math.min(L.length-1,i+1)],l=Math.hypot(b[0]-a[0],b[1]-a[1])||1,z=w(i/(L.length-1))/2,x=-(b[1]-a[1])/l*z,y=(b[0]-a[0])/l*z;A.push([p[0]+x,p[1]+y]);B.unshift([p[0]-x,p[1]-y])});poli(A.concat(B),c)};
const mata=(q,f,m)=>{g.fillStyle='#000';g.fillRect(-10,-8,20,16);g.globalCompositeOperation='lighter';const w=q.w,yb=-.4,k=1-m,t=m?q.t*.42:q.t,pk=q.p*w,a=[-w,yb],d=[w,yb+.2],U=pts(a,[-w*.72+pk*.5,yb+(t-yb)*1.32],[w*.52+pk*.5,yb+(t-yb)*1.36],d),L=pts(d,[w*.72,-q.b*1.18],[-w*.62,-q.b*1.24],a);
 poli(U.concat(L),'#0f0');
 g.save();poli(U.concat(L));g.closePath();g.clip();kuas(U.map(p=>[p[0],p[1]-.9]),()=>2.6,'#00f');g.restore();
 kuas(U.map(p=>[p[0],p[1]+q.l*.22]),x=>q.l*(.34+.86*Math.pow(x,.75)),'#f00');
 const e=q.s,W=pts([w-1.5,yb+1.25],[w-.5,yb+.75],[w+.1,yb+.55],[w+e*.9,yb+.75+e*.28]);kuas(W,x=>q.l*1.15*(1-x)+.06,'#f00');
 if(f)[[.80,1.9,1.15],[.90,2.0,.65]].forEach(([z,j,n])=>{const p=U[Math.round(z*28)],o=j*(.55+q.s*.22);kuas(pts([p[0]-.2,p[1]],[p[0]+o*.3,p[1]+n*.2],[p[0]+o*.6,p[1]+n*.55],[p[0]+o*.8,p[1]+n*1.35]),x=>.85*(1-x)+.05,'#f00')});
 kuas(L.slice(1,f?20:18),x=>(f?.42:.36)*Math.sin(Math.PI*Math.min(1,.18+x*.9)),'#900000');
 kuas(pts([-w*.72,yb+q.t*.86+1.0],[-w*.35,q.t+2.0],[w*.4,q.t+2.15],[w*.92,yb+q.t*.62+1.2]),x=>.34*Math.sin(Math.PI*x)+.04,'#600000')};
MKB.forEach((q,i)=>{kotak(i,12.8,()=>mata(q,i>4,0));kotak(10+i,12.8,()=>mata(q,i>4,1))});
for(const f of[0,1])kotak(20+f,12.8,()=>{g.fillStyle='#000';g.fillRect(-10,-8,20,16);g.globalCompositeOperation='lighter';const w=5.6,L=pts([-w,-.6],[-w*.5,-2.9],[w*.5,-3.1],[w+.3,-.5]);kuas(L,x=>.45+.75*Math.sin(Math.PI*Math.min(1,.1+x*.8)),'#f00');if(f)for(const[z,n]of[[.72,.7],[.86,1.2],[.97,1.7]]){const p=L[Math.round(z*28)];kuas(pts(p,[p[0]+.4,p[1]-.3],[p[0]+n*.7,p[1]-.7],[p[0]+n,p[1]-.75]),x=>.7*(1-x)+.05,'#f00')}});
// ---- mulut
const G1='#6d2a32',IS='#74212c',LD='#ee7f88',GG='#fffaf0',BB='#df8580',lk=(a,b,c,d,w,z=G1)=>kuas(pts(a,b,c,d),x=>w*(.25+.75*Math.sin(Math.PI*x)),z),bibir=(y,w,c='#df858099')=>kuas(pts([-w,y],[-w*.4,y-.55],[w*.4,y-.55],[w,y]),x=>.9*Math.sin(Math.PI*x),c);
// mulut kebuka: sudut kiri kanan di y, atas melengkung o, dalam h. isi(potongan) digambar di dalamnya
const buka=(w,y,o,h,isi,b=1)=>{const U=pts([-w,y],[-w*.45,y+o],[w*.45,y+o],[w,y]),L=pts([w,y],[w*.75,y-h*1.3],[-w*.75,y-h*1.3],[-w,y]);if(b)kuas(L.map(p=>[p[0]*1.03,p[1]-.22]),x=>.95*Math.sin(Math.PI*x),BB);poli(U.concat(L),IS);g.save();poli(U.concat(L));g.closePath();g.clip();isi&&isi();g.restore();kuas(L,x=>.16+.14*Math.sin(Math.PI*x),G1);kuas(U,x=>.34+.2*Math.sin(Math.PI*x),G1)},el=(x,y,a,b,c)=>{g.beginPath();g.ellipse(x,y,a,b,0,0,7);g.fillStyle=c;g.fill()},gigi=(w,y,h)=>{g.beginPath();g.rect(-w,y-h,2*w,h+3);g.fillStyle=GG;g.fill()};
[()=>{kuas(pts([-1.9,-.7],[-.7,-1.55],[.7,-1.55],[1.9,-.7]),x=>1.0*Math.sin(Math.PI*x),'#e08a84b0');lk([-3.1,.45],[-1.4,-.75],[1.4,-.75],[3.1,.45],.5);for(const s of[-1,1])lk([s*2.9,.35],[s*3.1,.5],[s*3.25,.65],[s*3.3,.85],.3)},
()=>buka(3.7,.9,-.55,2.9,()=>{el(0,-2.2,2.2,1.25,LD);gigi(4,-.15,.75)}),
()=>{const U=pts([-2.9,0],[-1.6,1.55],[-.5,1.35],[0,.85],14).concat(pts([0,.85],[.5,1.35],[1.6,1.55],[2.9,0],14)),M=pts([2.9,0],[1,-.45],[-1,-.45],[-2.9,0]);poli(U.concat(M),'#d3706f');poli(pts([-2.9,0],[-1,-.45],[1,-.45],[2.9,0]).concat(pts([2.9,0],[1.5,-2.2],[-1.5,-2.2],[-2.9,0])),'#e58c89');el(-.1,-.95,1.0,.26,'#ffd9d4aa');lk([-3,.05],[-1,-.5],[1,-.5],[3,.05],.38)},
()=>{poli(pts([-1.35,.05],[-1.1,1.2],[1.1,1.2],[1.35,.05]).concat(pts([1.35,.05],[1.2,-1.5],[-1.2,-1.5],[-1.35,.05])),'#e08784');lk([-1.45,-.05],[-.6,.42],[.6,.42],[1.45,-.05],.46);el(0,-.6,.5,.17,'#ffdcd6aa')},
()=>buka(3.9,.85,-.75,2.05,()=>{gigi(5,.9,4.2);g.strokeStyle='#8a5a5c88';g.lineWidth=.13;for(let i=-3;i<4;i++){g.beginPath();g.moveTo(i*1.08,2);g.lineTo(i*1.0,-3);g.stroke()}g.beginPath();g.moveTo(-4,-.05);g.quadraticCurveTo(0,-1.15,4,-.05);g.lineWidth=.17;g.stroke()}),
()=>{buka(3.4,.85,-.45,2.2,()=>gigi(4,.05,.55));const T=pts([-1.45,-.75],[-1.75,-4.3],[1.75,-4.3],[1.45,-.75]);poli(T,LD);kuas(T,()=>.26,'#b04a58');lk([0,-1.1],[0,-1.7],[0,-2.1],[0,-2.5],.24,'#cc5f6b');el(-.6,-2.6,.28,.42,'#ffc9ccaa')},
()=>{buka(3.4,.8,-.6,2.2,()=>el(0,-1.75,1.9,.95,LD));for(const s of[1])poli([[s*1.15,.12],[s*2.15,.42],[s*1.72,-.95]],GG)},
()=>buka(3.9,1.35,.25,4.1,()=>{el(0,-2.6,2.5,1.5,LD);lk([0,-1.5],[0,-2],[0,-2.4],[0,-3],.2,'#cc5f6b');gigi(5,.72,.55)}),
()=>{kuas(pts([-1,-1.05],[-.4,-1.55],[.4,-1.55],[1,-1.05]),x=>.7*Math.sin(Math.PI*x),'#e08a8499');for(const s of[-1,1])kuas(pts([0,.45],[s*.35,-.95],[s*2.0,-1.15],[s*2.75,.35]),x=>.34+.1*Math.sin(Math.PI*x),G1);poli([[-.42,.62],[.42,.62],[0,.1]],'#c8606a')},
()=>{kuas(pts([-.9,-.85],[.1,-1.5],[1.2,-1.35],[2.2,-.55]),x=>.85*Math.sin(Math.PI*x),'#e08a84a0');kuas(pts([-2.5,-.25],[-.8,-.75],[1.4,-.6],[3.2,1.05]),x=>.26+.3*Math.sin(Math.PI*Math.min(1,x*.9+.05)),G1);lk([2.85,.85],[3.15,1.05],[3.4,1.2],[3.45,1.5],.34)}
].forEach((f,i)=>kotak(22+i,15.06,f));
kotak(32,15.06,()=>buka(2.3,.5,.45,1.9,()=>{el(0,-1.5,1.6,.8,LD);gigi(3,.62,.4)}));kotak(33,15.06,()=>buka(2.9,.9,.7,3.5,()=>{el(0,-2.3,2.1,1.35,LD);gigi(4,.95,.6)}));
// ---- alis dan isi pipi, kotak kecil. Alis kanan (pangkal di kiri), 1 satuan = 6,2 titik
const kcl=(n,k,f)=>{const X=512+n%12*128,Y=816+(n/12|0)*102;g.save();g.beginPath();g.rect(X,Y,128,102);g.clip();g.translate(X+64,Y+51);g.scale(k,-k);g.lineCap=g.lineJoin='round';f();g.restore()};
let sd=11;const ac=()=>(sd=(sd*16807)%2147483647)/2147483647;
// a pangkal, b c lengkung, d ekor, w tebal, h banyak helai yang keluar garis
const alis=(a,b,c,d,w,h=.35,cut=[])=>{const L=pts(a,b,c,d,40),T=x=>w*Math.min(1,.62+x*2.2)*(1-Math.pow(x,2.4)*.86);kuas(L,T,'#fff');for(let i=0;i<46;i++){const x=.01+.93*i/46,p=L[Math.round(x*40)],q=L[Math.min(40,Math.round(x*40)+3)],m=Math.atan2(q[1]-p[1],q[0]-p[0]),u=(ac()-.5)*T(x)*.95,j=m+(x<.16?1.15:.55)*(1-x*.75)*(u<0?1:.7)+(ac()-.5)*.2,l=(.9+ac()*.7)*(.55+h)*(w/1.6);const X=p[0]-Math.sin(m)*u,Y=p[1]+Math.cos(m)*u;kuas([[X,Y],[X+Math.cos(j)*l*.5,Y+Math.sin(j)*l*.5],[X+Math.cos(j)*l,Y+Math.sin(j)*l*.9]],x=>.3*(1-x)+.05,'#fff')}
 g.globalCompositeOperation='destination-out';for(const x of cut){const p=L[Math.round(x*40)];g.beginPath();g.moveTo(p[0]-.55,p[1]-2.2);g.lineTo(p[0]+.75,p[1]+2.2);g.lineWidth=.95;g.strokeStyle='#000';g.stroke()}g.globalCompositeOperation='source-over'};
const SL=[[-6.6,-.9],[-3,1.5],[2.4,2.5],[7.2,-.5],1.9,.35];
[[[-6.3,-.6],[-2.6,1.4],[2.4,1.9],[6.9,-.6],1.35,.3],[[-6.5,-.7],[-3,1.3],[2.6,2.1],[7.2,-.4],1.7,.12],[[-6.2,-.5],[-2.6,1.5],[2.4,2.1],[7.0,-.8],.85,.12],[[-6.8,-.7],[-3,1.3],[2.6,2.1],[7.3,-.5],2.5,.5],[[-6.3,-1.3],[-3,2.4],[2.6,3.1],[7.1,-1.2],1.3,.2],[[-6.6,.1],[-2.6,.7],[2.6,.8],[7.1,-.1],1.75,.3],[[-6.8,-2.0],[-2.6,.3],[2.8,2.9],[7.3,.7],2.0,.25],[...SL,[.70]],[...SL,[.60,.76]],[[-6.8,-.6],[-2.8,1.3],[2.6,1.8],[7.1,-.7],2.15,1.15],SL].forEach((q,i)=>kcl(i,8.1,()=>alis(...q)));
const blr=(x,y,a,b,c,f=.35)=>{const q=g.createRadialGradient(0,0,0,0,0,1);q.addColorStop(0,c);q.addColorStop(f,c);q.addColorStop(1,c.slice(0,7)+'00');g.save();g.translate(x,y);g.scale(a,b);g.fillStyle=q;g.beginPath();g.arc(0,0,1,0,7);g.fill();g.restore()},jrw=(x,y,r)=>{blr(x,y,r*1.9,r*1.7,'#e0564c70',.2);blr(x,y,r,r*.95,'#d5473fd8',.45);blr(x-r*.15,y+r*.2,r*.42,r*.4,'#ffe9cdf0',.4)};
kcl(11,8.1,()=>{for(let i=0;i<20;i++){const a=ac()*6.28,r=Math.sqrt(ac());blr(Math.cos(a)*r*5.6,Math.sin(a)*r*2.9,.26+ac()*.24,.24+ac()*.2,'#9a5a3688',.5)}});
kcl(12,8.1,()=>{jrw(1.6,1.2,.72);jrw(-1.9,-1.5,.55);jrw(3.9,-1.9,.42)});kcl(13,8.1,()=>{jrw(.4,-1.0,.68);jrw(3.0,1.0,.45)});
kcl(14,8.1,()=>{kuas(pts([-.5,1.5],[.55,.8],[.55,-.8],[-.5,-1.5]),x=>.5*Math.sin(Math.PI*x)+.03,'#8f4a3c99');blr(.55,0,1.1,1.9,'#8f4a3c30',.1);blr(-1.2,0,1.1,1.6,'#ffffff30',.1)});
kcl(15,8.1,()=>{blr(0,0,.62,.6,'#3a221cf2',.72);blr(-.16,.2,.2,.16,'#a07868a0',.3)});
kcl(16,8.1,()=>{g.rotate(-.36);const R=(x,y,w,h,r,c)=>{g.beginPath();g.moveTo(x+r,y);g.arcTo(x+w,y,x+w,y+h,r);g.arcTo(x+w,y+h,x,y+h,r);g.arcTo(x,y+h,x,y,r);g.arcTo(x,y,x+w,y,r);g.closePath();g.fillStyle=c;g.fill()};R(-5.1,-1.85,10.2,3.5,1.7,'#8a563c50');R(-5,-1.6,10,3.4,1.65,'#e9b48a');R(-5,-.2,10,1.9,.95,'#f3c49c');R(-1.75,-1.35,3.5,2.9,.4,'#fbe3c8');for(const x of[-3.7,-2.7,2.7,3.7])for(const y of[-.75,.15,1.05]){g.beginPath();g.arc(x,y,.17,0,7);g.fillStyle='#b97a55';g.fill()}});
kcl(17,8.1,()=>{for(let i=0;i<13;i++){const x=(ac()*2-1)*5.6;blr(x,(ac()*2-1)*1.5-Math.abs(x)*.08,.24+ac()*.2,.22+ac()*.18,'#9a5a3680',.5)}});
const t=new T3.CanvasTexture(C);t.flipY=false;t.premultiplyAlpha=true;t.anisotropy=4;t.generateMipmaps=true;t.minFilter=T3.LinearMipmapLinearFilter;MKU.t.value=t;MKU.e.value=MKB.map(q=>{const y=q.y*.93;return new T3.Vector4((y-.15-.9*q.b+q.c*.4)/100,q.x*.97/100,y/100,0)});return C}
// ukuran pilih kotak di titik, dibaca bahan orang
// dari titik kepala: kn = 0, alis + 12 pipi, mulut, bola mata + 8 warna pipi. tg = warna alis. kt = warna iris + bentuk mata
// tulang eyes = kedip, lash = lebar / ngomong / mingkem, mouth = lengkung senyum, brow = naik turun alis
const MUKAV=`mkO=vec3(-1.);if(vEy.x>.5){vEm=0.;vIr=pow(kt.rgb,vec3(2.2));float mt=floor(kt.a*255.+.5),fc=step(4.5,mt),bk=0.,ml=floor(kn.z*255.+.5),tk=0.,mg=0.,wd=1.,cu=0.,ao=0.;
#if defined(USE_SKINNING)&&defined(BONE_TEXTURE)
mat4 bH=getBoneMatrix(3.),bL=getBoneMatrix(18.),bB=getBoneMatrix(19.);float hl=length(bH[1].xyz);bk=(1.-length(getBoneMatrix(17.)[1].xyz)/hl)/.9;wd=length(bL[0].xyz)/hl;tk=clamp(length(bL[1].xyz)/hl-.02,0.,1.);mg=clamp(length(bL[2].xyz)/hl-.02,0.,1.);cu=length(getBoneMatrix(20.)[1].xyz)/hl-1.;vec4 bp=vec4(0.,1.95,.28,1.);ao=clamp(dot(bH[1].xyz,(bB*bp-bH*bp).xyz)/(hl*hl),-.03,.03);
#endif
float ot=(ml>3.5&&ml<7.5)||(ml>.5&&ml<1.5)?1.:0.,ap=floor(kn.y*255.+.5);
vKp=vec3(bk>.74?20.+fc:bk>.28?10.+mt:mt,ml+(ot>.5?16.:0.),fc+2.*ap);vEy.y=floor(kn.w*255.+.5);vKn=vec4(0.,uMe[int(mt)].xyz);vKt=vec4(pow(max(tg,vec3(0.)),vec3(2.2)),ao);mkO=vec3(ot>.5?max(1.-mg,tk):tk,clamp(wd-.5,0.,1.),clamp(cu*.5+.5,0.,1.))*.15;}`;
// iris: 0 biasa, 1 bening, 2 embun, 3 senja, 4 permata, 5 purnama. Semuanya pupil bulat, bedanya di cahaya
const MATA=`vec3 eyE=vec3(0.);if(vEy.x>.5){float ap=floor(vKp.z+.5),fc=mod(ap,2.),ey=mix(1.928,1.866,fc);ap=floor(ap*.5);float al=mod(ap,12.),pp=floor(ap/12.),wb=floor(floor(vEy.y+.5)/8.);vec2 q=vLp.xy;float sd=q.x<0.?-1.:1.,dp=step(.1,vLp.z);vec2 ec=vec2(sd*.118,mix(1.928,1.866,fc)),ep=q-ec,eu=vec2(ep.x*sd/.2,-ep.y/.159375)+.5;
vec3 sk=max(vColor,vec3(.02));
// pipi: rona digambar pakai rumus, isinya dari kotak kecil
{vec2 c=vec2(q.x*sd,q.y-ey);vec3 bc=wb<.5?vec3(1.,.42,.46):wb<1.5?vec3(1.,.56,.36):wb<2.5?vec3(1.,.40,.28):wb<3.5?vec3(.80,.30,.46):vec3(.95,.22,.24);float b=0.;
if(pp<.5||pp>4.5){vec2 e=(c-vec2(.158,-.078))/vec2(.044,.026);b=exp(-dot(e,e))*(pp>4.5?.34:.52);}
else if(pp>1.5&&pp<2.5){float e=length((c-vec2(.156,-.076))/vec2(.040,.033));b=.72*(1.-smoothstep(.30,1.25,e));}
else if(pp>2.5&&pp<3.5){vec2 r=c-vec2(.172,-.056);r=vec2(r.x*.80+r.y*.60,-r.x*.60+r.y*.80)/vec2(.066,.021);b=exp(-dot(r,r))*.68;}
else if(pp>3.5&&pp<4.5){float y=(c.y+.060+.10*c.x)/.030;b=exp(-y*y)*smoothstep(.235,.10,c.x)*.50;}
b*=dp;diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*bc+bc*.035,b);
// hidung sama kelopak dikasih bayangan tipis biar mukanya nggak rata
vec2 n=(vec2(q.x,q.y-ey)-vec2(0.,-.086))/vec2(.020,.0065);float sh=exp(-dot(n,n))*.20;n=(vec2(abs(q.x)-.105,q.y-ey-.050))/vec2(.055,.012);sh+=exp(-dot(n,n))*.07;n=(vec2(q.x,q.y-ey+.172))/vec2(.030,.008);sh+=exp(-dot(n,n))*.10;diffuseColor.rgb*=mix(vec3(1.),vec3(.80,.52,.46),sh*dp);
vec2 kz=vec2(.0625,.099609375);
#define KCL(n,u) (vec2(.25,.796875)+(vec2(mod(n,12.),floor((n)/12.))+clamp(u,.02,.98))*kz)
#define KDL(u) (step(abs(u.x-.5),.47)*step(abs(u.y-.5),.47)*dp)
float id=-1.;vec2 dc=vec2(.150,-.076);if(pp>4.5&&pp<5.5)id=11.;else if(pp>5.5&&pp<6.5)id=sd>0.?12.:13.;else if(pp>6.5&&pp<7.5){id=14.;dc=vec2(.108,-.112);}else if(pp>7.5&&pp<8.5&&sd>0.){id=15.;dc=vec2(.088,-.104);}else if(pp>8.5&&sd<0.)id=16.;
if(id>-.5){vec2 u=vec2(c.x-dc.x,dc.y-c.y)/vec2(.125,.0996)+.5;if(id>15.5)u.x=1.-u.x;vec4 t=texture2D(uMk,KCL(id,u))*KDL(u);if(t.a>.004)diffuseColor.rgb=mix(diffuseColor.rgb,pow(clamp(t.rgb/t.a,0.,1.),vec3(2.2))*(id>15.5?1.:.35)+(id>15.5?vec3(0.):diffuseColor.rgb*pow(clamp(t.rgb/t.a,0.,1.),vec3(1.2))*.65),t.a);}
if(pp>4.5&&pp<5.5){vec2 u=vec2(q.x,ey-.070-q.y)/vec2(.125,.0996)+.5;vec4 t=texture2D(uMk,KCL(17.,u))*KDL(u);if(t.a>.004)diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*pow(clamp(t.rgb/t.a,0.,1.),vec3(1.2)),t.a);}
// alis. Yang silet cuma sebelah
{float a=al;if(a>6.5&&a<8.5&&sd>0.)a=10.;vec2 u=vec2(c.x-.119,.0855+vKt.a-c.y)/vec2(.125,.0996*mix(1.,.86,fc))+.5;float t=texture2D(uMk,KCL(a,u)).a*KDL(u);diffuseColor.rgb=mix(diffuseColor.rgb,vKt.rgb*.30+vec3(.002),clamp(t*1.05,0.,.95));}}
float ei=floor(vKp.x+.5);vec2 kc=vec2(.125,.19921875);vec4 te=texture2D(uMk,(vec2(mod(ei,8.),floor(ei/8.))+clamp(eu,.01,.99))*kc);
vec2 ea=step(abs(eu-.5),vec2(.48));te*=ea.x*ea.y*dp;float A=0.;
if(te.r+te.g>.003){float id=mod(floor(vEy.y+.5),8.);vec2 p=(ep-vec2(0.,vKn.y))/vKn.zw;float d=length(p),aa=fwidth(d)+.02,ir=1.-smoothstep(1.-aa,1.,d),t=clamp(.5-p.y*.5,0.,1.);
vec3 hi=vIr/max(max(vIr.r,max(vIr.g,vIr.b)),.05),c=mix(vIr,hi*max(.07,dot(vIr,vec3(.4))),.35);
vec3 e=mix(c*.42,mix(c*1.2,hi,.07),smoothstep(.15,.95,t));float br=smoothstep(.95,.1,length(p-vec2(0.,-.52)));
if(id>.5&&id<1.5)e+=hi*br*.38;else if(id>2.5&&id<3.5)e=mix(e,mix(hi,vec3(1.,.55,.30),.6)*.75,smoothstep(.45,1.,t)*.85);else if(id>3.5&&id<4.5){float n=.5+.5*sin(atan(p.y,p.x)*22.);e+=hi*(.10+.30*n*smoothstep(.35,.6,d)*smoothstep(.98,.8,d));}else if(id>4.5)e+=hi*(br*.24+.6*exp(-pow((length(p-vec2(0.,.10))-.72)/.085,2.))*smoothstep(.1,-.45,p.y));else e+=hi*br*.07;
float pu=1.-smoothstep(.40,.52,length(p*vec2(1.08,.95)));e=mix(e,c*.05,pu*(id>.5&&id<1.5?.85:1.));e*=1.-.72*smoothstep(.80,.97,d);
vec3 w=mix(vec3(.90,.90,.93),vec3(.52,.53,.66),te.b*.75);e=mix(e,e*.45,te.b*.8);w=mix(w,e,ir);
float h1=1.-smoothstep(.20,.27,length((p-vec2(-.30,.40))*vec2(1.,.92))),h2=1.-smoothstep(.09,.15,length(p-vec2(.36,-.42)));if(id>1.5&&id<2.5)h2=max(h2,max(1.-smoothstep(.07,.12,length(p-vec2(.02,-.62))),1.-smoothstep(.06,.10,length(p-vec2(.40,.24)))));float h=max(h1,h2*.85)*ir;w=mix(w,vec3(1.),h);
float k=clamp(te.r*1.05,0.,1.);A=te.g+(1.-te.g)*k;eyE=vec3(.22)*h*te.g*(1.-k);if(id>3.5&&id<4.5)eyE+=e*ir*te.g*.12*(1.-pu)*(1.-k);
diffuseColor.rgb=diffuseColor.rgb*(1.-A)+(te.g*w*(1.-k)+vec3(.020,.013,.017)*k)/sk;}
// mulut: gambar mingkem dan gambar kebuka dicampur, yang kebuka tingginya ngikut seberapa mangap
{float mv=floor(vKp.y+.5),ot=step(15.5,mv),ml=mv-16.*ot;vec3 mp=vTg/.15;float x=q.x/(mp.y+.5),y=q.y-mix(1.800,1.737,fc)-(mp.z*2.-1.)*x*x*7.,o=mp.x,w=smoothstep(.07,.30,o),
c1=22.+(ot>.5?0.:ml),c2=ot>.5?22.+ml:33.;vec2 a=vec2(x/.196,-y/.1561875)+.5,b=vec2(x/(.196*(ot>.5?mix(.86,1.,min(o,1.)):1.)),-((y-.004)/max(o,.07)+.004)/.1561875)+.5,ma=step(abs(a-.5),vec2(.48)),mb=step(abs(b-.5),vec2(.48));
vec4 tm=mix(texture2D(uMk,(vec2(mod(c1,8.),floor(c1/8.))+clamp(a,.01,.99))*kc)*ma.x*ma.y,texture2D(uMk,(vec2(mod(c2,8.),floor(c2/8.))+clamp(b,.01,.99))*kc)*mb.x*mb.y,w)*dp;
if(tm.a>.004){vec3 m=pow(clamp(tm.rgb/tm.a,0.,1.),vec3(2.2));diffuseColor.rgb=mix(diffuseColor.rgb,m/sk,tm.a);}}}`;
// ===== bentuk kepala: dipahat dari satu kepala dasar. L = lebar di 7 tinggi (ubun, dahi, mata, tulang pipi, mulut, rahang, dagu), d = dagu turun, k = dagu maju
const WJY=[.36,.16,0,-.07,-.13,-.18,-.235],WJL=[
{L:[.99,.98,.945,.905,.865,.825,.79],d:.022,k:.002},{L:[1.0,1.0,.985,.99,.98,.945,.86],d:-.008,k:-.004},{L:[.98,.965,.94,.93,.955,1.02,1.12],d:.014,k:.004},{L:[.99,.98,.94,.875,.79,.70,.58],d:.036,k:.006},{L:[.95,.93,.885,.86,.84,.82,.80],d:.060,k:.002},{L:[1.0,1.02,.98,.915,.81,.695,.54],d:.018,k:.004},{L:[.95,.935,.94,.965,.865,.735,.62],d:.032,k:.004},{L:[.97,.955,.90,.83,.785,.775,.75],d:.040,k:.004}],
ssW=x=>{x=x<0?0:x>1?1:x;return x*x*(3-2*x)},wjS=(q,e)=>{const Y=WJY,L=q.L;if(e>=Y[0])return L[0];for(let i=1;i<7;i++)if(e>=Y[i])return L[i]+(L[i-1]-L[i])*ssW((e-Y[i])/(Y[i-1]-Y[i]));return L[6]};
// geser satu titik kepala (w = bobot)
function wjGeser(P,i,q,ey,w){const x=P[i],y=P[i+1],z=P[i+2],e=y-ey;let X=x*wjS(q,e),Y=y,Z=z;
 // garis rahang naik ke arah kuping, bukan rata kayak mangkok
 Y+=.075*ssW((.20-z)/.24)*ssW((-.085-e)/.12);Y-=q.d*ssW((-.045-e)/.17)*ssW((z-.02)/.16);
 // dagu maju dikit, bawah bibir masuk dikit, ujung hidung lebih jelas
 const f=Math.exp(-x*x/.0042);Z+=q.k*f*ssW((-.165-e)/.05)+.012*Math.exp(-x*x/.0004-(e+.072)**2/.0005)-.005*f*Math.exp(-((e+.165)**2)/.0003);
 // belakang kepala membulat turun ke tengkuk
 if(z<0)Z=z*(1-.42*ssW((-.01-e)/.17)*ssW(-z/.05));
 P[i]=x+(X-x)*w;P[i+1]=y+(Y-y)*w;P[i+2]=z+(Z-z)*w}
const WJC=new Map();function kepala(c,wj){const k=c+wj;let r=WJC.get(k);if(r)return r;const g=MD.g['kpl'+c],a=g.attributes,P=a.position.array.slice(),J=a.skinIndex.array,I=g.index.array,n=P.length/3,ey=c=='f'?1.866:1.928;let q=WJL[wj]||WJL[0];if(c=='m')q={...q,L:q.L.map((v,i)=>v+[0,0,0,.004,.015,.03,.04][i])};for(let i=0;i<n;i++)if(J[i*4]==3)wjGeser(P,i*3,q,ey,1);
 const H=new Map(),W=new Int32Array(n),N=new Float32Array(n*3),O=a.position.array;for(let i=0;i<n;i++){const h=Math.round(O[i*3]*5000)+','+Math.round(O[i*3+1]*5000)+','+Math.round(O[i*3+2]*5000);if(!H.has(h))H.set(h,i);W[i]=H.get(h)}
 for(let t=0;t<I.length;t+=3){const[A,B,C]=[I[t]*3,I[t+1]*3,I[t+2]*3],u=[0,1,2].map(j=>P[B+j]-P[A+j]),v=[0,1,2].map(j=>P[C+j]-P[A+j]),m=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]];for(const z of[A,B,C])for(let j=0;j<3;j++)N[W[z/3]*3+j]+=m[j]}
 const M=a.normal.array.slice();for(let i=0;i<n;i++)if(J[i*4]==3){const w=W[i]*3,l=Math.hypot(N[w],N[w+1],N[w+2])||1;for(let j=0;j<3;j++)M[i*3+j]=N[w+j]/l*127}
 // kulit kepala pakai satu warna rata, pipi dan bibir sekarang dilukis terpisah
 const U=a.uv.array.slice();let b=0,d=9;for(let i=0;i<n;i++)if(J[i*4]==3){const e=Math.hypot(O[i*3],O[i*3+1]-ey-.17,O[i*3+2]-.3);if(e<d){d=e;b=i}}const bu=U[b*2],bv=U[b*2+1];for(let i=0;i<n;i++)if(J[i*4]==3){U[i*2]=bu;U[i*2+1]=bv}
 r={P,N:M,U};WJC.set(k,r);return r}
