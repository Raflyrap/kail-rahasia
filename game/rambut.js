// ===== rambut lentur: 8 untai x 3 ruas tulang, ketinggalan waktu badan gerak, ngayun, ketiup angin =====
const HS=8,HK=3,HB0=21,_una=new T3.Vector3(),_unb=new T3.Vector3(),_unc=new T3.Vector3(),_unq=new T3.Quaternion(),_unr=new T3.Quaternion(),_unp=new T3.Quaternion(),_uns=new T3.Vector3(),_unm=new T3.Matrix4();
// peta badan: sejauh mana baju, tas, kalung menonjol di tiap arah dan tinggi (pose dasar). Rambut selalu di luar peta ini
const BNA=48,BNY=48,BY0=.70,BYS=.025,BZC=.0;
function*petaBadanG(A,PK){const M=new Float32Array(BNA*BNY);for(const[g,t,nm]of A){if(!/^(bj|cl|rk|ts|lh|badan|kaki|tb)/.test(nm)&&t!='s')continue;if(/^kpl/.test(nm))continue;yield;const a=g.attributes,P=PK[nm]||a.position.array,J=a.skinIndex.array,W=a.skinWeight.array,I=g.index.array,tas=/^ts/.test(nm),n=P.length/3,R=new Float32Array(n),Y=new Float32Array(n),H=new Float32Array(n);
  for(let i=0;i<n;i++){const x=P[i*3],z=P[i*3+2]-BZC;let l=0,kp=0;for(let k=0;k<4;k++){const j=J[i*4+k];if(j>4&&j<10&&j!=7)l+=W[i*4+k];if(j==3)kp+=W[i*4+k]}Y[i]=P[i*3+1];R[i]=l>90||kp>90&&t=='s'||Y[i]<BY0||Y[i]>1.72?-1:sqrt(x*x+z*z);if(R[i]>(/^ts4/.test(nm)?.33:tas?.62:.5))R[i]=-1;H[i]=atan2(x,z)/(2*PI)*BNA}
  const isi=(h,y,r)=>{const u=((floor(h+.5)%BNA)+BNA)%BNA,v=floor((y-BY0)/BYS+.5);if(v>=0&&v<BNY&&M[v*BNA+u]<r)M[v*BNA+u]=r};
  for(let q=0;q<I.length;q+=3){if(q%768==0)yield;const i=I[q],j=I[q+1],k=I[q+2];if(R[i]<0||R[j]<0||R[k]<0)continue;for(const[e,f]of[[i,j],[j,k],[k,i]]){let d=H[f]-H[e];d-=Math.round(d/BNA)*BNA;const m=min(8,Math.ceil(max(abs(d),abs(Y[f]-Y[e])/BYS))+1);for(let s=0;s<m;s++){const t=s/m;isi(H[e]+d*t,Y[e]+(Y[f]-Y[e])*t,R[e]+(R[f]-R[e])*t)}}}}
 // landai: di atas tonjolan rambut melebar pelan, di bawahnya jatuh hampir lurus, ke samping membulat
 const kr=.030,O=M.slice();for(let c=0;c<2;c++){yield;for(let v=0;v<BNY;v++)for(let q=0;q<2;q++){for(let u=0;u<BNA*2;u++){const a=q?(BNA*2-u)%BNA:u%BNA,b=(a+(q?1:BNA-1))%BNA;O[v*BNA+a]=max(O[v*BNA+a],O[v*BNA+b]-kr)}}
  for(let u=0;u<BNA;u++){for(let v=1;v<BNY;v++)O[v*BNA+u]=max(O[v*BNA+u],O[(v-1)*BNA+u]-.026);for(let v=BNY-2;v>=0;v--)O[v*BNA+u]=max(O[v*BNA+u],O[(v+1)*BNA+u]-.007)}}
 return O}
