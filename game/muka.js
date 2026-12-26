// ===== mata dan mulut: digambar sendiri di kanvas waktu game dibuka, terus dicat langsung ke kulit muka lewat bahan =====
// Mata kiri itu cermin mata kanan, jadi selalu lurus dan sama. Kotak: 8 kolom x 5 baris, 256x204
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
const t=new T3.CanvasTexture(C);t.flipY=false;t.premultiplyAlpha=true;t.anisotropy=4;t.generateMipmaps=true;t.minFilter=T3.LinearMipmapLinearFilter;MKU.t.value=t;MKU.e.value=MKB.map(q=>{const y=q.y*.93;return new T3.Vector4((y-.15-.9*q.b+q.c*.4)/100,q.x*.97/100,y/100,0)});return C}
// ukuran pilih kotak di titik, dibaca bahan orang
const MUKAV=`if(vEy.x>.5){vEm=0.;vIr=pow(kt.rgb,vec3(2.2));float mt=floor(kt.a*255.+.5),fc=step(4.5,mt),bk=0.,op=0.;
#if defined(USE_SKINNING)&&defined(BONE_TEXTURE)
float hl=length(getBoneMatrix(3.)[1].xyz),r1=length(getBoneMatrix(18.)[1].xyz)/hl;bk=(1.-length(getBoneMatrix(17.)[1].xyz)/hl)/.9;op=r1<.05?0.:(r1-.25)/.8;
#endif
vKp=vec3(bk>.74?20.+fc:bk>.28?10.+mt:mt,op>.55?33.:op>.06?32.:22.+floor(kn.z*255.+.5),fc);vEy.y=floor(kn.w*255.+.5);vKn=vec4(0.,uMe[int(mt)].xyz);}`;
// iris: 0 biasa, 1 bening, 2 embun, 3 senja, 4 permata, 5 purnama. Semuanya pupil bulat, bedanya di cahaya
const MATA=`vec3 eyE=vec3(0.);if(vEy.x>.5){float fc=vKp.z;vec2 q=vLp.xy;float sd=q.x<0.?-1.:1.,dp=step(.1,vLp.z);vec2 ec=vec2(sd*.118,mix(1.928,1.866,fc)),ep=q-ec,eu=vec2(ep.x*sd/.2,-ep.y/.159375)+.5,mu=vec2(q.x/.196,-(q.y-mix(1.800,1.737,fc))/.1561875)+.5;
float ei=floor(vKp.x+.5),mi=floor(vKp.y+.5);vec2 kc=vec2(.125,.19921875);vec4 te=texture2D(uMk,(vec2(mod(ei,8.),floor(ei/8.))+clamp(eu,.01,.99))*kc),tm=texture2D(uMk,(vec2(mod(mi,8.),floor(mi/8.))+clamp(mu,.01,.99))*kc);
vec2 ea=step(abs(eu-.5),vec2(.48)),ma=step(abs(mu-.5),vec2(.48));te*=ea.x*ea.y*dp;tm*=ma.x*ma.y*dp;vec3 sk=max(vColor,vec3(.02));float A=0.;
if(te.r+te.g>.003){float id=floor(vEy.y+.5);vec2 p=(ep-vec2(0.,vKn.y))/vKn.zw;float d=length(p),aa=fwidth(d)+.02,ir=1.-smoothstep(1.-aa,1.,d),t=clamp(.5-p.y*.5,0.,1.);
vec3 hi=vIr/max(max(vIr.r,max(vIr.g,vIr.b)),.05),c=mix(vIr,hi*max(.07,dot(vIr,vec3(.4))),.35);
vec3 e=mix(c*.42,mix(c*1.2,hi,.07),smoothstep(.15,.95,t));float br=smoothstep(.95,.1,length(p-vec2(0.,-.52)));
if(id>.5&&id<1.5)e+=hi*br*.38;else if(id>2.5&&id<3.5)e=mix(e,mix(hi,vec3(1.,.55,.30),.6)*.75,smoothstep(.45,1.,t)*.85);else if(id>3.5&&id<4.5){float n=.5+.5*sin(atan(p.y,p.x)*22.);e+=hi*(.10+.30*n*smoothstep(.35,.6,d)*smoothstep(.98,.8,d));}else if(id>4.5)e+=hi*(br*.24+.6*exp(-pow((length(p-vec2(0.,.10))-.72)/.085,2.))*smoothstep(.1,-.45,p.y));else e+=hi*br*.07;
float pu=1.-smoothstep(.40,.52,length(p*vec2(1.08,.95)));e=mix(e,c*.05,pu*(id>.5&&id<1.5?.85:1.));e*=1.-.72*smoothstep(.80,.97,d);
vec3 w=mix(vec3(.90,.90,.93),vec3(.52,.53,.66),te.b*.75);e=mix(e,e*.45,te.b*.8);w=mix(w,e,ir);
float h1=1.-smoothstep(.20,.27,length((p-vec2(-.30,.40))*vec2(1.,.92))),h2=1.-smoothstep(.09,.15,length(p-vec2(.36,-.42)));if(id>1.5&&id<2.5)h2=max(h2,max(1.-smoothstep(.07,.12,length(p-vec2(.02,-.62))),1.-smoothstep(.06,.10,length(p-vec2(.40,.24)))));float h=max(h1,h2*.85)*ir;w=mix(w,vec3(1.),h);
float k=clamp(te.r*1.05,0.,1.);A=te.g+(1.-te.g)*k;eyE=vec3(.22)*h*te.g*(1.-k);if(id>3.5&&id<4.5)eyE+=e*ir*te.g*.12*(1.-pu)*(1.-k);
diffuseColor.rgb=diffuseColor.rgb*(1.-A)+(te.g*w*(1.-k)+vec3(.020,.013,.017)*k)/sk;}
if(tm.a>.004){vec3 m=pow(clamp(tm.rgb/tm.a,0.,1.),vec3(2.2));diffuseColor.rgb=mix(diffuseColor.rgb,m/sk,tm.a);}}`;
