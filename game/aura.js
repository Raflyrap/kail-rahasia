// ===== aura Joran Rahasia: energi yang ngalir ngikutin badan. Tiga lapis: selubung nempel badan, lidah aura, pita yang mengejar =====
// awan acak yang nyambung di tepinya, dipakai semua aura (lebih ringan di HP daripada ngitung acak per titik)
const auN=(()=>{const n=128,d=new Uint8Array(n*n*4);for(let c=0;c<4;c++){const f=new Float32Array(n*n);let A=0;for(let o=0;o<3;o++){const g=4<<o,q=[...Array(g*g)].map(()=>Math.random()),a=.55**o;A+=a;for(let y=0;y<n;y++)for(let x=0;x<n;x++){const u=x/n*g,v=y/n*g,i=u|0,j=v|0,s=t=>t*t*t*(t*(t*6-15)+10),p=s(u-i),r=s(v-j),h=(X,Y)=>q[(Y%g)*g+X%g];f[y*n+x]+=a*((h(i,j)*(1-p)+h(i+1,j)*p)*(1-r)+(h(i,j+1)*(1-p)+h(i+1,j+1)*p)*r)}}for(let i=0;i<n*n;i++)d[i*4+c]=255*cl((f[i]/A-.5)*1.7+.5)}const t=new T3.DataTexture(d,n,n,T3.RGBAFormat);t.wrapS=t.wrapT=T3.RepeatWrapping;t.magFilter=T3.LinearFilter;t.minFilter=T3.LinearMipmapLinearFilter;t.generateMipmaps=true;t.needsUpdate=true;return t})();
const auBl={transparent:true,depthWrite:false,blending:T3.CustomBlending,blendSrc:T3.OneFactor,blendDst:T3.OneMinusSrcAlphaFactor};
// warna: tepi biru tua, tengah biru nyala, inti putih kebiruan
const auW=`vec3 auW(float h){return mix(mix(vec3(.02,.16,.95),vec3(.10,.55,1.),smoothstep(0.,.5,h)),vec3(.86,.98,1.),smoothstep(.5,1.,h));}`;
// ---- lidah aura: papan yang ngadep kamera, tapi tiap tingginya ketinggalan beda-beda waktu badan gerak (uL)
const laG=new T3.PlaneGeometry(1,1,6,16),LA=6,
laV=`uniform vec3 uL[${LA}];uniform vec2 uS;uniform float uT,uD;varying vec2 vP;varying float vG;void main(){vP=vec2(uv.x*2.-1.,uv.y);float k=uv.y*float(${LA-1}),f=fract(k);int i=int(min(k,float(${LA-2})));if(i==${LA-2})f=k-float(${LA-2});vec3 a=uL[0],b=uL[1];for(int j=0;j<${LA-1};j++)if(j==i){a=uL[j];b=uL[j+1];}f=f*f*(3.-2.*f);vec3 o=mix(a,b,f);
vec4 c=modelMatrix*vec4(0.,0.,0.,1.);vec3 r=normalize(vec3(viewMatrix[0][0],viewMatrix[1][0],viewMatrix[2][0])),z=vec3(viewMatrix[0][2],viewMatrix[1][2],viewMatrix[2][2]);float s=sin(uT*1.7-uv.y*4.2+uD)*.10+sin(uT*2.9-uv.y*7.+uD*2.)*.05;vec3 w=c.xyz+o+r*(vP.x*uS.x+s*uv.y*uv.y*uS.y*.30)+vec3(0.,uv.y*uS.y,0.)-z*uv.y*.05;vG=length(o);gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}`,
laF=`uniform sampler2D uN;uniform float uT,uF,uK,uP,uD,uB;varying vec2 vP;varying float vG;${auW}
void main(){float y=vP.y,t=uF*.34;vec2 q=vec2(vP.x*.42+uD,y*.62);
vec2 w=texture2D(uN,q*.8+vec2(uF*.03,-t*.55)).rg-.5;w+=.5*(texture2D(uN,q*1.7+vec2(-uF*.05,-t*.9)).ba-.5);
vec2 u=q+w*vec2(.30,.16)*(.35+y);float n=texture2D(uN,u*vec2(1.25,.75)+vec2(0.,-t)).r,m=texture2D(uN,u*vec2(2.5,1.1)+vec2(.4,-t*1.55)).g;
float bw=mix(mix(.36,.47,smoothstep(0.,.35,y)),.40,smoothstep(.35,.62,y));bw*=1.-smoothstep(.58,1.02,y)*.82;bw=mix(.40,bw,uB);
float x=abs(vP.x+w.x*(.25+.75*y)*.8)/bw,l=(n*.62+m*.38);
float e=1.-smoothstep(.35,1.55+.9*(l-.5),x+(l-.5)*-1.5*smoothstep(.0,.5,y)),d=smoothstep(y*1.05-.55,y*1.05+.14,l)*smoothstep(0.,.10,y);
float s=pow(.5-.5*cos(6.2832*(l*1.9+.1)),2.6),h=e*d;h*=h*.4+.6;float a=clamp(h*(.60+.22*uP)+s*h*.42,0.,1.)*uK*(1.-smoothstep(.80,1.,abs(vP.x)))*(1.-smoothstep(.9,1.,y));
if(a<.004)discard;gl_FragColor=vec4(auW(clamp(h*.56+pow(s,2.)*h*.38+.05*uP,0.,.84)*(.45+.55*uK))*a*1.15,a*.88);}`;
function laBuat(w,h,b,D){const m=new T3.Mesh(laG,new T3.ShaderMaterial({...auBl,side:T3.DoubleSide,uniforms:{uT:FXU.t,uF:{value:D*20},uN:{value:auN},uK:{value:0},uP:{value:0},uD:{value:D},uB:{value:b},uS:{value:new T3.Vector2(w,h)},uL:{value:[...Array(LA)].map(()=>V3())}},vertexShader:laV,fragmentShader:laF}));m.frustumCulled=false;m.visible=false;m.renderOrder=1;return m}
// ---- selubung yang nempel badan: model yang sama digembungin, tepinya bergolak
const seV=`uniform float uF,uI;varying float vF,vY;varying vec2 vU;
#include <common>
#include <skinning_pars_vertex>
uniform sampler2D uN;void main(){
#include <beginnormal_vertex>
#include <skinbase_vertex>
#include <skinnormal_vertex>
#include <begin_vertex>
#include <skinning_vertex>
vec4 w=modelMatrix*vec4(transformed,1.);vec3 n=normalize(mat3(modelMatrix)*objectNormal);float s=sin(w.y*5.-uF*4.+w.x*3.)*.5+sin(w.y*9.-uF*6.3+w.z*5.)*.3;w.xyz+=n*uI*(1.+.35*s);w.y+=uI*.55*max(0.,n.y+.4)*(1.+.5*s);vec4 v=viewMatrix*w;vF=abs(dot(normalize(mat3(viewMatrix)*n),normalize(-v.xyz)));vY=w.y;vU=vec2(atan(n.x,n.z)*.32,w.y*.22);gl_Position=projectionMatrix*v;}`,
seF=`uniform sampler2D uN;uniform float uF,uK,uP;varying float vF,vY;varying vec2 vU;${auW}void main(){float n=texture2D(uN,vU+vec2(0.,-uF*.38)).r,m=texture2D(uN,vU*2.1+vec2(.3,-uF*.66)+n*.2).g,g=smoothstep(.02,.75,vF),a=g*(.55+.75*(n*.5+m*.5))*uK*(.75+.35*uP);a=min(a,.92);gl_FragColor=vec4(auW(clamp(g*.62+m*.35,0.,1.))*a*1.1,a*.75);}`;
function seBuat(rig){const m=new T3.SkinnedMesh(rig.m.geometry,new T3.ShaderMaterial({...auBl,skinning:true,side:T3.BackSide,uniforms:{uF:{value:0},uN:{value:auN},uK:{value:0},uP:{value:0},uI:{value:.085}},vertexShader:seV,fragmentShader:seF}));m.frustumCulled=false;m.visible=false;m.renderOrder=1;m.bindMode='attached';m.bind(rig.m.skeleton,rig.m.bindMatrix);rig.m.add(m);m.rg=rig;return m}
// ---- riwayat posisi: dasar semua kelenturan. Titik yang lebih jauh = posisi badan beberapa saat lalu
const RWN=40;class Riwayat{constructor(){this.p=[...Array(RWN)].map(()=>V3());this.t=0;this.i=0;this.n=0;this.o=V3()}
 isi(p,dt){if(!Number.isFinite(p.x+p.y+p.z))return;if(!this.n||this.o.distanceTo(p)>5){for(const q of this.p)q.copy(p);this.n=1}this.o.copy(p);this.t+=dt;while(this.t>.02){this.t-=.02;this.i=(this.i+1)%RWN;this.p[this.i].copy(p)}}
 di(s,o){const k=min(RWN-2,max(0,s/.02+this.t/.02)),j=floor(k),f=k-j,a=this.p[(this.i-j+RWN*2)%RWN],b=this.p[(this.i-j-1+RWN*2)%RWN];return o.copy(a).lerp(b,f)}}