function petaBaca(F,x,y,z){const v=(y-BY0)/BYS;if(v>=BNY-1)return 0;const w=max(0,v),v0=floor(w),t=w-v0,h=atan2(x,z-BZC)/(2*PI)*BNA+BNA,u0=floor(h),s=h-u0,a=u0%BNA,b=(a+1)%BNA,p=v0*BNA,q=p+BNA;return(F[p+a]*(1-s)+F[p+b]*s)*(1-t)+(F[q+a]*(1-s)+F[q+b]*s)*t}
// lapisan rambut yang kependem dirapatkan ke luar peta, urutan lapisnya tetap
function rambutLuar(P,a,b,F){for(let i=a*3;i<b*3;i+=3){const x=P[i],z=P[i+2]-BZC,r=sqrt(x*x+z*z),f=petaBaca(F,x,P[i+1],P[i+2]);if(f<.02||r<.02||r>f+.06)continue;const n=f+.014+.046*Math.exp((r-f-.06)/.16),k=max(1,n/r);P[i]=x*k;P[i+2]=BZC+z*k}}
// peta dan lengan dititip di sisa tekstur tulang, jadi tiap orang punya petanya sendiri tanpa nambah gambar
const PTO=200,PTL=PTO+BNA*BNY/4;function petaPasang(s){const n=32;s.boneMatrices=new Float32Array(n*n*4);s.boneTexture=new T3.DataTexture(s.boneMatrices,n,n,T3.RGBAFormat,T3.FloatType);s.boneTextureSize=n}
// rambut baru punya kelompok gerak sendiri (fx.y): 1 kuncir atau kepang = dua untai disambung jadi 6 ruas, 2/3 lipatan pita, 4/5 juntai pita, sisanya poni (untai 1 dan 7)
const URL0=[0,1,2,3,4,5,6,7].map(s=>[s,-1,0]),untaiBaru=q=>q?[[4,-1,1],[0,4,1],[3,-1,2],[5,-1,2],[2,-1,3],[6,-1,3],[1,-1,4],[7,-1,4]]:[[2,-1,1],[3,2,1],[6,-1,1],[5,6,1],[1,-1,4],[7,-1,4],[0,-1,0],[4,-1,0]];
function*rbBaruG(P,X,J,W,a,b,F0,G){const n=b-a,F=new Float32Array(n),R=new Uint8Array(n),pj=new Float32Array(HS*12),pa=new Float32Array(HS*4),pw=new Float32Array(HS*4);let q=0;for(let v=0;v<n;v++)if((G[v]&63)==2){q=1;break}yield;const ur=untaiBaru(q),sm={};for(const[s,i]of ur)if(i>=0)sm[i]=s;
 for(let v=0;v<n;v++){if(!(v&1023))yield;const i=a+v,g=G[v]&63,x=P[i*3],s=g==1?q?4:x>0?2:6:g>1?[3,5,2,6][g-2]:x>0?1:7,f=min(1,X[i*2]/43)**.7*(g==1?6:3);F[v]=f;R[v]=s;let c=0;for(let k=0;k<4;k++)if(J[i*4+k]==2)c+=W[i*4+k]/255;
  for(let k=max(0,floor(f)-1);k<floor(f)+3;k++){if(k>(g==1?6:3))break;const w=Math.exp(-(((f-k)/.36)**2));if(w<.02||f<.02)continue;const o=k<4?s*4+k:sm[s]*4+k-3;pw[o]+=w;pa[o]+=w*c;for(let j=0;j<3;j++)pj[o*3+j]+=w*P[i*3+j]}}
 for(const[s,i]of ur)for(let k=0;k<4;k++){const o=s*4+k,p=i>=0&&!k?i*4+3:o-1;if(i>=0&&!k||pw[o]<=1){const t=s/HS*2*PI;for(let j=0;j<3;j++)pj[o*3+j]=k||i>=0?pj[p*3+j]-(k&&j==1?.06:0):[S(t)*.28,2.02,.026+K(t)*.28][j];pa[o]=k||i>=0?pa[p]:0}else{for(let j=0;j<3;j++)pj[o*3+j]/=pw[o];pa[o]/=pw[o]}
  if(k){const u=o*3,l=hyp(hyp(pj[u]-pj[u-3],pj[u+1]-pj[u-2]),pj[u+2]-pj[u-1]);if(l<.02)pj[u+1]-=.03}}
 for(let v=0;v<n;v++){if(!(v&1023))yield;const i=a+v,o=i*4,x=F[v],s=R[v];if(x>=.004){const m=(G[v]&63)==1?5:2,k=min(m,floor(x)),w=Math.round(min(1,x-k)*255),t=l=>l<1?3:l<4?HB0+s*HK+l-1:HB0+sm[s]*HK+l-4;J[o]=t(k);W[o]=255-w;J[o+1]=t(k+1);W[o+1]=w;J[o+2]=J[o+3]=W[o+2]=W[o+3]=0}X[i*2]=G[v]>63?0:X[i*2]*.7}
 const mg=new Float32Array(HS*4);if(F0)for(let i=0;i<HS*4;i++){const o=i*3;mg[i]=min(.05,hyp(pj[o],pj[o+2]-BZC)-petaBaca(F0,pj[o],pj[o+1],pj[o+2]))}return{p:pj,a:pa,F:F0,mg,ur}}
