// ===== event Pemburu Putri Duyung: kotak di laut, tepat di tengah keempat pulau. Mancing dari atas perahu =====
const DYH=17,DYG=[211,-219],EVT=5,DYN=3600e3,DYL=1200e3; // setengah sisi kotak (tinggi karakter 3 = 1,7 m, jadi 34 = kira-kira 20 m), titik tengah, nomor tujuan, tiap sejam, lamanya 20 menit
WP[EVT]=DYG;
// jadwal ikut jam, jadi semua pemain kebagian bareng. Admin bisa buka atau nutup manual
const dyJ=(t=Date.now())=>{const a=t%DYN,q=admD(t);if(q&&q.m=='off')return{on:0,s:0,off:1};const b=q?q.u:0;return a<DYL||b?{on:1,s:max(a<DYL?t-a+DYL:0,b)-t}:{on:0,s:DYN-a}},dyC=()=>relI(EVT),dyD=(x,z)=>{const[a,b]=dyC();return[x-a,z-b]};
const dyIn=(x=BT.x,z=BT.z,g=0)=>{const[a,b]=dyD(x,z);return abs(a)<DYH-g&&abs(b)<DYH-g},dyF=()=>P.sail&&dyIn()&&dyJ().on; // lagi bisa mancing di event
// titik lempar dari perahu: ke samping atau belakang, nggak nabrak badan perahu, dan jatuhnya di dalam kotak
function dySpot(){if(!dyF()||BT.v>1.4)return null;const L=bLen(kb());for(let i=0;i<25;i++)for(const s of i?[1,-1]:[1]){const f=camY+s*i*.13,d=f-BT.f;if(abs(S(d))<.55)continue;for(const l of[8.5,7.5,10,6.5]){const x=P.x+S(f)*l,z=P.z+K(f)*l;if(dyIn(x,z,.8))return{f,l,x,z}}}return null}
// ----- perabot: dibuat sekali waktu pertama dekat -----
const DV={g:null,on:0,t:0,h:0,q:0};
const dyW=new T3.ShaderMaterial({transparent:true,depthWrite:false,side:T3.DoubleSide,blending:T3.AdditiveBlending,uniforms:{t:FXU.t,k:{value:1}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 u;uniform float t,k;void main(){float x=u.x*34.,w=.5+.5*sin(x*.9+t*1.1)*sin(x*.37-t*.7),h=.35+.4*w,a=smoothstep(h,0.,u.y);float g=smoothstep(.06,0.,abs(fract(x*.5)-.5)*2.)*.0;vec3 c=mix(vec3(.18,.95,.88),vec3(1.,.55,.42),smoothstep(.0,.75,u.y));gl_FragColor=vec4(c,(a*a*.62+smoothstep(.05,.0,u.y)*.5+g)*k);}'}),
dyL=new T3.ShaderMaterial({transparent:true,depthWrite:false,blending:T3.AdditiveBlending,uniforms:{t:FXU.t,k:{value:1}},vertexShader:'varying vec2 u;void main(){u=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 u;uniform float t,k;float rg(vec2 p,float r,float w){return exp(-pow((length(p)-r)/w,2.));}void main(){vec2 p=u;float d=length(p),a=atan(p.y,p.x),o=0.;o+=rg(p,.62,.008)+rg(p,.66,.004)*.7;o+=smoothstep(.02,.0,abs(d-(.44+.12*cos(a*8.+t*.25))))*.7;o+=smoothstep(.02,.0,abs(d-(.34+.07*cos(a*8.-t*.35+3.14))))*.6;float s=fract(d*2.2-t*.12);o+=smoothstep(.06,.0,s)*(1.-smoothstep(.2,.95,d))*.25;float e=max(abs(p.x),abs(p.y));o+=smoothstep(.985,1.,e)*.8;o*=1.-smoothstep(.0,.0,d-2.);gl_FragColor=vec4(mix(vec3(.45,1.,.92),vec3(1.,.72,.55),smoothstep(.3,.7,d)),o*.42*k);}'});
function dyBuat(){const g=DV.g=new T3.Group(),n=DV.n=new T3.Mesh(G('duyungnama'),mat({roughness:.42,envMapIntensity:.7,fog:false}));MATS.push(n.material);n.scale.setScalar(1.75);n.position.y=9.6;g.add(n);DV.ti=[];
 for(const[a,b]of[[1,1],[1,-1],[-1,1],[-1,-1]]){const m=sh(new T3.Mesh(G('duyungtiang'),VM));m.position.set(a*DYH,0,b*DYH);m.scale.setScalar(1.15);const l=glowS('#ffd890');l.scale.set(3.4,3.4,1);l.position.y=3.3;m.add(l);g.add(m);DV.ti.push(m)}
 const N=[],V=new T3.Object3D();for(let i=1;i<14;i++)for(const s of[-1,1]){const q=(i/14*2-1)*DYH;N.push([q,s*DYH],[s*DYH,q])}const im=DV.ap=new T3.InstancedMesh(G('duyungapung'),VM,N.length);DV.N=N;DV.V=V;im.frustumCulled=false;g.add(im);
 DV.d=[0,1,2,3].map(i=>{const m=new T3.Mesh(new T3.PlaneGeometry(DYH*2,3.6).translate(0,1.8,0),dyW);m.position.set(K(i*PI/2)*DYH,.05,S(i*PI/2)*DYH);m.rotation.y=PI/2-i*PI/2;m.renderOrder=3;g.add(m);return m});
 DV.l=new T3.Mesh(new T3.PlaneGeometry(DYH*2,DYH*2).rotateX(-PI/2),dyL);DV.l.position.y=.24;DV.l.renderOrder=2;g.add(DV.l);sc.add(g)}
// ----- putri duyung nongol tiap 10 detik: muncul sampai dada, dadah, nyelam lagi. Cuma di dalam zona, waktu event buka
const NG={m:null,n:-1,on:0,a:0,x:0,z:0,s:0,v:V3(),w:V3()};
function dyNongol(dt,t,J){const di=J.on&&dyIn(P.x,P.z)&&!isRuang()&&!cineOn&&mode=='play'&&!(FS.q&&FS.q.f.sh=='duyung'&&(FS.s=='show'||FS.s=='stow')),w=Date.now()/1e3,n=floor(w/10);
 if(!di){if(NG.m)NG.m.visible=false;NG.on=0;NG.n=n;return}
 if(n!=NG.n&&!NG.on){NG.n=n;const[cx,cz]=dyC(),q=NG.v;let ok=0;for(let i=0;i<40&&!ok;i++){const f=camY+(rand()-.5)*(i<30?1.5:3),l=6+rand()*3.2,x=P.x+S(f)*l,z=P.z+K(f)*l;if(!dyIn(x,z,2.2)||hyp(x-BT.x,z-BT.z)<bLen(kb())*.5+3.2||hyp(x-bp.x,z-bp.z)<3.4)continue;q.set(x,1,z).project(cam);if(i<30){if(q.z>1||abs(q.x)>.6)continue;const bx=NG.w.set(BT.x,1.5,BT.z).project(cam).x;if(abs(q.x-bx)<.24||q.x>.42&&FS.s=='idle')continue}let d=9;PE.forEach(o=>{if(o.g)d=min(d,hyp(o.g.position.x-x,o.g.position.z-z))});if(d<4.5)continue;ok=1;NG.x=x;NG.z=z}
  if(ok){if(!NG.m){NG.m=fishMesh(DY.fish[9]);NG.m.scale.setScalar(1.8);sc.add(NG.m)}NG.on=1;NG.a=0;NG.s=0;NG.f=atan2(P.x-NG.x,P.z-NG.z)}}
 if(!NG.on)return;const m=NG.m,a=NG.a+=dt,sm=k=>{k=cl(k);return k*k*(3-2*k)},A=1.4,B=4.0,C=6.0;m.visible=true;const u=sm(a/A);
 const hd=atan2(P.x-NG.x,P.z-NG.z);NG.f+=S(hd-NG.f)*min(1,dt*3);const c=cl((a-B)/(C-B)),e=c*c*(3-2*c);
 // nyelam: badan rebah ke depan, kepala masuk, ekor ngibas di atas air
 const y=mix(-4.6,-.35+S(t*2)*.08,u)+S(min(1,c*1.4)*PI)**2*.9-e*3.9,l=e*4.4;m.position.set(NG.x+S(NG.f)*l,y,NG.z+K(NG.f)*l);m.rotation.set(S(t*1.6)*.05*(1-c),NG.f-PI/2+S(t*1.1)*.10*(1-c),mix(-.25,.02,u)-sm(c*1.15)*2.5,'YXZ');
 const jr=hyp(P.x-NG.x,P.z-NG.z),vol=cl(1.25-jr/22,.25,1);
 if(NG.s<1&&a>.38){NG.s=1;bunyi('plung',{g:.5*vol});bunyi('cipak',{g:.5*vol,dl:.05,r:.92});for(let i=0;i<3;i++)ring(NG.x,NG.z,1.5+i*1.2,i?'#bffff4':'#ffffff',1+i*.3);puff(NG.x,.2,NG.z,'#ffffff',12,3.2,.6,.8,9)}
 if(NG.s<2&&a>1.3){NG.s=2;if(sv.sfx)[7,12].forEach((q,i)=>bunyi('steel',{g:.13*vol,i:4,r:2**(q/12),dl:i*.13}))}
 if(a>.5&&a<B&&(NG.r=(NG.r||0)-dt)<0){NG.r=.75;ring(NG.x,NG.z,1.9,'#dffcff',1.1)}
 if(NG.s<3&&c>.34){NG.s=3;const x=NG.x+S(NG.f)*2.6,z=NG.z+K(NG.f)*2.6;bunyi('byur',{g:.42*vol,r:1.12});if(st.fx)ciprat(x,z,.55);puff(x,.2,z,'#ffffff',12,4.5,.5,1,11);for(let i=0;i<3;i++)ring(x,z,1.8+i*1.4,i?'#bffff4':'#ffffff',1+i*.3)}
 if(a>C+.2){m.visible=false;NG.on=0}}
function dyStep(dt,t){const[cx,cz]=dyC(),d=hyp(cam.position.x-cx,cam.position.z-cz),J=dyJ(),near=d<230;dyNongol(dt,t,J);if(near&&!DV.g)dyBuat();const g=DV.g;if(g){g.visible=near&&!isRuang();if(g.visible){g.position.set(cx,0,cz);DV.k=mix(DV.k??J.on,J.on,min(1,dt*1.5));dyW.uniforms.k.value=dyL.uniforms.k.value=DV.k;const n=DV.n;const u=cl(1-(d-26)/50),v=(DYH+5)*u*u*(3-2*u),l=max(d,.5),nx=(cx-cam.position.x)/l,nz=(cz-cam.position.z)/l;DV.nx=mix(DV.nx??nx,nx,min(1,dt*3));DV.nz=mix(DV.nz??nz,nz,min(1,dt*3));n.position.set(DV.nx*v,cineOn?-60:mix(8.4,1.7,u)+S(t*.9)*.3,DV.nz*v);n.rotation.y=atan2(cam.position.x-cx-n.position.x,cam.position.z-cz-n.position.z);n.scale.setScalar(mix(1.75*cl(d/60,1,2.1),1.25,u));DV.d.forEach(m=>m.visible=DV.k>.02);DV.l.visible=DV.k>.02;
  DV.ti.forEach((m,i)=>{m.position.y=S(t*1.2+i*1.7)*.14-.05;m.rotation.set(S(t*.9+i)*.05,i,S(t*1.1+i*2)*.05)});const V=DV.V;DV.N.forEach(([x,z],i)=>{V.position.set(x,.08+S(t*1.6+x*.35+z*.3)*.1,z);V.rotation.set(0,i,S(t*1.6+i)*.12);V.updateMatrix();DV.ap.setMatrixAt(i,V.matrix)});DV.ap.instanceMatrix.needsUpdate=true;
  if(J.on&&d<70&&st.fx){if(rand()<.35)puff(cx+(rand()*2-1)*DYH,.2,cz+(rand()*2-1)*DYH,rand()<.5?'#8ffff0':'#ffc9a8',1,.6,.55,2,-.9);if(rand()<dt*.6&&!cineOn){const x=cx+(rand()*2-1)*DYH*.9,z=cz+(rand()*2-1)*DYH*.9;if(hyp(x-BT.x,z-BT.z)>7){ring(x,z,2.2,'#bffff4',1);semprot(x,.05,z,9,3.4,0,.3)}}}}}
 // pengumuman buka / tutup, tulisan sisa waktu
 if((DV.h-=dt)<0){DV.h=.5;if(mode=='play'){if(DV.on!==J.on){if(J.on){snd('ev');banner('Event mulai: Pemburu Putri Duyung','#9dfff0')}else if(DV.on===1)toast('Event Putri Duyung selesai'+(J.off?'':', buka lagi '+tm(J.s)),3);DV.on=J.on;ui()}const q=P.sail&&dyIn()?1:0;if(q!=DV.q){DV.q=q;if(q){const lw=P.ap&&navT!=null&&navT!=EVT;if(!lw){P.ap=0;if(navT==EVT)navT=null}DV.v=BT.v;if(!J.on&&!lw)toast(J.off?'Event lagi ditutup admin':'Event belum buka, mulai '+tm(J.s)+' lagi',3)}ui()}if(P.sail&&sv.auto&&FS.s=='idle'&&!dyF())setAuto(false)}hudDy(J)}}
const dyT=J=>J.off?'ditutup':(J.on?'sisa ':'mulai ')+tm(J.s);
function hudDy(J=dyJ()){const b=$('#dyb');b.classList.toggle('off',!J.on);b.classList.toggle('on',P.sail&&dyIn()?true:false);const s=(J.on?'Putri Duyung ':'Event ')+dyT(J);if($('#dybt').textContent!=s)$('#dybt').textContent=s;const e=$('#dyl');if(e){e.textContent=J.off?'':tm(J.s);const o=$('#dyo');if(o.dataset.on!=J.on+(J.off?'x':''))draw()}}
// berangkat: VIP langsung nongol di pinggir kotak, yang lain dianter perahu
function dyGo(){if(P.sail&&dyIn())return toast('Kamu sudah di lokasi event');if(!lvB(MINL.perahu))return kurang('Naik perahu',MINL.perahu);if(FS.s!='idle')return;if(!sv.vip){if(P.np)return toast('Kamu lagi numpang, temen kamu yang nyetir',2.5);if(P.sail){navT=EVT;P.ap=1;ui();return toast('Menuju event',2)}navT=EVT;P.goT='boat';P.go=.01;return toast('Menuju perahu. Tujuan: event Putri Duyung',2.4)}
 setAuto(false);P.go=P.ap=0;navT=null;unhold(1);clearFish();if(IS!=1)buildIsland(1);P.np=0;P.sail=1;joy=null;P.lk=0;oy=0;const[cx,cz]=dyC(),L=bLen(sv.boat);BT.x=cx-5;BT.z=cz+DYH-3-L;BT.f=PI;BT.v=0;DV.q=0;P.x=BT.x-S(BT.f)*stand();P.z=BT.z-K(BT.f)*stand();P.f=P.rf=camY=BT.f;setS('idle');camGoal(1);envStep(0,T,1);snd('warp');for(let k=0;k<4;k++)puff(P.x,1+k,P.z,sv.vc,16,5,1.4,1,-1);const f=$('#flash');f.classList.remove('on');void f.offsetWidth;f.classList.add('on');ui()}
function dyBuka(){if(!AD.own)return;AF.t='d';open('adm')}
function drawDy(b){const J=dyJ(),q=DY,n=q.fish.filter(f=>sv.alb[f.id]).length,sw=ISP!=ISV,di=P.sail&&dyIn();return`<div class="pf" style="background-image:url(${fotoP(ISP)}),linear-gradient(#2f9fe6,#1277b5)"><img class="${sw?'gt':''}" src="${fotoP(EVT)}" alt="Kotak event di tengah laut"></div>
<div class="pi dy ${sw?'gt':''}"><p class="pk" id="dyo" data-on="${J.on}${J.off?'x':''}">${ic('duyung')}${J.on?'Event buka, sisa':J.off?'Event lagi ditutup admin':'Event tutup, mulai'} <b id="dyl">${J.off?'':tm(J.s)}</b></p><h2>Pemburu Putri Duyung</h2><p class="pd">${q.x}. Mancing dari atas perahu, rahasianya Putri Duyung.</p>
<dl><div><dt>Harga ikan</dt><dd>x${q.m}</dd></div><div><dt>Koleksi</dt><dd>${n}<small>/${q.fish.length}</small></dd></div></dl>${ikBar(q.fish)}
<div class="dyt"><button class="yl" data-p="${EVT}" ${di?'disabled':''}>${di?'Lagi di sini':!lvB(MINL.perahu)?ic('lock')+'Level '+MINL.perahu:ic(sv.vip?'warp':'boat')+(sv.vip?'Teleport':'Berlayar')}</button>${AD.own?'<button class="dy2" data-dyb="1">Atur event</button>':''}</div>${J.on||J.off?'':'<p class="pn">Muncul sejam sekali, buka 20 menit.</p>'}</div>`}

// ===== adegan Putri Duyung: lebih megah dari Secret biasa. Satu lompatan melengkung, hening, naik pelan dari air, tirai aurora, air mancur, mutiara, lalu dadah ke kamera =====
const hadapKam=m=>atan2(cam.position.x-m.position.x,cam.position.z-m.position.z)-PI/2;
// ----- lentur: buntut, badan, rambut telat ngikutin gerakan lalu mengayun balik (pegas). Nilainya dibaca shader DYSH -----
const LTR={m:null,p:V3(),q:new T3.Quaternion(),x:[0,0,0,0,0],v:[0,0,0,0,0],a:V3(),b:V3(),c:new T3.Quaternion(),d:new T3.Quaternion()};
function lentur(m,dt){const u=FXU.ln.value,h=FXU.hd.value;if(!m||dt<=0)return;const L=LTR,s=m.scale.x||1;
 if(L.m!=m||L.p.distanceTo(m.position)>2.2*s){L.m=m;L.p.copy(m.position);L.q.copy(m.quaternion)}
 L.c.copy(m.quaternion).invert();const v=L.a.copy(m.position).sub(L.p).divideScalar(dt*s).applyQuaternion(L.c);
 L.d.copy(L.c).multiply(L.q).invert();if(L.d.w<0)L.d.set(-L.d.x,-L.d.y,-L.d.z,-L.d.w);const w=2/dt,wx=L.d.x*w,wy=L.d.y*w,wz=L.d.z*w; // putaran badan, dilihat dari badannya sendiri
 const g=L.b.set(0,-1,0).applyQuaternion(L.c);
 const to=[cl(-wz*.85-v.x*.12,-1.35,1.35),cl(-wx*.85+v.z*.12,-1.1,1.1),g.x*.62-v.x*.13,(g.y+1)*.45-v.y*.07,g.z*.62-v.z*.13-wy*.22],n=max(1,Math.ceil(dt/.012)),d=dt/n;
 for(let k=0;k<n;k++)for(let i=0;i<5;i++){const W=i<2?6.2:5.0,z=i<2?.42:.36;L.v[i]+=((to[i]-L.x[i])*W*W-2*z*W*L.v[i])*d;L.x[i]+=L.v[i]*d}
 u.x=cl(L.x[0],-1.7,1.7);u.y=cl(L.x[1],-1.4,1.4);u.z=1+min(.45,hyp(v.x,v.y,v.z)*.10);h.set(L.x[2],L.x[3],L.x[4]).clampLength(0,.95);L.p.copy(m.position);L.q.copy(m.quaternion)}
const dyLentur=dt=>{const f=fish&&fish.visible&&FS.q&&FS.q.f.sh=='duyung'?fish:HD.id&&HD.m&&HD.m.dy?HD.m:NG.m&&NG.m.visible?NG.m:null;lentur(f,dt)};
const dySamping=(v,x,y,z,t,sc)=>{const f=P.f;const l=2.05+S(t*.95)*.16;v.set(x+K(f)*l+S(f)*.25,y+1.55*sc-.05+S(t*1.3)*.1,z-S(f)*l+K(f)*.25)},DC={g:null,s:0,n:0},DCC=['#7ff5e6','#ffb0cf','#ffe08a','#a9b8ff'];
const dyArp=(a,g=.3,j=.11)=>{if(sv.sfx)a.forEach((n,i)=>bunyi('steel',{g,i:4,r:2**(n/12),dl:i*j}))};
function dyCineMulai(){DC.s=0;DC.n=0;DC.a=DC.b=0;if(DC.g){DC.g.visible=true;return}const g=DC.g=new T3.Group();sc.add(g);
 // tirai aurora melingkar di belakang
 DC.tm=new T3.ShaderMaterial({transparent:true,depthWrite:false,side:T3.DoubleSide,fog:false,blending:T3.AdditiveBlending,uniforms:{uT:FXU.t,k:{value:0}},vertexShader:'uniform float uT;varying vec2 u;void main(){u=uv;vec3 p=position;float a=uv.x*18.85;p.xz*=1.+.10*sin(a*1.3+uT*.9)+.05*sin(a*3.1-uT*1.4);p.y+=.6*sin(a+uT*.7);gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.);}',fragmentShader:'uniform float uT,k;varying vec2 u;void main(){float a=u.x*6.2832,r=.55+.45*sin(a*23.+sin(a*7.+uT)*2.+uT*1.2),s=.6+.4*sin(a*61.-uT*2.),v=smoothstep(0.,.10,u.y)*pow(1.-u.y,1.5),h=sin(a*2.+uT*.35)*.5+.5;vec3 c=mix(vec3(.10,.95,.80),vec3(1.,.42,.70),smoothstep(.3,.95,h));c=mix(c,vec3(.45,.50,1.),smoothstep(.45,1.,u.y)*.8);gl_FragColor=vec4(c*(.35+.65*r*s),v*k*.62);\n#include <encodings_fragment>\n}'});
 DC.t=new T3.Mesh(new T3.CylinderGeometry(13,12,13,96,1,true).translate(0,6,0),DC.tm);DC.t.frustumCulled=false;DC.t.renderOrder=1;g.add(DC.t);
 // cincin riak bercahaya di permukaan
 DC.rm=new T3.ShaderMaterial({transparent:true,depthWrite:false,fog:false,blending:T3.AdditiveBlending,uniforms:{uT:FXU.t,k:{value:0}},vertexShader:'varying vec2 u;void main(){u=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'uniform float uT,k;varying vec2 u;void main(){float r=length(u),a=atan(u.y,u.x),w=pow(.5+.5*sin(r*34.-uT*5.+a*2.+sin(a*5.+uT)*.8),6.),p=pow(.5+.5*cos(a*8.+uT*.8),10.)*smoothstep(.25,.4,r)*smoothstep(.75,.5,r),e=exp(-pow((r-.42)/.012,2.))+exp(-pow((r-.80)/.010,2.));vec3 c=mix(vec3(.25,1.,.85),vec3(1.,.72,.45),.5+.5*sin(a*2.+uT));gl_FragColor=vec4(c,(w*.35+p*.45+e*.8+.25*smoothstep(.5,0.,r))*smoothstep(1.,.82,r)*k);\n#include <encodings_fragment>\n}'});
 DC.r=new T3.Mesh(new T3.PlaneGeometry(1,1).rotateX(-PI/2),DC.rm);DC.r.position.y=.2;DC.r.renderOrder=2;g.add(DC.r);
 // mutiara melayang
 const pm=new T3.MeshStandardMaterial({color:'#c99bb8',roughness:.2,metalness:.35,envMapIntensity:.75,emissive:'#7a3f78',emissiveIntensity:.25,fog:false});DC.p=new T3.InstancedMesh(new T3.SphereGeometry(1,14,10),pm,54);DC.p.frustumCulled=false;g.add(DC.p);DC.o=new T3.Object3D();
 // ikan kecil ikut loncat
 DC.f=[0,1,2,3,4,5].map(i=>{const m=fishMesh(DY.fish[i%4]);m.scale.setScalar(.34);m.visible=false;g.add(m);return m});}
function dyCineBeres(){if(DC.g)DC.g.visible=false;}
const DJ=[[0,.66,13.4,2.4,1.7,0],[1.5,.50,12.7,2.1,2.0,0],[2.9,.35,11.9,2.1,1.7,0],[4.4,.20,10.4,2.3,1.75,.05],[5.9,.07,8.0,3.0,2.7,.38],[7.7,-.03,5.1,4.15,3.92,.72],[9.3,.05,5.5,4.1,3.85,.78],[11.4,.14,9.5,3.0,2.6,1.25],[13.6,.17,10.3,2.85,2.5,1.3]]; // waktu, sudut, jarak, tinggi, tinggi yang dilihat, geser
function dyCine(dt,t){const T=FS.t,Z=FS.zq,A=2.9,B=3.0,g=DC.g,face=P.f+PI+.5,calm_=still(),e3=k=>1-(1-cl(k))**3,sm=k=>{k=cl(k);return k*k*(3-2*k)},n1=T-A,n2=T-A-B;
 beam.visible=false;rays.visible=false;g.position.set(CN.x,0,CN.z);g.scale.setScalar(Z);const up=cl(T/A),buka=sm(n1/2.6),Lx=S(face+PI/2),Lz=K(face+PI/2);
 pil.visible=pool.visible=true;halo.visible=n1>0;{const l=hyp(cp.x-CN.x,cp.z-CN.z)||1;pil.position.set(CN.x-(cp.x-CN.x)/l*3*Z,0,CN.z-(cp.z-CN.z)/l*3*Z)}pil.rotation.y=atan2(cp.x-CN.x,cp.z-CN.z);pil.scale.set((1+up*4+buka*3+S(t*6)*.2)*Z,28*Z,1);pil.material.color.set(n1>0?'#ffc9de':'#7ff5e6');pil.material.opacity=n1<0?up*.7:.42-.20*sm((n1-.4)/2)+S(t*4)*.03;pool.position.set(CN.x,.14,CN.z);pool.scale.setScalar((4+up*9)*Z);pool.material.opacity=.3+up*.35-.25*buka;
 DC.tm.uniforms.k.value=sm((T-A*.55)/2);DC.rm.uniforms.k.value=sm(T/1.6)*(1-.45*sm(n2/1.5));DC.r.scale.setScalar(4+up*8+buka*5);DC.r.rotation.y=t*.12;
 // mutiara: naik muter waktu pusaran, lalu jadi cincin pelan di sekelilingnya
 for(let i=0;i<54;i++){const u=i/54,a=i*2.399+t*.16*(i%2?1:.8),r0=(4.4-2.6*up)*(.7+.5*(i%3)/2),r1=1.9+1.3*((i*7)%11)/11,y0=((u*3+t*.16)%1)*(1+up*1.6)-.1,y1=.5+4.4*((i*5)%13)/13+S(t*.9+i)*.25,r=mix(r0,r1,buka),s=(.03+.04*((i*3)%5)/4)*sm((T-.2-u*.9)/.6)*(1-buka*sm((S(a)*S(face)+K(a)*K(face)-.35)/.4));DC.o.position.set(S(a)*r,mix(y0,y1,buka),K(a)*r);DC.o.scale.setScalar(max(.0001,s));DC.o.updateMatrix();DC.p.setMatrixAt(i,DC.o.matrix)}DC.p.instanceMatrix.needsUpdate=true;
 // ikan kecil loncat bergantian
 DC.f.forEach((m,i)=>{const q=((T-A-.4-i*.27)/1.25)%2.6;m.visible=n2>-.6&&q<1&&q>0;if(!m.visible){m.q=0;return}const a=face+PI+(i-2.5)*.5,r=4.2+(i%2)*.8,w=(q-.5)*1.15,x=S(a)*r+K(a)*w*2.1,z=K(a)*r-S(a)*w*2.1,y=S(q*PI)*1.75-.15;m.position.set(x,y,z);m.rotation.set(0,a,(.5-q)*2.1,'YXZ');if(!m.q){m.q=1;ring(CN.x+x*Z,CN.z+z*Z,1.2*Z,'#bffff4',.7)}});
 // kamera bagian 1 dan 2 satu gerakan panjang, nggak ada loncatan sudut
 const J=jalur(DJ,T),aw=face+J[0],rw=(J[1]+(vw/vh<1.7?J[4]:0))*Z,yh=(2.25+S(t*1.25)*.14)*Z;
 shake=0;cp.set(CN.x+S(aw)*rw,J[2]*Z,CN.z+K(aw)*rw);{const o=J[4]*Z;cl2.set(CN.x-K(aw)*o,J[3]*Z,CN.z+S(aw)*o)}
 if(n1<0){ // 1. sekali lompat melengkung: hidung duluan keluar, hidung duluan masuk
  const k=cl((T-.75)/2.15),h=4*k*(1-k),x=(k-.5)*8.4,y=-3.3+6.9*h,th=PI/2-atan2(6.9*4*(1-2*k),8.4);fish.position.set(CN.x+Lx*x*Z,y*Z,CN.z+Lz*x*Z);fish.rotation.set(S(k*PI)*-.22,face,-th,'YXZ');fish.visible=T>.7&&k<.985;
  const cip=(s,b)=>{const px=CN.x+Lx*s*Z,pz=CN.z+Lz*s*Z;snd('splash');for(let i=0;i<3;i++)ring(px,pz,(2.4+i*1.9)*Z,DCC[i],1.1+i*.3);puff(px,.25,pz,'#ffffff',b?34:46,8*sqrt(Z),.8*Z**.7,1.3,12);puff(px,.5,pz,'#bffff4',14,6*sqrt(Z),.5*Z**.7,1.5,9);if(st.fx)ciprat(px,pz,1.5*Z);buzz(40);};
  if(!DC.a&&k>.16){DC.a=1;cip(-3.1,0);dyArp([0,7,12,16],.22,.2)}if(!DC.b&&k>.87){DC.b=1;cip(3.4,1)}
  if(k>.15&&k<.9){for(let i=0;i<2;i++)puff(fish.position.x+(rand()-.5)*1.6*Z,fish.position.y+(rand()-.5)*1.2*Z,fish.position.z+(rand()-.5)*.8*Z,i?'#dff8ff':DCC[floor(rand()*4)],1,.5,.5,1.1,5)}
  return}
 fish.visible=n1>.12;
 // mahkota air mancur melingkar
 if(st.fx&&(DC.n-=dt)<0){DC.n=.07;const w=sm(n1/2)*.5;for(let i=0;i<8;i++){if(rand()>w)continue;const a=i/8*2*PI+t*.35;semprot(CN.x+S(a)*4.1*Z,.05,CN.z+K(a)*4.1*Z,2,(4.6+S(t*2+i*PI/2)*1.2)*sqrt(Z),0,.12)}}
 if(rand()<.55){const b=2.2+rand()*3,c=(rand()-.5)*9;puff(CN.x+(-S(face)*b+K(face)*c)*Z,(.4+rand()*4)*Z,CN.z+(-K(face)*b-S(face)*c)*Z,DCC[floor(rand()*4)],1,.35,.42,1.8,-.5)}
 // 2 dan 3 satu gerakan: naik pelan dari dalam air, muka terangkat, lalu ngambang dan dadah
 const nu=hls((n1+.45)/3.6),sw=S(max(0,n2)*.55)*.20*sm(n2/2),ay=S(t*.95)*.26*nu*Z,cd=K(t*.95)*.10*nu;fish.position.set(CN.x+Lx*ay,mix(-4.2*Z,yh,nu),CN.z+Lz*ay);fish.rotation.set(S(t*.9)*.03*nu-cd,face-PI/2+.16+S(t*.8)*.07*nu+sw*.6-.28*(1-nu),-.42*(1-hls((n1-.5)/2.6))+S(t*1.25+.6)*.03*nu,'YXZ');
 if(n2<0){ // 2. hening sebentar, cahaya di bawah air, lalu dia naik pelan sambil ngangkat muka
  const k=cl(n1/B),y=fish.position.y/Z;
  if(DC.s<1){DC.s=1;dyArp([0,4,7,12,16,19,24],.24,.3)}if(!FS.bst&&k>.30){FS.bst=1;snd('muncul');for(let i=0;i<4;i++)ring(CN.x,CN.z,(2+i*2)*Z,DCC[i],1.4+i*.35);puff(CN.x,.2,CN.z,'#eaffff',26,4*sqrt(Z),.6*Z**.7,1.2,9)}
  if(k>.30&&rand()<.8){const q=rand()*7;puff(CN.x+S(q)*.9*Z,(.2+rand()*max(.2,y+1.4))*Z,CN.z+K(q)*.9*Z,'#dff8ff',1,.5,.5,1,8)}if((FS.rg=(FS.rg||0)-dt)<0&&k<.95){FS.rg=.5;ring(CN.x,CN.z,(2.4+k*2.5)*Z,DCC[floor(rand()*3)],1.2)}}
 else{ // 3. menghadap kamera, dadah: mendekat ke muka, lalu mundur biar kelihatan semua
  if(DC.s<2){DC.s=2;dyArp([12,16,19,24,28],.26,.13)}if(n2>.9&&!FS.ti){FS.ti=1;$('#cineT').classList.add('on')}
  if(n2>.9){const w=FS.q.w,e=e3((n2-.9)/1.4);$('#cwt').textContent=e<1?ton(w*e):ton(w).replace(/,0+ ton/,' ton');if(n2>2.5&&!FS.ms&&isMT(FS.q.f,w)){FS.ms=1;$('#cmt').classList.add('on');buzz([60,40,160])}}}
 // geser pandangan dikit: dia di kanan tengah, tulisan di kiri
 pw.copy(cp).sub(fish.position).normalize();halo.position.copy(fish.position).addScaledVector(pw,-2.2*Z);halo.position.y+=.9*Z;halo.scale.setScalar((8+S(t*3)*.4)*Z);halo.material.color.set('#ffb9d6');halo.material.opacity=.30*sm((n1-1.3)/1.6);
 if(n2>7.2)cineTutup()}
