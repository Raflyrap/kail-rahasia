// ===== air yang ikut gerak ikan: jejak buih di permukaan laut, mahkota cipratan, dan kabut air =====
const JK=seaU.K.value,JL=JK.map(()=>0);let jkI=0;
// satu titik jejak: melebar jadi riak + buih, terus hilang
function jejak(x,z,r,l=1){const i=jkI++%JK.length;JK[i].set(x,z,0,r);JL[i]=l}
const SN=260,SBR=[...Array(SN)].map(()=>({t:1,l:0})),spP=new Float32Array(SN*3),spA=new Float32Array(SN*2),spU={h:{value:400},c:{value:new T3.Color('#ffffff')}};let spI=0;
const spM=(()=>{const g=new T3.BufferGeometry();g.setAttribute('position',new T3.BufferAttribute(spP,3));g.setAttribute('a',new T3.BufferAttribute(spA,2));const m=new T3.Points(g,new T3.ShaderMaterial({transparent:true,depthWrite:false,uniforms:spU,vertexShader:'attribute vec2 a;uniform float h;varying float o;varying vec2 s;void main(){o=a.y;s=position.xz;vec4 p=modelViewMatrix*vec4(position,1.);gl_PointSize=min(220.,a.x*h/max(.5,-p.z));gl_Position=projectionMatrix*p;}',fragmentShader:'precision mediump float;uniform vec3 c;varying float o;varying vec2 s;void main(){vec2 q=gl_PointCoord*2.-1.;float d=length(q);if(d>1.)discard;float k=1.-d*d;k*=.75+.25*sin(q.x*5.+s.x*9.)*sin(q.y*6.+s.y*9.);gl_FragColor=vec4(c,o*k);}'}));m.frustumCulled=false;m.renderOrder=4;m.visible=false;sc.add(m);return m})();
// n titik air: d = 0 tetesan kecil, 1 kabut lebar
function semprot(x,y,z,n,sp,d=0,ar=.3,ux=0,uz=0){if(!st.fx)n=Math.ceil(n*.4);for(let i=0;i<n;i++){const a=rand()*7,u=sqrt(rand());Object.assign(SBR[spI++%SN],{x:x+K(a)*ar*u,y,z:z+S(a)*ar*u,vx:K(a)*sp*u*.5+ux,vz:S(a)*sp*u*.5+uz,vy:sp*(.45+rand()*.7),t:0,l:(d?.7:.55)+rand()*.45,s:d?.6+rand()*.6:.09+rand()*.13,g:d?4.5:10.5,d})}}
const mkH=canT(128,(d,n)=>{for(let j=0;j<n;j++)for(let i=0;i<n;i++){const u=i/n*2*PI,v=1-j/(n-1),o=(j*n+i)*4,top=.62+.16*S(u*5+1)+.12*S(u*11)+.1*S(u*23+2),k=S(u*17+v*3)*.5+S(u*31-v*5)*.3+S(u*7)*.2;d[o]=d[o+1]=d[o+2]=255;d[o+3]=255*cl((top-v)*4.5)*cl(.55+k*.55-v*.25)*min(1,v*9+.35)}}),mkG=new T3.CylinderGeometry(1,.62,1,30,3,true).translate(0,.5,0),MK3=[0,1,2,3].map(()=>{const m=new T3.Mesh(mkG,new T3.MeshBasicMaterial({map:mkH,color:'#f2fbff',transparent:true,depthWrite:false,side:T3.DoubleSide}));m.visible=false;m.t=9;m.renderOrder=3;sc.add(m);return m});let mkI=0;
// benturan besar ke air: mahkota air + tetesan + kabut + riak
function ciprat(x,z,p){const m=MK3[mkI++%4];m.position.set(x,-.05,z);m.rotation.y=rand()*7;m.t=0;m.l=.5+p*.12;m.p=p;m.visible=true;semprot(x,.15,z,Math.round(12+p*12),3.6+p*1.6,0,.3*p);semprot(x,.1,z,Math.round(4+p*4),1.6+p*.9,1,.4*p);jejak(x,z,.8*p+.25,1.3)}
function airStep(dt){let on=0,x0=1e9,x1=-1e9,z0=1e9,z1=-1e9;JK.forEach((k,i)=>{if(k.z>=1)return;k.z+=dt/JL[i];if(k.z>=1)return;on=1;const r=k.w*2.4+.8;x0=min(x0,k.x-r);x1=max(x1,k.x+r);z0=min(z0,k.y-r);z1=max(z1,k.y+r)});seaU.kc.value.set((x0+x1)/2,(z0+z1)/2,on?hyp(x1-x0,z1-z0)/2:0,on);
 let n=0;for(let i=0;i<SN;i++){const q=SBR[i];if(q.t<q.l){q.t+=dt;q.vy-=q.g*dt;if(q.d){q.vx*=1-dt*1.5;q.vz*=1-dt*1.5}q.x+=q.vx*dt;q.y+=q.vy*dt;q.z+=q.vz*dt;const k=q.t/q.l;if(q.y<-.05&&q.vy<0)q.t=q.l;spP[i*3]=q.x;spP[i*3+1]=q.y;spP[i*3+2]=q.z;spA[i*2]=q.s*(q.d?.6+k*1.1:1-k*.4);spA[i*2+1]=max(0,1-k)*(q.d?.34:.95);n++}else spA[i*2+1]=spA[i*2]=0}spM.visible=n>0;if(n){spM.geometry.attributes.position.needsUpdate=spM.geometry.attributes.a.needsUpdate=true;spU.h.value=cv.height/(2*Math.tan(cam.fov*PI/360));spU.c.value.copy(seaU.H.value).lerp(tcol.set('#ffffff'),.72)}
 for(const m of MK3)if(m.visible){m.t+=dt;const k=m.t/m.l;if(k>=1){m.visible=false;continue}const r=m.p*(.45+.75*sqrt(k)),h=m.p*1.5*4*k*(1-k)+.02;m.scale.set(r,h,r);m.material.opacity=.85*(1-k*k)}}
