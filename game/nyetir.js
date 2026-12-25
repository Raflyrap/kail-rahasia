// ===== nyetir: perahu kecil (0,1) didayung sambil duduk, kapal gede (2 ke atas) pakai roda kemudi =====
const NYD=1.95,NYS=.34,NYG=.25,NYR=.45,nyDayung=i=>i<2,nyDg={},nyKg={};
const bola=(x,y,z)=>new T3.SphereGeometry(1,14,8).scale(x,y,z);
// dayung dua bilah, melintang di sumbu x
function dayungG(i){return nyDg[i]||(nyDg[i]=(()=>{const c=BOATS[i].col,l=[[Y(.032,.032,NYD*2-.5,9),'#c08a50',0,0,0,0,0,PI/2],[Y(.041,.041,.2,9),'#5a3a22',NYG,0,0,0,0,PI/2],[Y(.041,.041,.2,9),'#5a3a22',-NYG,0,0,0,0,PI/2]];for(const g of[-1,1])l.push([bola(.36,.135,.026),'#dcae6c',g*(NYD-.3),0,0],[bola(.1,.1,.031),c[2],g*(NYD-.05),0,0],[Y(.046,.046,.07,9),c[2],g*(NYD-.72),0,0,0,0,PI/2]);return merge(l)})())}
// roda kemudi: lingkaran dobel, delapan jari-jari dengan pegangan
function kemudiG(i){return nyKg[i]||(nyKg[i]=(()=>{const c=BOATS[i].col,l=[[new T3.TorusGeometry(NYR,.034,8,32),'#8a5527'],[new T3.TorusGeometry(NYR-.075,.014,6,28),c[1]],[Y(.085,.085,.11,14),'#6b4020',0,0,0,PI/2],[bola(.055,.055,.03),c[1],0,0,-.06]];for(let k=0;k<8;k++){const a=k*PI/4,x=K(a),y=S(a);l.push([Y(.017,.02,NYR,7),'#a56a35',x*NYR/2,y*NYR/2,0,0,0,a-PI/2],[Y(.026,.018,.13,8),k==2?c[2]:'#c98d4c',x*(NYR+.09),y*(NYR+.09),0,0,0,a-PI/2])}return merge(l)})())}
const nyJauh=i=>(1.7+BOATS[i].cap*.24)*(i==5?.6:.42);
// perlengkapan yang nempel di perahu: bangku pendayung atau tiang kemudi
function lengkapi(g,i){const z=-nyJauh(i),c=BOATS[i].col;if(nyDayung(i)){const b=[];for(const[q,w]of i?[[z,1.16],[0,1.45]]:[[z,1.12]])b.push([B(w,.07,.34),'#b98350',0,.6,q-.08],[B(.42,.06,.32),c[2],0,.655,q-.08],[B(.09,.36,.26),'#8a5a30',.3,.4,q-.08],[B(.09,.36,.26),'#8a5a30',-.3,.4,q-.08]);g.add(sh(new T3.Mesh(merge(b),VM)));const d=sh(new T3.Mesh(dayungG(i),VM));d.position.set(0,.8,z+.75);d.rotation.set(PI/2,.12,0);g.add(d);g.dy=d;return g}
 const y=1.29,p=z+.56;g.add(sh(new T3.Mesh(merge([[Y(.07,.12,y-.2,10),'#7a4a24',0,(y+.2)/2,p+.13],[Y(.17,.2,.09,12),'#5d3719',0,.25,p+.13],[B(.2,.2,.16),c[1],0,y,p+.14],[Y(.04,.04,.2,8),'#5d3719',0,y,p+.05,PI/2]]),VM)));const k=sh(new T3.Mesh(kemudiG(i),VM));k.position.set(0,y,p);g.add(k);g.km=k;return g}
const _n1=V3(),_n2=V3(),_n3=V3(),_n4=V3(),_nq=new T3.Quaternion();
// satu tangan megang gagang di titik p, arah gagang d
function genggam(rig,s,p,d,yaw,w){rig['ua'+s].getWorldPosition(_n3);_n3.sub(p).normalize();_n3.addScaledVector(d,-_n3.dot(d)).normalize();_n4.copy(p).addScaledVector(_n3,.15);const g=s=='R'?1:-1;reach(rig,s,_n4,_n3.set(K(yaw)*.7*g-S(yaw)*.15,-1,-S(yaw)*.7*g-K(yaw)*.15),w);fist(rig,s,d,w)}
const nyBaru=()=>({w:0,ph:0,am:0,tn:0,rt:0,h:{R:{o:null,t:1,a:0,b:0},L:{o:null,t:1,a:0,b:0}}});
// langkah 1, sebelum rangka dihitung: badan duduk, condong, nengok. Balikin seberapa turun badannya
function nyBadan(rig,q,i,on,v,tn,dt,ph){const e=min(1,dt*7);q.w=on?min(1,q.w+dt/.45):max(0,q.w-dt/.3);q.k=q.w*q.w*(3-2*q.w);q.tn=mix(q.tn,tn,min(1,dt*6));q.i=i;if(!q.w)return 0;const k=q.k,t=q.tn;
 if(nyDayung(i)){q.am=mix(q.am,cl(max(v/3,abs(t)*.8),0,1),min(1,dt*3));q.p0=q.ph;if(ph!=null)q.ph=ph;else q.ph+=dt*PI*2*(.42+min(v,12)*.045)*min(1,q.am*2.5);const a=q.am*k,s=S(q.ph),c=K(q.ph);
  for(const g of['R','L']){rig.add('th'+g,-1.2*k,0,(g=='R'?.1:-.1)*k);rig.add('sh'+g,1.28*k);rig.add('ft'+g,-.1*k)}
  rig.add('spine',(.07+.05*K(q.ph*2))*a,-.26*c*a,-.1*s*a);rig.add('chest',.04*a,-.16*c*a,-.05*s*a);rig.add('head',-.05*a,.34*c*a+t*.3*k,.12*s*a);return NYS*k}
 q.rt=mix(q.rt,-t*2.5+S(T*.9)*.05,e);rig.add('hips',0,0,t*-.05*k);rig.add('spine',.05*k,t*.1*k,-t*.1*k);rig.add('chest',.03*k,0,-t*.05*k);rig.add('head',-.04*k,t*.42*k,t*.08*k);return 0}
