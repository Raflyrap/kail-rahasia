// ===== karakter bongkar pasang: katalog dan penggabungan bagian jadi satu mesh =====
const RBN={m:['Mohawk','Messy','Mullet','Undercut','Gimbal'],f:['Panjang Terurai','Bergelombang','Bob','Ponytail','Twin Tail','Kuncir Ombak','Kepang Pita']},KRAR=[0,1,2,3,4],WHG=[0,900,9000,60000,350000],LIMN={n:'Limited',c:'#ff9a3d'};
// k: kunci di tampilan, t: judul, m: awalan model, L: isi. x = bisa dilepas
const KSL=[
{k:'sk',g:0,t:'Kulit',n:['Gading','Langsat','Madu','Sawo Matang','Kopi'],c:['#fbd9ca','#f0c3a8','#dda581','#b97c58','#7c523b']},
{k:'rb',g:0,t:'Rambut',m:'rb',n:RBN.m},
{k:'mt',g:0,t:'Mata',m:'mt',n:['Biasa','Sayu','Tajam','Sipit','Besar']},
{k:'bl',g:0,t:'Bola Mata',m:'bl',r:1,n:['Biasa','Bening','Embun','Senja','Permata']},
{k:'al',g:0,t:'Alis',m:'al',n:['Biasa','Rapi','Tipis','Tebal','Lengkung','Lurus','Tegas','Silet','Silet Dobel','Lebat']},
{k:'ml',g:0,t:'Mulut',m:'ml',n:['Kalem','Senyum','Bibir Penuh','Manyun','Nyengir','Melet','Gingsul','Ketawa','Kucing','Sinis']},
{k:'pp',g:0,t:'Pipi',m:'pp',n:['Merona','Polos','Bulat','Tirus','Terik','Bintik','Jerawat','Lesung Pipi','Tahi Lalat','Plester']},
{k:'wj',g:0,t:'Wajah',m:'wj',n:['Oval','Bulat','Kotak','Lancip','Panjang','Hati','Wajik','Tirus']},
{k:'bj',g:1,t:'Baju',m:'bj',r:1,n:['Baju Pantai','Kemeja Garis','Rompi Lapangan','Setelan Jas','Jaket Badai']},
{k:'cl',g:1,t:'Celana',m:'cl',r:1,n:['Celana Pantai','Celana Pendek','Jeans Hitam','Celana Bahan','Celana Badai']},
{k:'rk',g:1,t:'Rok',m:'rk',r:1,f:1,n:['Sarung Pantai','Rok Kembang','Rok Denim','Rok Sisik','Rok Cahaya']},
{k:'sp',g:1,t:'Sepatu',m:'sp',r:1,n:['Sandal Pantai','Sepatu Gunung','Sepatu Kulit','Pantofel','Sneaker Cahaya']},
{k:'tp',g:1,t:'Topi',m:'tp',r:1,x:1,n:['Topi Anyam','Topi Ember','Topi Kapten','Mahkota Karang','Ubur Cahaya']},
{k:'ts',g:1,t:'Tas',m:'ts',r:1,x:1,n:['Ransel Pancing','Tas Kodok','Peti Harta','Cangkang Laut','Sayap Manta']},
{k:'tg',g:2,t:'Tangan',m:'tg',r:1,x:1,n:['Gelang Tali','Jam Selam','Jam Emas','Gelang Karang','Jam Pusaran']},
{k:'kc',g:2,t:'Kacamata',m:'kc',r:1,x:1,n:['Kacamata Bulat','Kacamata Senja','Masker Selam','Topeng Karang','Visor Neon']},
{k:'lh',g:2,t:'Kalung',m:'lh',r:1,x:1,n:['Syal','Kalung Kerang','Medali Juara','Kalung Taring','Bola Pusaran']}],
KS={},KRB=['#2b2127','#5a3522','#c9a05a','#c4c8d0','#2f7fc0'],KRBN=['Hitam','Cokelat','Pirang','Perak','Biru Laut'],KMT=['#6a3a1c','#1f1a1c','#2f7a4a','#2f78c4','#8a4fd0'],KMTN=['Cokelat','Hitam','Hijau','Biru','Ungu'],KPP=['#ff9aa0','#ffb184','#ff8d74','#d9809f','#f2686c'],KPPN=['Merah Muda','Persik','Koral','Beri','Merah'],KPT=['#ed2b1a','#ff86ae','#3a7be0','#2b2632','#f4f0ec'],KPTN=['Merah','Merah Muda','Biru','Hitam','Putih'],pakePita=(l,c)=>c=='f'&&l.rb==6;
// warna: 0-4 pilihan cepat, 5 ke atas = warna bebas (5 + kode rgb). wr rambut, wm mata, wa alis, wq pita rambut (cuma Kepang Pita)
const LKW={wr:KRB,wm:KMT,wa:KRB,wp:KPP,wq:KPT,...Object.fromEntries('bj cl rk sp tp ts tg kc lh'.split(' ').map(k=>['w'+k,Array(5).fill('#808080')]))},LKO='sk rb wr mt wm al ml wj bj cl rk sp tp ts tg kc lh'.split(' '),wrna=(k,v)=>v<5?LKW[k][v]:'#'+(v-5).toString(16).padStart(6,'0'),wrNo=h=>5+parseInt(h.slice(1),16);
KSL.forEach(q=>{KS[q.k]=q;q.p=q.r?(q.n.length>5?[...WHG,1500000]:WHG).map((g,i)=>Math.round(g*({bj:1.4,ts:1.2,tp:1.2}[q.k]||(q.g==2?.7:1))/50)*50):null});
// tampilan awal cowo dan cewe. -1 = nggak dipakai, wr = warna rambut, wm = warna mata. Cewe: rk >= 0 berarti pakai rok
const LK0={m:{sk:0,rb:1,wr:0,mt:0,wm:0,al:0,ml:0,wj:0,bj:0,cl:0,rk:-1,sp:0,tp:0,ts:0,tg:-1,kc:-1,lh:-1,wa:0,bl:0,wq:0,wbj:0,wcl:0,wrk:0,wsp:0,wtp:0,wts:0,wtg:0,wkc:0,wlh:0,pp:0,wp:0},f:{sk:0,rb:1,wr:0,mt:0,wm:0,al:0,ml:0,wj:0,bj:0,cl:0,rk:0,sp:0,tp:0,ts:0,tg:-1,kc:-1,lh:-1,wa:0,bl:0,wq:0,wbj:0,wcl:0,wrk:0,wsp:0,wtp:0,wts:0,wtg:0,wkc:0,wlh:0,pp:0,wp:0}},LKK=Object.keys(LK0.m),
lkFix=(o,c)=>{const r={...LK0[c]};if(o&&typeof o=='object')for(const k of LKK){const v=o[k],x=k=='rk'?c=='f':KS[k]&&KS[k].x;if(Number.isInteger(v)&&v<(k=='wp'?5:LKW[k]?0x1000005:k=='rb'?RBN[c].length:KS[k].n.length)&&v>=(x?-1:0))r[k]=v<5&&k.length>2?0:v}if(c!='f')r.rk=-1;return r},
LKB=LKK.filter(k=>!LKW[k]&&k!='pp'),lkStr=(l,c)=>c+LKB.map(k=>l[k]<0?'x':l[k]).join('')+['wr','wm','wa'].map(k=>wrna(k,l[k]).slice(1)).join('')+'bj cl rk sp tp ts tg kc lh'.split(' ').map((k,i)=>l['w'+k]>4&&l[k]>=0&&l[k]<4?'abcdefghi'[i]+wrna('w'+k,l['w'+k]).slice(1):'').join('')+(l.pp||l.wp?'j'+l.pp+l.wp:'')+(l.wq&&pakePita(l,c)?'k'+wrna('wq',l.wq).slice(1):''),lkPar=s=>{if(typeof s!='string')return null;const o={};if(/^[mf][0-9x]{16}[0-9a-f]{18}([a-i][0-9a-f]{6}){0,9}(j[0-9][0-4])?(k[0-9a-f]{6})?$/.test(s)){const p=s.indexOf('k');if(p>0){o.wq=wrNo('#'+s.slice(p+1));s=s.slice(0,p)}const j=s.indexOf('j');if(j>0){o.pp=+s[j+1];o.wp=+s[j+2];s=s.slice(0,j)}for(let i=35;i<s.length;i+=7)o['w'+'bj cl rk sp tp ts tg kc lh'.split(' ')['abcdefghi'.indexOf(s[i])]]=wrNo('#'+s.substr(i+1,6));LKB.forEach((k,i)=>o[k]=s[i+1]=='x'?-1:+s[i+1]);['wr','wm','wa'].forEach((k,i)=>o[k]=wrNo('#'+s.substr(17+i*6,6)));return lkFix(o,s[0])}if(!/^[mf][0-4x]{17}$/.test(s))return null;LKO.forEach((k,i)=>o[k]=s[i+1]=='x'?-1:+s[i+1]);return lkFix(o,s[0])};
const hx3=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)),HB={m:[2.36,1.98],f:[2.30,1.92]},lkTop=(l,c)=>HB[c][0]-HB[c][1]+.2+(c=='m'&&l.rb==0&&l.tp<0?.16:0)+(l.tp<0?0:[.13,.1,.1,.08,.14][l.tp]);
// penjaga toko
const KPL={sk:3,rb:3,wr:0,mt:1,wm:1,al:1,ml:1,wj:2,bj:2,cl:2,rk:-1,sp:2,tp:1,ts:-1,tg:1,kc:-1,lh:-1,wa:0,bl:0};
const part=(k,i,c)=>KS[k].m+i+c,has=n=>!!MD.g[n];
// t: s = kulit, h = rambut, e = mata, a = alis. Bagian ganda (baju + kulit yang kelihatan) diambil kalau ada
function lkParts(l,c){const L=[['kpl'+c,'s'],[part('rb',l.rb,c),'h']],rk=c=='f'&&l.rk>=0;const two=n=>{L.push([n]);if(has(n+'x'))L.push([n+'x']);if(has(n+'s'))L.push([n+'s','s'])};two(part('bj',l.bj,c));if(rk){two(part('rk',l.rk,c));L.push(['kaki'+c,'s'])}else two(part('cl',l.cl,c));for(const k of['sp','tp','ts','tg','kc','lh'])if(l[k]>=0){const n=part(k,l[k],c);L.push([n]);if(has(n+'s'))L.push([n+'s','s'])}return L}
// kulit di tekstur rata-rata .88, rambut .62
// arah helai tiap titik rambut (dari akar ke ujung), buat kilau
function arahHelai(P,U,I,O,o){const n=P.length/3,A=new Float32Array(n*3);for(let i=0;i<I.length;i+=3){const a=I[i],b=I[i+1],c=I[i+2],u1=U[b*2]-U[a*2],u2=U[c*2]-U[a*2],v1=U[b*2+1]-U[a*2+1],v2=U[c*2+1]-U[a*2+1],d=u1*v2-u2*v1;if(!d)continue;const s=d>0?1:-1;for(let j=0;j<3;j++){const e=((P[c*3+j]-P[a*3+j])*u1-(P[b*3+j]-P[a*3+j])*u2)*s;A[a*3+j]+=e;A[b*3+j]+=e;A[c*3+j]+=e}}for(let i=0;i<n;i++){const q=i*3,l=hyp(hyp(A[q],A[q+1]),A[q+2])||1;for(let j=0;j<3;j++)O[(o+i)*3+j]=A[q+j]/l*127}}
const rakit=(L,l)=>tuntas(rakitG(L,l));
function*rakitG(L,l){let IL;const A=L.map(q=>[G(q[0]),q[1],q[0]]);let n=0,f=0;for(const[g]of A){n+=g.attributes.position.count;f+=g.index.count}const P=new Float32Array(n*3),N=new Int8Array(n*3),C=new Uint8Array(n*3),X=new Uint8Array(n*2),J=new Uint8Array(n*4),W=new Uint8Array(n*4),U=new Uint16Array(n*2),I=n<65536?new Uint16Array(f):new Uint32Array(f);let o=0,u=0,hr0=null,GK=null;const TG=new Int8Array(n*3),SX=[],KN=new Uint8Array(n*4),KT=new Uint8Array(n*4),PS=yield*pasangG(l,L[0][0].slice(-1));const c=L[0][0].slice(-1),sk=hx3(KS.sk.c[l.sk]).map(v=>v/255/.9),hr=hx3(wrna('wr',l.wr)).map(v=>v/255*1.25),ab=hx3(wrna('wa',l.wa)).map(v=>v/255),em=hx3(wrna('wm',l.wm)),hat=l.tp>=0&&!(c=='f'&&l.tp==0),mk=l.tp==3,K0=MD.a.k[c],ht=K0.eye[1]+([.12,.1,.12,.11,.12][l.tp]||0);
for(const[g,t,nm]of A){yield;const a=g.attributes,m=a.position.count,q0=o*3;P.set(PS.P[nm]||a.position.array,q0);N.set(a.normal.array,q0);C.set(a.color.array,q0);X.set(a.fx.array,o*2);J.set(a.skinIndex.array,o*4);W.set(a.skinWeight.array,o*4);U.set(a.uv.array,o*2);
if(BSP.test(nm)){yield;bsInfo(nm);yield;bsIsi(nm,l,C,o,KN,KT);yield}const T=t=='s'?sk:t=='h'?hr:t=='a'?ab:null;if(T)for(let i=0;i<m*3;i++)if(t!='h'||X[o*2+(i/3|0)*2+1]<64)C[q0+i]=min(255,C[q0+i]*T[i%3]);if(t=='h'){GK=l.rb>4?new Uint8Array(m):null;const pt=l.wq&&pakePita(l,c)?hx3(wrna('wq',l.wq)):null,tr=pt&&pt[0]*.3+pt[1]*.59+pt[2]*.11>165;for(let i=0;i<m;i++){const x=(o+i)*2+1,y=q0+i*3;if(GK)GK[i]=X[x];if(pt&&X[x]>63){if(C[y+1]>200){if(tr){C[y]=96;C[y+1]=150;C[y+2]=214}}else{const g=C[y]/237;for(let k=0;k<3;k++)C[y+k]=min(255,pt[k]*g)}}X[x]=0}}// fx.y di rambut baru: +64 = pita, nggak ikut warna rambut; sisanya kelompok gerak (rambut.js). Pita terang = saljunya biru

// bentuk kepala. Kacamata ikut dipas-in
if(nm=='kpl'+c){yield;const w=kepala(c,l.wj);yield;P.set(w.P,q0);N.set(w.N,q0);U.set(w.U,o*2)}else if(/^kc/.test(nm)){const q=WJL[l.wj]||WJL[0];for(let i=0;i<m;i++)P[q0+i*3]*=wjS(q,P[q0+i*3+1]-K0.eye[1])}
// muka: fx.x penuh = kulit yang dicat mata dan mulut (muka.js). Warna iris dan pilihan bentuknya dititip di jatah kain
if(nm=='kpl'+c)for(let i=0;i<m;i++)if(J[(o+i)*4]==3){const z=(o+i)*4;X[(o+i)*2]=255;X[(o+i)*2+1]=0;KT.set([em[0],em[1],em[2],l.mt+(c=='f'?5:0)],z);TG.set(ab.map(v=>v*127),(o+i)*3);KN.set([0,l.al+12*(l.pp||0),l.ml,l.bl+8*(l.wp||0)],z)}
// bunga ditempel ke rambut yang lebih ramping
if(nm=='tp0f'&&l.rb>4){const d=l.rb==5?[.012,-.006,-.009]:[.036,-.012,-.020];for(let i=0;i<m*3;i++)P[q0+i]+=d[i%3]}
yield;
// rambut dirapatkan ke kepala kalau pakai topi, biar nggak nembus
if(t=='h'&&hat){const zc=.026,Hx=mk?.30:.274,Hz=mk?.322:.296,tp=K0.H+(mk?.05:.006);for(let i=0;i<m;i++){const q=q0+i*3;if(P[q+1]>ht-.12){X[(o+i)*2]*=.25;const yb=P[q+1]+(P[q+2]-zc)*-.09,k0=cl((yb-ht+.1)/.1),k=k0*k0*(3-2*k0),u=cl((yb-ht)/(tp-ht)),dm=sqrt(1-u*u*.8),e=hyp(P[q]/Hx,(P[q+2]-zc)/Hz)/dm;if(e>1){const w=mix(1,1/e,k);P[q]*=w;P[q+2]=zc+(P[q+2]-zc)*w}if(P[q+1]>tp-.005)P[q+1]=tp-.005}}}
if(t!='s'&&SECN.test(nm)){for(let i=0;i<m;i++)TG[q0+i*3]=127;SX.push([u,g.index.array.length])}
if(t=='h'&&/^rb/.test(nm))hr0=yield*rbRigG(P,X,J,W,o,o+m,hat?ht:0,yield*petaBadanG(A,PS.P),GK),hr0.lg=l.bj==2||l.bj==3?1.25:l.bj==4?1.15:1,KN.fill(0,o*4,(o+m)*4);if(t=='h'&&/^rb/.test(nm))for(let i=o;i<o+m;i++){KN[i*4+1]=255;if(l.rb>4)KN[i*4+2]=255}// rambut lembaran: garis helainya lebih halus, warna terang tetap terang

yield;if(t=='h'&&/^rb/.test(nm))arahHelai(a.position.array,a.uv.array,g.index.array,TG,o);
const h=g.index.array;for(let i=0;i<h.length;i++)I[u+i]=h[i]+o;if(PS.K[nm])for(const i of PS.K[nm])I[u+i+1]=I[u+i+2]=I[u+i];if(t=='s'&&l.rk>=0&&PS.hem){const Y=a.position.array,A1=a.skinIndex.array,V=i=>Y[i*3+1]>PS.hem+.10&&Y[i*3+1]<1.12&&[0,10,11,13,14].includes(A1[i*4]);for(let i=0;i<h.length;i+=3)if(V(h[i])&&V(h[i+1])&&V(h[i+2]))I[u+i+1]=I[u+i+2]=I[u+i]}o+=m;u+=h.length}
// segitiga versi irit ditaruh di belakang daftar yang lengkap. Yang aslinya disembunyiin di balik baju ikut dibuang
let fl=0;{const Z=[];let o=0,u=0;for(const[g,t,nm]of A){yield;const m=g.attributes.position.count,h=g.index.count,q=LOD[nm]||g.index.array,s=new Uint8Array(m);for(let i=u;i<u+h;i+=3)if(I[i+1]!=I[i+2]||I[i]!=I[i+1])s[I[i]-o]=s[I[i+1]-o]=s[I[i+2]-o]=1;for(let i=0;i<q.length;i+=3)if(s[q[i]]&&s[q[i+1]]&&s[q[i+2]])Z.push(q[i]+o,q[i+1]+o,q[i+2]+o);o+=m;u+=h}fl=Z.length;const B=new I.constructor(f+fl);B.set(I);B.set(Z,f);IL=B}
yield;const g=new T3.BufferGeometry(),S1=(k,a,z,nn)=>g.setAttribute(k,new T3.BufferAttribute(a,z,nn));S1('position',P,3);S1('normal',N,3,true);S1('color',C,3,true);S1('fx',X,2,true);S1('skinIndex',J,4);S1('skinWeight',W,4,true);S1('uv',U,2,true);S1('tg',TG,3,true);S1('kn',KN,4,true);S1('kt',KT,4,true);g.setIndex(new T3.BufferAttribute(IL,1));g.setDrawRange(0,f);g.lod=[f,fl];g.hr=hr0;if(SX.length){const z=new I.constructor(SX.reduce((a,q)=>a+q[1],0));let j=0;for(const[a,b]of SX){z.set(I.subarray(a,a+b),j);j+=b}const s=new T3.BufferGeometry();s.attributes=g.attributes;s.setIndex(new T3.BufferAttribute(z,1));g.sg=s;g.addEventListener('dispose',()=>s.dispose())}return g}
// seberapa lengkap set Secret-nya: 0 = nggak pakai, 1 = penuh. Aksesoris dihitung setengah
const secK=l=>{let n=0;for(const k of['bj','sp','tp','ts'])n+=l[k]==4;n+=(l.rk>=0?l.rk:l.cl)==4;for(const k of['tg','kc','lh'])n+=(l[k]==4)*.5;return n?min(1,.2+.16*n):0};
// disimpan per tampilan; yang lama dan nggak kepakai dibuang
const BSP=/^(bj|cl|rk|sp|tp|ts|tg|kc|lh)[0-3][mf]x?$/,LKC=new Map(),lkTaruh=(k,g)=>{LKC.set(k,g);if(LKC.size>24)for(const[q,h]of LKC){if(h.u>0||h==g)continue;h.dispose();LKC.delete(q);if(LKC.size<=16)break}return g};
function lookG(l,c){const k=lkStr(l,c);let g=LKC.get(k);if(g)LKC.delete(k);else g=rakit(lkParts(l,c),l);return lkTaruh(k,g)}
// badan pemain lain: satu orang sekali jalan, dicicil beberapa milidetik per frame. true = udah jadi, tinggal dipakai
const LKN={k:'',g:null,n:0,mx:0};
function lookSiap(l,c){const k=lkStr(l,c);if(LKC.has(k))return true;if(!LKN.g){LKN.k=k;LKN.g=rakitG(lkParts(l,c),l)}return false}
function lookStep(raw){if(!LKN.g)return;const t=performance.now(),b=cl(raw*200,4,12);try{for(;;){const a=performance.now(),r=LKN.g.next();LKN.mx=max(LKN.mx,performance.now()-a);if(r.done){LKN.g=null;LKN.n++;if(!LKC.has(LKN.k))lkTaruh(LKN.k,r.value);else r.value.dispose();return}if(performance.now()-t>b)return}}catch(e){LKN.g=null;console.error(e)}}
const wearG=(m,g)=>{if(m.geometry==g)return;if(m.geometry&&m.geometry.u)m.geometry.u--;g.u=(g.u||0)+1;m.geometry=g};