// ===== ikan Mitos dan Secret ngamuk: moncongnya ketarik senar, badannya ngelawan terus =====
const AM={};function amukMulai(){Object.assign(AM,{x:0,z:0,vx:0,vz:0,tx:0,tz:0,g:0,sd:rand()<.5?1:-1,j:0,jt:.25,h:1,du:.7,sp:1,ya:0,yt:0,ro:0,jk:0,tl:0,wg:0,n:0})}
const amukNih=()=>FS.s=='reel'&&FS.q.f.r>2,senar=()=>amukNih()?cl(AM.x/2.4,-1.3,1.3):S(FS.tw);
function amuk(dt,t,D){const r=FS.q.f.r,fl=FS.fl,fh=FS.fh,gz=1/(1+fl*.06),w=calm?.45:1,hot=FS.fi.bt?1.35:1,lx=S(P.f),lz=K(P.f),A=(r>3?3:2.5)*w;
 // tarikan mendadak ke kiri-kanan, selalu di atas air
 if((AM.g-=dt)<0){AM.g=(.26+rand()*.4)/hot;if(rand()<.82)AM.sd=-AM.sd;AM.tx=AM.sd*A*(.45+.55*rand());AM.tz=(rand()-.35)*2.4*w;for(let i=0;i<4&&shore(P.x+lx*(D+AM.tz)+lz*AM.tx,P.z+lz*(D+AM.tz)-lx*AM.tx)>-1;i++){AM.tx*=.5;AM.tz=abs(AM.tz)*.7+.3}AM.yt=-AM.sd*(.35+rand()*.85)*gz*w;if(AM.j<=0)semprot(bp.x,.1,bp.z,5,3+r*.5,0,.3)}
 const k=48*hot,c=7.4;AM.vx+=((AM.tx-AM.x)*k-AM.vx*c)*dt;AM.vz+=((AM.tz-AM.z)*k-AM.vz*c)*dt;AM.x+=AM.vx*dt;AM.z+=AM.vz*dt;AM.ya=mix(AM.ya,AM.yt,1-Math.exp(-dt*9));
 const d=D+AM.z,x=P.x+lx*d+lz*AM.x,z=P.z+lz*d-lx*AM.x;let y=.02*fh+(S(t*17)*.09+S(t*27.3+1)*.06)*(1+fh*.25)*w,pt=(S(t*13.1)*.24+S(t*21.7)*.1)*gz*w,ro=(S(t*15.7)*.42+S(t*9.3+2)*.22)*w,ud=0;
 const yaw=P.f+PI/2+AM.ya+ulurB()+(S(t*22)*.2+S(t*8.3)*.14)*gz*w,tx=-K(yaw),tz=S(yaw),sz=min(3.2,1.15+fl*.13);
 // lompat keluar air, muter, terus nabrak air lagi
 if(AM.j<=0&&(AM.jt-=dt)<0){AM.j=1;AM.h=(1.25+rand()*1.1+min(1.9,fh*.35)+(r>3?.4:0))*w;AM.du=.52+AM.h*.13;AM.sp=(rand()<.5?1:-1)*(rand()<.55?1:0);AM.n++;ciprat(x+tx*fl*.3,z+tz*fl*.3,sz*.75)}
 if(AM.j>0){AM.j-=dt/AM.du;const u=cl(1-AM.j),e=u*u*(3-2*u);y+=4*u*(1-u)*AM.h;pt+=(.5-u)*1.7*gz;ro+=AM.sp?AM.sp*2*PI*e:S(u*PI*4)*.8;ud=1;if(rand()<.8)semprot(x+tx*fl*rand(),y,z+tz*fl*rand(),2,1.2,0,.2+fh*.2);if(AM.j<=0){AM.jt=(.12+rand()*.5)/hot;ciprat(x+tx*fl*.42,z+tz*fl*.42,sz);jejak(x+tx*fl*.8,z+tz*fl*.8,sz*.6,1.2);if((AM.su||0)<t){AM.su=t+.9;snd('amuk')}shake=max(shake,still()?0:.14+r*.03);buzz(30);ud=0}}
 bp.set(x,max(y,-.1),z);fish.position.set(x+tx*fl*.42,y,z+tz*fl*.42);fish.rotation.set(ro,yaw,pt,'YXZ');AM.wg=w;
 if(!ud){ // jejak buih sepanjang badan, ekor nampar air
  if((AM.jk-=dt)<0){AM.jk=.06;const q=AM.n2=((AM.n2||0)+1)%3,o=[.05,.45,.85][q]*fl;jejak(x+tx*o,z+tz*o,sz*(.5+q*.12),1.15)}
  if((AM.tl-=dt)<0){AM.tl=.1+rand()*.12;const s=rand()<.5?1:-1;semprot(x+tx*fl*.85,.08,z+tz*fl*.85,6+r,4+r*.5,0,.3,tz*s*2.6,-tx*s*2.6);semprot(x+tx*fl*.6,.05,z+tz*fl*.6,1,1.3,1,.4+fl*.05)}
  if(rand()<.6)semprot(x+tx*fl*rand(),.05,z+tz*fl*rand(),3,3,0,.35);if(rand()<.3)semprot(x+tx*fl*rand(),.12,z+tz*fl*rand(),1,1.4,1,.4)}
 return[x,z]}
// ikan biasa: jejaknya kecil, seukuran badannya
function riakKecil(dt,x,z,ax,az){if((AM.jk=(AM.jk||0)-dt)<0){AM.jk=.12;const o=FS.fl*(rand()*.8);jejak(x+ax*o,z+az*o,.3+min(1.6,FS.fl*.1),1);semprot(x,.05,z,2+FS.q.f.r,2.2+FS.q.f.r*.5,0,.2)}}
