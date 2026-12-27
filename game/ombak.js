// ===== ombak pantai: datang dari laut, pecah, naik ke pasir, terus surut. Rumus di JS dan di shader harus sama =====
// OMB: x = umur (detik), y = besar 0.2-1.2, z = biji acak, w = sudah bunyi
const OMN=4,OMB=[...Array(OMN)].map(()=>new T3.Vector4(99,0,0,1)),OMV=2.7,OMD=17,omU={W:{value:OMB}};let omT=0,omK=0,omI=0;
const omDt=(a,z)=>.6*S(3*a+z*2.1)+.3*S(7*a-z*1.3),omAm=(a,z)=>.78+.22*S(4*a+z*1.7),omR=(m)=>.5+m*2.35,
omNaik=u=>u<=0?0:u<1.25?S(u/1.25*PI/2):max(0,1-((u-1.25)/2.7)**1.35);// seberapa jauh air naik di pasir, 0-1
function omH(d,s,m){const D=OMD-OMV*s,x=d-D;if(D<-1.2)return 0;return m*.92*sst(OMD,8,D)*(D<3?.3+.7*sst(-1,3,D):1)*(x<0?Math.exp(-x*x/.34):Math.exp(-x*x/3.6))}
// ombak merendah waktu lewat bawah dermaga, biar airnya nggak nembus ke atas papan (papannya di .95)
function omTop(x,z){let t=1.6;for(const[c,s,r]of dkOf()){const u=x*c+z*s-r;if(u<-2||u>PIER.l+3.6)continue;const v=max(0,abs(z*c-x*s)-PIER.w-.5),e=max(0,u-PIER.l-1.7);t=min(t,mix(.6,1.6,sst(0,2.6,hyp(v,e))))}return t}
// tinggi air di satu titik laut, dipakai pelampung dan perahu
function ombY(x,z){const d=-shore(x,z);if(d<0||d>20)return 0;const a=atan2(z,x);let h=0;for(const w of OMB)if(w.x<12)h=max(h,omH(d,w.x-omDt(a,w.z),w.y*omAm(a,w.z)));return h&&min(h,omTop(x,z)-.15)}
// batas air di pasir saat ini (jarak dari garis pantai ke darat)
function ombL(x,z){const a=atan2(z,x);let l=0;for(const w of OMB)if(w.x<12)l=max(l,omR(w.y*omAm(a,w.z))*omNaik(w.x-omDt(a,w.z)-OMD/OMV));return l}
const OMA=220,OMS=[-4.2,-3.8,-3.4,-3,-2.6,-2.2,-1.8,-1.4,-1,-.6,-.25,0,.35,.7,1.05,1.4,1.75,2.1,2.5,2.9,3.3,3.7,4.1,4.5,4.95,5.4,5.85,6.3,6.8,7.3,7.8,8.3,8.9,9.5,10.1,10.8,11.5,12.2,13,14,15,16,17.4];
const ombM=(()=>{const n=OMS.length,g=new T3.BufferGeometry(),I=[];g.setAttribute('position',new T3.BufferAttribute(new Float32Array((OMA+1)*n*3),3));g.setAttribute('q',new T3.BufferAttribute(new Float32Array((OMA+1)*n*2),2));g.setAttribute('tp',new T3.BufferAttribute(new Float32Array((OMA+1)*n),1));for(let i=0;i<OMA;i++)for(let j=0;j<n-1;j++){const a=i*n+j;I.push(a,a+1,a+n,a+1,a+n+1,a+n)}g.setIndex(I);
const F=`uniform vec4 W[${OMN}];float sst(float a,float b,float x){float t=clamp((x-a)/(b-a),0.,1.);return t*t*(3.-2.*t);}float dtA(float a,float z){return .6*sin(3.*a+z*2.1)+.3*sin(7.*a-z*1.3);}float amA(float a,float z){return .78+.22*sin(4.*a+z*1.7);}
float hh(float d,float s,float m){float D=${OMD}.-${OMV}*s,x=d-D;if(D<-1.2)return 0.;return m*.92*sst(${OMD}.,8.,D)*(D<3.?.3+.7*sst(-1.,3.,D):1.)*(x<0.?exp(-x*x/.34):exp(-x*x/3.6));}`;
const m=new T3.Mesh(g,new T3.ShaderMaterial({transparent:true,depthWrite:false,side:T3.DoubleSide,polygonOffset:true,polygonOffsetFactor:-4,polygonOffsetUnits:-8,uniforms:{W:omU.W,t:seaU.t,fr:seaU.fr,A:seaU.A,B:seaU.B,H:seaU.H,T:seaU.T,L:seaU.L,si:seaU.si,eye:seaU.eye},
vertexShader:F+`attribute vec2 q;attribute float tp;varying vec3 w;varying vec2 vq;varying float vh;void main(){vec3 p=position;float h=0.;if(q.x>-.1)for(int i=0;i<${OMN};i++)if(W[i].x<12.)h=max(h,hh(q.x,W[i].x-dtA(q.y,W[i].z),W[i].y*amA(q.y,W[i].z)));h=min(h,max(0.,tp-p.y));p.y+=h;w=p;vq=q;vh=h;gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,
fragmentShader:`precision highp float;uniform float t,si;uniform vec2 fr;uniform vec3 A,B,H,T,L,eye;varying vec3 w;varying vec2 vq;varying float vh;`+F+`
float h2(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
void main(){float d=vq.x,far=distance(eye,w);if(far>fr.y)discard;vec2 q=w.xz;float n1=vn(q*1.3+t*.12),n2=vn(q*3.4-t*.25),n3=vn(q*8.),aa=clamp((far-14.)*.011,0.,.34);
float rg=(1.-abs(vn(q*2.1+vec2(n2*.5,t*.1))*2.-1.))*.62+(1.-abs(vn(q*5.2-t*.16)*2.-1.))*.38;/* renda buih */
float fo=0.,wa=0.,wet=0.,film=0.,face=0.;
for(int i=0;i<${OMN};i++){vec4 k=W[i];if(k.x>12.)continue;float s=k.x-dtA(vq.y,k.z),m=k.y*amA(vq.y,k.z),D=${OMD}.-${OMV}*s,x=d-D+(n1-.5)*.5;
 float br=sst(2.2+m*5.,.8+m*2.2,D);
 if(d>-.2&&D>-1.2){float e=sst(${OMD}.,11.,D),h=hh(d,s,m);wa=max(wa,sst(.02,.3,h)*e);face=max(face,sst(-1.,-.2,x)*sst(.35,-.1,x)*sst(.1,.5,h));
  float cr=exp(-x*x/(x<0.?.16:.10+.5*br));fo=max(fo,cr*sst(.80-.75*br-aa,1.0-.65*br+aa,mix(n2*.55+n3*.45,n1*.5+.25,min(1.,aa*3.)))*(.25+.75*br)*sst(.1,.35,m));}
 /* jejak buih di belakang ombak yang sudah pecah */
 float bk=x-.2,since=s-(${OMD}.-(2.2+m*4.))/${OMV};if(since>0.&&bk>0.&&d>-.1){float z=sst(2.6+m*4.2+n1*.9-n2*.5,.9+m*2.8,d),f=exp(-bk/(1.2+2.6*m))*z*exp(-max(0.,since-1.6)*.55);fo=max(fo,sst(1.-f*.72,1.18-f*.72,rg)*min(1.,f*1.7));}
 /* air naik di pasir lalu surut */
 float u=s-${OMD}./${OMV};if(u>0.&&d<3.2){float tp=sst(3.1,.1,d+(n2-.5)*1.1);float na=u<1.25?sin(u/1.25*1.5708):max(0.,1.-pow((u-1.25)/2.7,1.35)),Rm=.5+m*2.35,R=Rm*na+(n1-.5)*.7*min(1.,na*3.)+(n2-.5)*.18,l=-d;
  float in_=sst(R,R-.12,l);film=max(film,in_*min(1.,na*5.));float up=u<1.25?1.:exp(-(u-1.25)*.9);
  fo=max(fo,exp(-pow((l-R+.13)/(.10+.16*up),2.))*(.45+.55*up)*min(1.,na*4.)*sst(.12,.5,n2+.45*up));
  fo=max(fo,in_*sst(1.-.62*up*tp,1.16-.6*up*tp,rg)*(.35+.6*up)*min(1.,na*3.)*tp);
  float top=Rm+(n1-.5)*.7;if(u>1.)wet=max(wet,sst(top,top-.35,l)*exp(-(u-1.)*.17)*sst(12.,9.5,k.x));else wet=max(wet,in_);}}
vec3 V=normalize(eye-w),c=vec3(.0);float a=0.;
if(d<.15){a=wet*.34;c=vec3(.16,.13,.10)*(.4+.6*H);a=max(a,0.);float fl=film*.52;vec3 wc=mix(A,H,.35+.4*pow(1.-max(V.y,0.),3.));c=mix(c,wc,fl/max(.001,fl+a*(1.-fl)));a=fl+a*(1.-fl);a*=sst(.15,-.1,d)*.999+.001;}
if(d>-.2){float ww=wa*(.35+.5*sst(.05,.5,vh));vec3 wc=mix(mix(A,B,.42),A*1.08+vec3(.05,.09,.08),face);wc+=vec3(1.,.95,.8)*si*pow(max(0.,dot(reflect(-V,normalize(vec3((n2-.5)*.6,1.,(n3-.5)*.6))),L)),40.)*.35;float k=ww*sst(-.2,.25,d);c=mix(c,wc,k/max(.001,k+a*(1.-k)));a=k+a*(1.-k);}
vec3 fc=mix(vec3(1.),min(vec3(1.),mix(A,H,.75)*1.25+.1),.3)*(.76+.24*min(1.,H.g+.3))*(.90+.1*n3);fo=clamp(fo,0.,1.);float o=fo*.95;c=mix(c,fc,o/max(.001,o+a*(1.-o)));a=o+a*(1.-o);
a*=1.-smoothstep(fr.x,fr.y,far);if(a<.01)discard;c=mix(c,H,smoothstep(fr.x,fr.y,far));gl_FragColor=vec4(c,a);}`}));m.frustumCulled=false;m.renderOrder=1;sc.add(m);return m})();
let omIs=-1;function omBangun(){if(omIs==IS)return;omIs=IS;const g=ombM.geometry,p=g.attributes.position.array,q=g.attributes.q.array,T=g.attributes.tp.array;let k=0,j=0;for(let i=0;i<=OMA;i++){const a=(i==OMA?0:i)/OMA*2*PI,c=K(a),s=S(a);pol(c,s);const R=_po[0],qq=_po[1]/R,n=sqrt(1+qq*qq);for(const d of OMS){const r=R+d*n,x=c*r,z=s*r;T[k/3]=omTop(x,z);p[k++]=x;p[k++]=d<.2?max(.12,landH(x,z)+(d<-1.6?.08:.055)):.15;p[k++]=z;q[j++]=d;q[j++]=i/OMA*2*PI}}g.attributes.position.needsUpdate=g.attributes.q.needsUpdate=g.attributes.tp.needsUpdate=true}
// ombak berikutnya: gede dan kecil selang-seling, kadang dua kecil berturut-turut, kadang satu yang gede banget
function omLahir(umur=0){const w=OMB[omI++%OMN],b=omK++%5,r=rand(),ge=b==1||b==4;const m=(ge?.78+r*.34:.24+r*.26)*(wxK()=='badai'?1.25:wxK()=='hujan'?1.1:1);w.set(umur,min(1.25,m),rand()*40,umur>4?1:0);omT=(ge?4.6:3.5)+rand()*1.1}
const DEB=__DEBUR__;let DBF=null,dbN=0;
function debur(m,dl,jr,pan){if(!DBF||!AC)return;const ge=m>.6,L=DEB[ge?'g':'k'];dbN=(dbN+1+floor(rand()*(L.length-1)))%L.length;const[o,d,pre]=L[dbN],s=AC.createBufferSource(),g=AC.createGain(),f=AC.createBiquadFilter(),r=.93+rand()*.13,k=sst(36,1.5,jr);if(k<.02)return;s.buffer=DBF;s.playbackRate.value=r;f.type='lowpass';f.frequency.value=900+11000*k*k;g.gain.value=(ge?.62+m*.5:.34+m*.6)*(.06+.94*k*k)*1.25;let q=g;s.connect(f).connect(g);if(AC.createStereoPanner){const p=AC.createStereoPanner();p.pan.value=pan;g.connect(p);q=p}q.connect(AMG);const t=AC.currentTime,w=dl-pre/r;s.start(t+max(0,w),o+max(0,-w)*r,d-max(0,-w)*r);omS={t:t+max(0,dl),m}}
let omS=null,omBs=0;
function ombakStep(dt){omBangun();if(!omK){omLahir(7.4);omLahir(3.6);omT=.4}for(const w of OMB)w.x+=dt;if((omT-=dt)<0)omLahir();
 if(AC&&AC.state=='running'&&!DBF)ambilS('debur.mp3',b=>{DBF=b});
 const a=atan2(P.z,P.x),sh=shore(P.x,P.z),jr=abs(sh);for(const w of OMB){if(w.w)continue;const s=w.x-omDt(a,w.z),tb=(OMD-1.6)/OMV-s;if(tb<1.9){w.w=1;if(mode!='title'||jr<30){const an=a-camY,cx=K(a),cz=S(a);debur(w.y*omAm(a,w.z),tb,jr,P.sail?0:cl(-(cx*K(camY)-cz*S(camY)),-1,1)*.55*sst(2,12,jr))}}}
 // percikan di bibir ombak gede dekat pemain, dan kaki yang kesapu air
 if(!cineOn)for(const w of OMB)if(w.y>.6){const s0=w.x;if(s0<4.2||s0>7.2||rand()>.5)continue;const b=a+(rand()-.5)*.9,m=w.y*omAm(b,w.z),D=OMD-OMV*(s0-omDt(b,w.z));if(D<.4||D>2+m*3)continue;const r=Rad(b)+D,x=K(b)*r,z=S(b)*r;if(hyp(x-P.x,z-P.z)<34)puff(x,.35+m*.4,z,'#ffffff',2,1.8,.75,.55)}
 omBs-=dt;if(omBs<0&&mode=='play'&&!P.sail&&!onPier(P.x,P.z)&&sh>.2&&sh<4&&ombL(P.x,P.z)>sh+.15){omBs=P.mv?.28:.75;ring(P.x,P.z,.8+rand()*.4,'#ffffff',.7,ground(P.x,P.z)+.08);if(P.mv){puff(P.x,ground(P.x,P.z)+.1,P.z,'#ffffff',4,1.9,.6,.45);bunyi('tetes',{g:.3})}}}