// titik rambut dibagi ke untai menurut arah, dan ke ruas menurut kelenturannya (akar 0, ujung 1)
function*rbRigG(P,X,J,W,a,b,ht,F0,G){if(F0)rambutLuar(P,a,b,F0);yield;if(G)return yield*rbBaruG(P,X,J,W,a,b,F0,G);const n=b-a,F=new Float32Array(n),A=new Float32Array(n),zc=.026,pj=new Float32Array(HS*4*3),pa=new Float32Array(HS*4),pw=new Float32Array(HS*4);
 for(let v=0;v<n;v++){if(!(v&1023))yield;const i=a+v,q=i*3;let f=min(1,X[i*2]/43)**.7;if(ht)f*=cl((ht-.05-P[q+1])/.28);F[v]=f;A[v]=(Math.atan2(P[q],P[q+2]-zc)/(2*PI)+1)%1*HS;let c=0;for(let k=0;k<4;k++)if(J[i*4+k]==2)c+=W[i*4+k]/255;const s=Math.round(A[v])%HS;
  for(let k=0;k<4;k++){const d=(f-(k?k/3:.12))/.11,w=Math.exp(-d*d);if(w<.02)continue;const o=s*4+k;pw[o]+=w;pa[o]+=w*c;for(let j=0;j<3;j++)pj[o*3+j]+=w*P[q+j]}}
 for(let s=0;s<HS;s++){for(let k=0;k<4;k++){const o=s*4+k;if(pw[o]>2){for(let j=0;j<3;j++)pj[o*3+j]/=pw[o];pa[o]/=pw[o]}else{const t=s/HS*2*PI;for(let j=0;j<3;j++)pj[o*3+j]=k>1?2*pj[(o-1)*3+j]-pj[(o-2)*3+j]:k?pj[(o-1)*3+j]+[S(t)*.03,-.1,K(t)*.03][j]:[S(t)*.28,2.02,zc+K(t)*.28][j];pa[o]=k?pa[o-1]:0}}
  // ruas yang kependekan dipanjangin dikit biar arahnya jelas
  for(let k=1;k<4;k++){const o=(s*4+k)*3,l=hyp(hyp(pj[o]-pj[o-3],pj[o+1]-pj[o-2]),pj[o+2]-pj[o-1]);if(l<.035)pj[o+1]-=.04}}
 // untai yang kosong nggak ikut narik tetangganya
 const isi=s=>pw[s*4+1]>2;
 for(let v=0;v<n;v++){if(!(v&511))yield;const i=a+v,o=i*4,x=F[v]*3;if(x<.004){continue}const s0=floor(A[v])%HS,s1=(s0+1)%HS,u=A[v]-floor(A[v]),k=min(2,floor(x)),t=min(1,x-k),e0=isi(s0),e1=isi(s1),us=e0==e1?u*u*(3-2*u):e0?0:1;let r=255;
  [[s0,k,(1-us)*(1-t)],[s0,k+1,(1-us)*t],[s1,k,us*(1-t)],[s1,k+1,us*t]].forEach(([s,l,w],j)=>{const z=j==3?r:min(r,Math.round(w*255));r-=z;J[o+j]=l?HB0+s*HK+l-1:3;W[o+j]=z});X[i*2]*=.7}
 // jarak tiap simpul dari peta di pose dasar: segitu juga yang dijaga pas gerak
 const mg=new Float32Array(HS*4);if(F0)for(let i=0;i<HS*4;i++){const o=i*3;mg[i]=min(.05,hyp(pj[o],pj[o+2]-BZC)-petaBaca(F0,pj[o],pj[o+1],pj[o+2]))}return{p:pj,a:pa,F:F0,mg}}