// langkah 2, sesudah rangka dihitung: dayung atau roda ditaruh, tangan nempel. bt = mesh perahunya
function nyTangan(rig,grp,q,yaw,bt,dt,own){const k=q.k||0,i=q.i;if(!k){if(q.m)q.m.visible=false;if(bt&&bt.dy)bt.dy.visible=!0;return}
 if(nyDayung(i)){if(!q.m||q.mi!=i){if(q.m)grp.remove(q.m);q.m=sh(new T3.Mesh(dayungG(i),VM));q.mi=i;grp.add(q.m)}const m=q.m,a=q.am,s0=S(q.ph),c=K(q.ph),s=s0*1.6/(1+.6*abs(s0)),A=(.79-.34*max(0,q.tn*Math.sign(s0)))*a;m.visible=k>.3;if(bt&&bt.dy)bt.dy.visible=!m.visible;
  m.position.set(s*.27*a,mix(1.16,1.35,a)-(1-abs(s))*.1*a,.35+.04*a*abs(c));m.rotation.set(0,-.5*c*a-.05*(1-a),-A*s-.04*(1-a),'YXZ');m.updateMatrixWorld(true);_n2.set(1,0,0).transformDirection(m.matrixWorld);
  for(const[g,f]of[['R',1],['L',-1]])genggam(rig,g,m.localToWorld(_n1.set(f*NYG,0,0)),pw.copy(_n2).multiplyScalar(-f),yaw,k);
  // bilah nyemplung: cipratan dan bunyi
  if(a>.3&&k>.9&&!paused){const z=x=>floor((x-.45)/PI);if(z(q.ph)!=z(q.p0??q.ph)){const f=s0>0?1:-1;m.localToWorld(_n1.set(f*(NYD-.25),0,0));puff(_n1.x,.08,_n1.z,'#ffffff',own?7:4,2.2,.75,.5);ring(_n1.x,_n1.z,1.1,'#ffffff',.7);if(own)snd('row')}if(s0*s0>.7&&rand()<dt*9){m.localToWorld(_n1.set((s0>0?1:-1)*(NYD-.3),0,0));puff(_n1.x,.06,_n1.z,'#e8fbff',1,1.2,.6,.4)}}return}
 if(!bt||!bt.km)return;const m=bt.km;m.rotation.z=q.rt;bt.updateMatrixWorld(true);
 // tangan ikut jari-jari roda; kalau kejauhan, lepas sebentar terus pindah pegangan
 for(const g of['R','L']){const h=q.h[g],bs=g=='R'?.42:PI-.42,W=PI/4;if(h.o==null)h.o=Math.round((bs-q.rt)/W-.5)*W+W/2;let a=h.o+q.rt;if(h.t>=1&&abs(a-bs)>.62&&q.h[g=='R'?'L':'R'].t>=1){h.b=a-bs;h.o=Math.round((bs-Math.sign(a-bs)*.3-q.rt)/W-.5)*W+W/2;h.t=0}a=h.o+q.rt;h.t=min(1,h.t+dt/.26);const u=h.t*h.t*(3-2*h.t);a=mix(bs+h.b,a,u);const l=S(h.t*PI)*.1;m.parent.localToWorld(_n1.set(K(a)*(NYR+l*.5),S(a)*(NYR+l*.5)+m.position.y,m.position.z-l));_n2.set(g=='R'?-S(a):S(a),g=='R'?K(a):-K(a),0).transformDirection(bt.matrixWorld);genggam(rig,g,_n1,pw.copy(_n2),yaw,k)}}
// pemain sendiri
const NYQ=nyBaru(),nyAktif=()=>P.sail&&FS.s=='idle'&&!FM&&!MK&&!HD.id&&!(BT.v<.8&&dyIn())&&(!P.np||nyDayung(kb()));
