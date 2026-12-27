// ===== ukuran ikan ikut berat, wajah, pegangan tangan =====
// panjang ikan (satuan game, tinggi karakter 3): 1 kg = 0,8  100 kg = 3,1  1 ton = 7,2  10 ton = 16,5  100 ton = 38
const FB={},fBox=f=>FB[f.id]||fB1(f),fB1=f=>{const q=((()=>{const g=gF(f);if(!g.boundingBox)g.computeBoundingBox();const z=g.boundingBox.getSize(V3());return{x:z.x,y:z.y,z:z.z,m:max(z.x,z.y,z.z),c:g.boundingBox.getCenter(V3())}})());if(siapG(f))FB[f.id]=q;return q},fLen=w=>cl(7.2*(max(.01,w)/1000)**.36,.8,42),fScale=(f,w)=>fLen(w)/fBox(f).m,BIGF=2.3;
// ukuran ikan yang lagi ditarik: panjang, tinggi, tebal
const sizeQ=()=>{const q=FS.q,s=fScale(q.f,q.w),b=fBox(q.f);FS.fl=fLen(q.w);FS.fh=b.y*s;FS.fz=b.z*s;FS.cb=b.c.y*s;return s},topY=()=>(FS.fl>BIGF?2.86:3.3)+headY()+FS.fh*.5-FS.cb;
// arah tangan supaya jari melingkari gagang: sumbu z tangan = arah joran
const _k1=V3(),_k2=V3(),_k3=V3(),_k4=V3(),_k5=V3(),_k6=V3(),_km=new T3.Matrix4(),_kq=new T3.Quaternion(),_kp=new T3.Quaternion(),_ki=new T3.Quaternion();
function worldQ(b,q){b.parent.getWorldQuaternion(_kp).invert();b.quaternion.copy(_kp.multiply(q));b.updateMatrixWorld(true)}
function fist(rig,s,dir,w){if(w<=0)return;const H=rig['ha'+s],F=rig['fa'+s];H.getWorldPosition(_k1);F.getWorldPosition(_k2);_k2.sub(_k1).normalize();_k2.addScaledVector(dir,-_k2.dot(dir));if(_k2.lengthSq()<.02)return;_k2.normalize();_k3.crossVectors(_k2,dir);_km.makeBasis(_k3,_k2,dir);_kq.setFromRotationMatrix(_km);const q=H.getWorldQuaternion(new T3.Quaternion());worldQ(H,q.slerp(_kq,w))}
// dua ruas lengan menjangkau titik T, siku mengarah ke "pole"
function reach(rig,s,T,pole,w){if(w<=0)return;const U=rig['ua'+s],F=rig['fa'+s],H=rig['ha'+s];U.getWorldPosition(_k1);F.getWorldPosition(_k2);H.getWorldPosition(_k3);const a=_k1.distanceTo(_k2),b=_k2.distanceTo(_k3);_k4.copy(T).sub(_k1);const L=cl(_k4.length(),abs(a-b)+.04,a+b-.012);_k4.normalize();const c=cl((a*a+L*L-b*b)/(2*a*L),-1,1);_k5.copy(pole).addScaledVector(_k4,-pole.dot(_k4)).normalize().multiplyScalar(a*sqrt(1-c*c)).addScaledVector(_k4,a*c);const wr=_k6.copy(_k1).addScaledVector(_k4,L);const q=U.getWorldQuaternion(new T3.Quaternion());_kq.setFromUnitVectors(_k2.sub(_k1).normalize(),_k5.normalize());_ki.identity().slerp(_kq,w);worldQ(U,_ki.multiply(q));F.getWorldPosition(_k2);H.getWorldPosition(_k3);const q2=F.getWorldQuaternion(new T3.Quaternion());_kq.setFromUnitVectors(_k3.sub(_k2).normalize(),wr.sub(_k2).normalize());_ki.identity().slerp(_kq,w);worldQ(F,_ki.multiply(q2))}
const GRIP=V3(-.015,-.2,.012),_d=V3(),_g=V3(),_o=V3(),_pl=V3(),_qr=new T3.Quaternion();
// tangan kiri ke pangkal gagang, atau muter engkol waktu narik
function offHand(rig,rd,yaw,k,crank,w){if(w<=.01)return;rd.updateMatrixWorld(true);_g.set(mix(0,-.17+.02,k),mix(-.33,.26+S(crank)*.1,k),mix(0,.17+K(crank)*.1,k));rd.localToWorld(_g);rd.getWorldQuaternion(_qr);_d.set(0,1,0).applyQuaternion(_qr);if(k>.5)_d.set(1,0,0).applyQuaternion(_qr).multiplyScalar(-1);rig.uaL.getWorldPosition(_o);_o.sub(_g).normalize();_o.addScaledVector(_d,-_o.dot(_d)).normalize();_pl.copy(_g).addScaledVector(_o,mix(.16,.13,k));reach(rig,'L',_pl,_o.set(-K(yaw)*.55-S(yaw)*.25,-1,S(yaw)*.55-K(yaw)*.25),w);if(k<=.5)fist(rig,'L',_d,w)}
// dua tangan megang ikan di depan dada
function twoHands(rig,yaw,c,half){const x=K(yaw),z=-S(yaw);for(const[s,g]of[['R',1],['L',-1]]){_g.set(c.x+x*half*g-S(yaw)*.1,c.y,c.z+z*half*g-K(yaw)*.1);_o.set(x*g*.8-S(yaw)*.3,-1,z*g*.8-K(yaw)*.3);reach(rig,s,_g,_o,1)}}
// kedip, alis, mulut: jalan di semua karakter termasuk penjaga toko
Rig.prototype.face=function(dt){const q=this.fc||(this.fc={t:1+rand()*3,k:0,br:0,sq:0,mo:0,wi:0,mg:0,gt:1+rand()*2,gd:0,gk:0,ph:rand()*9,by:this.brow.position.y}),x=this.emx||this.ex||{},e=min(1,dt*10);if((q.t-=dt)<0){q.t=rand()<.18?.24:1.8+rand()*3.6;q.k=1}q.k=max(0,q.k-dt*6.2);q.br=mix(q.br,x.br||0,e);q.sq=mix(q.sq,x.sq||0,e);const tk=this.tk||0;q.ph+=dt;
 // mulut nggak pernah diem: sesekali mingkem, senyum, kecap-kecap, atau mangap kecil
 if((q.gd-=dt)<0){q.gk=0;if((q.gt-=dt)<0){const r=rand();q.gk=r<.42?1:r<.68?2:r<.88?3:4;q.g0=q.gd=[0,.7+rand()*1.8,1.2+rand(),1.1,.75][q.gk];q.gt=1.1+rand()*3.2}}
 const g=q.gd>0?q.gk:0,u=g?1-q.gd/q.g0:0,b=S(u*PI),ex=x.mo||0,m1=g==1?1:g==3?.55+.45*K(u*PI*6):0,t1=g==3?max(0,S(u*PI*6))*.16*b:g==4?.34*b:0;
 q.mo=mix(q.mo,max(ex*.75,tk,t1),min(1,dt*18));q.mg=mix(q.mg,ex||tk>.05?1-min(1,max(ex,tk)*1.4):m1,min(1,dt*9));q.wi=mix(q.wi,max(x.wi||0,g==2?.75:0)-(g==1?.22:0),min(1,dt*7));
 const c=max(S(q.k*PI)**.7,q.sq*.8,q.me=mix(q.me||0,x.me||0,min(1,dt*7)));this.eyes.scale.y=1-.9*c;this.lash.scale.set(1+q.wi*.13+.012*S(q.ph*1.3)-q.mo*.10,.02+cl(q.mo*1.15,0,1),.02+q.mg);this.mouth.scale.y=1+q.wi*.62+.05*S(q.ph*.9);this.brow.position.y=q.by+q.br*.013+(g==2?.003*b:0)-.004*c};
const rigStep=Rig.prototype.step;Rig.prototype.step=function(dt,ph){rigStep.call(this,dt,ph);this.face(dt)};
// tangan kanan ditarik ke tengah badan biar tangan kiri nyampe ke gagang / engkol
const _t=V3(),_tp=V3();function center(rig,yaw,w){if(w<=.01)return;rig.haR.getWorldPosition(_t);_t.x-=(K(yaw)*.33-S(yaw)*.1)*w;_t.z-=(-S(yaw)*.33-K(yaw)*.1)*w;_tp.set(K(yaw)*.9-S(yaw)*.3,-1,-S(yaw)*.9-K(yaw)*.3);reach(rig,'R',_t,_tp,min(1,w*4))}