// kelemasan tiap jenis: w cepat ayun per ruas, z redaman, i seberapa ketinggalan, a angin, b batas tekuk pangkal dan sambungan. 0 rambut lama, 1 kuncir/kepang, 2 lipatan pita, 3 juntai pita, 4 poni
const LEMAS=[{w:[0,13.5,9.5,6.8],z:.2,i:1,a:1,b:[.8,.42]},{w:[0,11.5,9.4,8,6.9,6.1,5.5],z:.14,i:1.35,a:.62,b:[.9,.31]},{w:[0,13,10,8],z:.09,i:2.1,a:1.7,b:[.55,.36]},{w:[0,12,9,7],z:.11,i:1.5,a:1.6,b:[.8,.42]},{w:[0,14,12,10],z:.2,i:.75,a:.7,b:[.4,.25]}];
class Untai{constructor(r){this.r=r;this.g=null;this.R=new Float32Array(HS*12);this.Q=new Float32Array(HS*12);this.D=new Float32Array(HS*12);this.V=new Float32Array(HS*12);this.w=[0,0,0];this.L=new Float32Array(HS*4)}
 ganti(h){this.h=h;this.peta(h.F);this.D.fill(0);this.V.fill(0);this.baru=1;const I=this.r.m.skeleton.boneInverses;for(const[s,i]of h.ur||URL0){let l=i>=0?this.L[i*4+3]:0;this.L[s*4]=l;for(let k=0;k<3;k++){const o=(s*4+k)*3,p=h.p;I[HB0+s*HK+k].makeTranslation(-p[o],-p[o+1],-p[o+2]);l+=hyp(hyp(p[o+3]-p[o],p[o+4]-p[o+1]),p[o+5]-p[o+2]);this.L[s*4+k+1]=l}}}
 peta(F){const M=this.r.m.skeleton.boneMatrices;if(F)M.set(F,PTO*4);else M.fill(0,PTO*4)}
 jalan(dt){const r=this.r,m=r.m,g=m.geometry,h=g.hr;if(!h)return;if(this.g!=g||this.sx!=r.sx){const b=this.g&&this.sx==r.sx;this.g=g;this.sx=r.sx;this.ganti(h)}
  const I=m.skeleton.boneInverses,Hm=r.head.matrixWorld,He=Hm.elements,Ce=r.chest.matrixWorld,R=this.R,Q=this.Q,D=this.D,V=this.V,p=h.p,ih=I[3].elements,ic=I[2].elements,sc=_una.setFromMatrixColumn(Hm,0).length(),L=this.L;
  for(let i=0;i<HS*4;i++){const o=i*3,a=h.a[i];_una.set(p[o]+ih[12],p[o+1]+ih[13],p[o+2]+ih[14]).applyMatrix4(Hm);if(a>.01){_unb.set(p[o]+ic[12],p[o+1]+ic[13],p[o+2]+ic[14]).applyMatrix4(Ce);_una.lerp(_unb,a)}R[o]=_una.x;R[o+1]=_una.y;R[o+2]=_una.z}
  Hm.decompose(_unc,_unq,_uns);_unc.set(0,2.02+ih[13],.026+ih[14]).applyMatrix4(Hm);const up=_una.set(0,1,0).applyQuaternion(_unq),gx=up.x*.3,gy=(up.y-1)*.3,gz=up.z*.3;
  if(dt>0){const jump=this.baru||hyp(R[0]-Q[0],R[2]-Q[2])+abs(R[1]-Q[1])>2.5;this.baru=0;if(jump){D.fill(0);V.fill(0)}
   const n=min(4,Math.ceil(dt*60)),q=dt/n,t=FXU.t.value,wa=cl(FXU.w.value,.8,2.2)*sc,ph=(this.f=this.f||rand()*9);
   for(const[s,ib,jn]of h.ur||URL0)for(let k=1;k<4;k++){const lm=LEMAS[jn],i=s*4+k,o=i*3,l=L[i],Lt=L[s*4+3],w=lm.w[k+(ib>=0?3:0)]*(jn?1:cl(sqrt(.5/Lt),.75,1.5)),z=lm.z,a=s*.45-k*.75,gu=.55+.45*S(t*.7+ph)*S(t*.43+ph*2),A=wa*l*(l<.3?.62:.46)*lm.a*gu;
    // arah angin tetap, kekuatannya naik turun dan merambat dari akar ke ujung
    const e=.45+.55*S(t*2.3+a+ph),tx=A*(e*.95+.22*S(t*4.7+a*2.1)),tz=A*(.35*e+.5*S(t*1.7+a*1.4+ph)),ty=A*(.18+.3*S(t*3.1+a));
    if(!jump)for(let j=0;j<3;j++){const u=cl((R[o+j]-Q[o+j]),-.12*sc*n,.12*sc*n)*(j==1?.55:.52)*lm.i;D[o+j]-=u}
    const T0=tx+gx*l*sc,T1=ty+gy*l*sc,T2=tz+gz*l*sc;for(let c=0;c<n;c++){V[o]+=(w*w*(T0-D[o])-2*z*w*V[o])*q;V[o+1]+=(w*w*(T1-D[o+1])-2*z*w*V[o+1])*q;V[o+2]+=(w*w*(T2-D[o+2])-2*z*w*V[o+2])*q;D[o]+=V[o]*q;D[o+1]+=V[o+1]*q;D[o+2]+=V[o+2]*q}}
   Q.set(R)}
  const F0=h.F,ci=F0&&_unm.copy(Ce).invert().elements,ce=Ce.elements,AL=[];if(F0)for(const[a,b,rr]of[[4,5,.085],[5,6,.075],[7,8,.085],[8,9,.075]]){const p=r.b[a].matrixWorld.elements,q=r.b[b].matrixWorld.elements;const w=rr*sc*(h.lg||1);r.m.skeleton.boneMatrices.set([p[12],p[13],p[14],w*1.12,q[12],q[13],q[14],1],(PTL+AL.length*2)*4);AL.push([p[12],p[13],p[14],q[12]-p[12],q[13]-p[13],q[14]-p[14],w])}
  for(const[s,ib,jn]of h.ur||URL0)for(let k=1;k<4;k++){const o=(s*4+k)*3,b=o-3,sb=ib>=0;if(sb&&k==1){const e=ib*12+9;D[b]=D[e];D[b+1]=D[e+1];D[b+2]=D[e+2]}const l=(L[s*4+k]-L[s*4+k-1])*sc;
   // nggak boleh masuk ke kepala, muka, atau badan
   let nx=R[o]-_unc.x,ny=max(0,R[o+1]-_unc.y),nz=R[o+2]-_unc.z,nl=sqrt(nx*nx+ny*ny+nz*nz)||1;nx/=nl;ny/=nl;nz/=nl;const d=D[o]*nx+D[o+1]*ny+D[o+2]*nz,lo=-.012*sc;if(d<lo){const f=lo-d;D[o]+=nx*f;D[o+1]+=ny*f;D[o+2]+=nz*f;const v=V[o]*nx+V[o+1]*ny+V[o+2]*nz;if(v<0){V[o]-=v*nx;V[o+1]-=v*ny;V[o+2]-=v*nz}}
   // rambut samping nggak nyapu ke depan muka
   if(s!=0&&s!=4){const g=s<4?1:-1,ax=He[0]/sc*g,ay=He[1]/sc*g,az=He[2]/sc*g,d=D[o]*ax+D[o+1]*ay+D[o+2]*az,lo=-(s==1||s==7?.035:.09)*sc;if(d<lo){const f=lo-d;D[o]+=ax*f;D[o+1]+=ay*f;D[o+2]+=az*f;const v=V[o]*ax+V[o+1]*ay+V[o+2]*az;if(v<0){V[o]-=v*ax;V[o+1]-=v*ay;V[o+2]-=v*az}}}
   // badan, baju, tas: simpul ditahan di luar peta (dihitung di ruang dada)
   if(F0){let X=R[o]+D[o],Y=R[o+1]+D[o+1],Z=R[o+2]+D[o+2];
    for(const c of AL){const t=cl(((X-c[0])*c[3]+(Y-c[1])*c[4]+(Z-c[2])*c[5])/(c[3]*c[3]+c[4]*c[4]+c[5]*c[5]||1)),x=X-c[0]-c[3]*t,y=Y-c[1]-c[4]*t,z=Z-c[2]-c[5]*t,d=sqrt(x*x+y*y+z*z);if(d<c[6]&&d>1e-4){const f=(c[6]-d)/d;X+=x*f;Y+=y*f;Z+=z*f}}
    const x=ci[0]*X+ci[4]*Y+ci[8]*Z+ci[12]-ic[12],y=ci[1]*X+ci[5]*Y+ci[9]*Z+ci[13]-ic[13],z=ci[2]*X+ci[6]*Y+ci[10]*Z+ci[14]-ic[14]-BZC,q=sqrt(x*x+z*z),f=petaBaca(F0,x,y,z+BZC);if(f>.02&&q>.01){const e=min(.3,f+h.mg[s*4+k]-q);if(e>0){const u=x/q*e,w=z/q*e;const a=ce[0]*u+ce[8]*w,g=ce[1]*u+ce[9]*w,j=ce[2]*u+ce[10]*w,m=sqrt(a*a+g*g+j*j)||1,v=(V[o]*a+V[o+1]*g+V[o+2]*j)/m;X+=a;Y+=g;Z+=j;if(v<0){V[o]-=v*a/m;V[o+1]-=v*g/m;V[o+2]-=v*j/m}}}
    D[o]=X-R[o];D[o+1]=Y-R[o+1];D[o+2]=Z-R[o+2]}
   // panjang ruas tetap
   let x=R[o]+D[o]-R[b]-D[b],y=R[o+1]+D[o+1]-R[b+1]-D[b+1],z=R[o+2]+D[o+2]-R[b+2]-D[b+2],e=l/(sqrt(x*x+y*y+z*z)||1);x*=e;y*=e;z*=e;
   // tekukan antar ruas dibatasi biar melengkung, bukan patah
   _una.set(R[o]-R[b],R[o+1]-R[b+1],R[o+2]-R[b+2]).normalize();if(k>1||sb)_una.applyQuaternion(_unp);_unb.set(x,y,z).divideScalar(l||1);{const mx=LEMAS[jn].b[k>1||sb?1:0],an=Math.acos(cl(_una.dot(_unb),-1,1));if(an>mx){const u=S(mx)/S(min(an,3.1)),v=K(mx)-u*K(an);_unb.multiplyScalar(u).addScaledVector(_una,v).normalize();x=_unb.x*l;y=_unb.y*l;z=_unb.z*l;V[o]*=.8;V[o+1]*=.8;V[o+2]*=.8}}D[o]=R[b]+D[b]+x-R[o];D[o+1]=R[b+1]+D[b+1]+y-R[o+1];D[o+2]=R[b+2]+D[b+2]+z-R[o+2];
   _una.set(R[o]-R[b],R[o+1]-R[b+1],R[o+2]-R[b+2]).normalize();_unr.setFromUnitVectors(_una,_unb.set(x,y,z).normalize());_unp.copy(_unr);_unr.multiply(_unq);const B=r.hb[s*HK+k-1];B.matrixWorld.compose(_una.set(R[b]+D[b],R[b+1]+D[b+1],R[b+2]+D[b+2]),_unr,_uns)}}}