// jam aliran: selalu maju, tenaga cuma bikin lebih kenceng, nggak pernah ngerem apalagi mundur
const alir=(u,dt,P)=>{u.uF.value+=max(0,dt)*(1+.9*max(0,P))};const _la=V3();function laJalan(m,R,p,on,dt,P=0,g=.075){const u=m.material.uniforms;u.uK.value=mix(u.uK.value,+on,1-Math.exp(-dt*(on?3:7)));u.uP.value=mix(u.uP.value,P,1-Math.exp(-dt*3.5));alir(u,dt,u.uP.value);m.visible=u.uK.value>.01;if(!m.visible)return;for(let i=1;i<LA;i++){R.di(i*g,_la).sub(R.o);const l=_la.length(),x=1.7;if(l>x)_la.multiplyScalar(x*(1+Math.log(l/x)*.25)/l);u.uL.value[i].lerp(_la,1-Math.exp(-dt*16))}}
// ---- pita energi: melilit badan sambil naik, ekornya ngikut jejak badan jadi melengkung sendiri
const PTN=26,ptF=`uniform sampler2D uN;uniform float uF,uK,uG,uC;varying float vK,vS;${auW}void main(){float n=texture2D(uN,vec2(vK*.8-uF*.40+uC,vS*.16+uC)).r,m=texture2D(uN,vec2(vK*1.7-uF*.7,vS*.3+uC*2.)).g,d=abs(vS+(n-.5)*.9*vK),t=smoothstep(0.,.42,vK)*pow(1.-vK,1.15)*1.5,h=exp(-d*d*7.)*.8+exp(-d*d*60.)*.45;h*=.45+.95*m;float a=min(1.,h)*min(1.,t)*uK*(1.-smoothstep(.75,1.,abs(vS)));gl_FragColor=vec4(auW(clamp(h*t*.82,0.,.92))*a*1.12,a*.7);}`;
function ptBuat(i,w=.24){const m=slBuat(PTN,w*.55,w,1);m.material.fragmentShader=ptF;m.material.uniforms.uN={value:auN};m.material.uniforms.uC.value=i*.37;m.i=i;m.ph=i*2.4;return m}
function ptJalan(m,R,on,dt,t,P,n){const u=m.material.uniforms;u.uK.value=mix(u.uK.value,+on,1-Math.exp(-dt*(on?2.5:6)));m.visible=u.uK.value>.01;m.pp=mix(m.pp||0,P,1-Math.exp(-dt*3));P=m.pp;alir(u,dt,P);m.ph+=dt*(1.7+1.5*P+m.i*.12);if(!m.visible)return;for(let k=0;k<PTN;k++){const s=k*.026,a=m.ph-s*(3.6+P),y=1.55+1.25*S(m.ph*.41+m.i*2.1-s*1.5)+.12*S(t*2.3-k*.35),r=(.74+.16*S(m.ph*.7+m.i-s*2.2))*(1-.10*P)*(1+k*.012);R.di(s,m.q[k]);m.q[k].x+=K(a)*r;m.q[k].z+=S(a)*r;m.q[k].y+=y}slIsi(m)}
// ---- kolam cahaya di kaki
const klF=`uniform sampler2D uN;uniform float uT,uK;varying vec2 vU;${auW}void main(){float d=length(vU),q=atan(vU.y,vU.x);vec2 r=vU*.5;float n=texture2D(uN,r+vec2(uT*.05,-uT*.04)).r,m=texture2D(uN,r*1.7-vec2(uT*.07,uT*.03)+n*.25).g,s=pow(1.-abs(2.*m-1.),3.),g=exp(-d*d*4.)*(.26+.34*n)+s*exp(-d*d*2.6)*.32;g*=(1.-smoothstep(.75,1.,d))*uK;gl_FragColor=vec4(auW(min(1.,g*.85))*g*1.1,g*.72);}`;
const klBuat=()=>{const m=new T3.Mesh(kcG,new T3.ShaderMaterial({...auBl,uniforms:{uT:FXU.t,uN:{value:auN},uK:{value:0}},vertexShader:'varying vec2 vU;void main(){vU=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:klF}));m.scale.set(3.6,1,3.6);m.visible=false;m.renderOrder=1;return m};
const AR={R:new Riwayat(),B:new Riwayat(),la:laBuat(1.75,4.9,1,.13),lb:laBuat(1.5,4.2,1,.61),se:seBuat(HR),pt:[0,1,2].map(i=>ptBuat(i)),kl:klBuat(),bb:laBuat(.62,1.9,0,.37)};sc.add(AR.la,AR.lb,AR.kl,AR.bb,...AR.pt);
function auraStep(dt,t,on,hid,tn){const kk=on?1:secH,v=!hid&&hero.visible?kk:0,p=hero.position,hh=mix(AR.la.material.uniforms.uS.value.y,4.9*(.62+.38*kk),1-Math.exp(-dt*3));AR.la.material.uniforms.uS.value.y=hh;AR.lb.material.uniforms.uS.value.y=hh*.857;AR.R.isi(p,dt);AR.la.position.set(p.x,p.y-.12,p.z);AR.lb.position.copy(AR.la.position);laJalan(AR.la,AR.R,p,v,dt,tn);laJalan(AR.lb,AR.R,p,low<2?v:0,dt,tn,.055);
 const s=AR.se,u=s.material.uniforms;{const g=on?HR.m.geometry:HR.m.geometry.sg;if(g&&s.geometry!=g)s.geometry=g;if(!g)u.uK.value=0}u.uK.value=mix(u.uK.value,v&&low<2&&(on||HR.m.geometry.sg)?1:0,1-Math.exp(-dt*4));u.uP.value=mix(u.uP.value,tn,1-Math.exp(-dt*4));alir(u,dt,u.uP.value);s.visible=u.uK.value>.01;
 AR.pt.forEach((m,i)=>ptJalan(m,AR.R,i<(low>1?1:low?2:3)*(on?1:max(0,kk-.4)/.6)-.01?v:0,dt,t,tn));const k=AR.kl.material.uniforms.uK;k.value=mix(k.value,P.sail?0:v,1-Math.exp(-dt*4));AR.kl.visible=k.value>.01;AR.kl.position.set(p.x,(P.sail?p.y:heroY())+.07,p.z);
 const b=on&&!hid&&bob.visible;if(b){AR.B.isi(bob.position,dt);AR.bb.position.copy(bob.position);AR.bb.position.y-=.5}laJalan(AR.bb,AR.B,bob.position,b,dt,FS.s=='bite'?1:.3,.05)}
// ruang ganti: aura yang sama di panggung, ngikut barang yang lagi dicoba
let AU2=null;function auraRuang(dt){if(!AU2){AU2={R:new Riwayat(),la:laBuat(1.75,4.9,1,.29),se:seBuat(RG),pt:[1,2].map(i=>ptBuat(i)),bd:krBuat(120,'#1668ff','#6fd4ff',{h:3.4,r:.86,z:1.12})};RS2.add(AU2.la,AU2.bd,...AU2.pt)}
 const k=secK(RM.l),p=RH.position,q=RG.m.geometry,s=AU2.se,u=s.material.uniforms;AU2.R.isi(p,dt);AU2.la.position.set(p.x,p.y-.12,p.z);laJalan(AU2.la,AU2.R,p,k,dt,.1);const uS=AU2.la.material.uniforms.uS.value;uS.y=mix(uS.y,4.9*(.62+.38*k),1-Math.exp(-dt*3));if(q.sg&&s.geometry!=q.sg)s.geometry=q.sg;u.uK.value=q.sg?mix(u.uK.value,low<2?1:0,1-Math.exp(-dt*5)):0;alir(u,dt,.1);s.visible=u.uK.value>.01;AU2.pt.forEach((m,i)=>ptJalan(m,AU2.R,i<(low>1?1:2)*max(0,k-.4)/.6-.01?k:0,dt,T,.1));krJalan(AU2.bd,k*k,dt,0)}
SK.ln.material.uniforms.uN.value=SK.js.material.uniforms.uN.value=auN;
