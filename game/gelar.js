// ===== title: dipasang satu, didapat dari pencapaian. TOP 1-3 dipinjemin selama masih di papan peringkat =====
// nomor title nggak boleh digeser: disimpan di progres dan dikirim ke pemain lain. 100 = title TOP, angkanya ikut peringkat sekarang
const iniAlb=F=>[F.filter(f=>sv.alb[f.id]).length,F.length],albN=id=>sv.alb[id]?sv.alb[id].n:0,DYID=DY.fish.find(f=>f.sh=='duyung').id,mutBit=()=>{let m=0;for(const k in sv.alb)m|=sv.alb[k].m||0;return m};
const GEL=[ // nomor, nama, syarat, tingkat (0-3), warna, warna 2, hitungan [punya, butuh]
[1,'Pemancing Baru','Tarik ikan pertama',0,'#bfe8ff','#ffffff',()=>[sv.tarik,1]],
[2,'Nelayan Muda','Tarik 100 ikan',0,'#9be8c0','#e9fff2',()=>[sv.tarik,100]],
[3,'Nelayan Tangguh','Tarik 1.000 ikan',1,'#6fd0ff','#d8f4ff',()=>[sv.tarik,1000]],
[4,'Raja Nelayan','Tarik 5.000 ikan',2,'#ffc93d','#fff3b8',()=>[sv.tarik,5000]],
[5,'Legenda Lautan','Tarik 20.000 ikan',3,'#ff8a4a','#ffe98a',()=>[sv.tarik,20000]],
[6,'Penakluk Kelapa','Dapat semua ikan Pulau Kelapa',2,'#8fe36a','#f6ffb8',()=>iniAlb(ISL[0].fish)],
[7,'Penjaga Kabut','Dapat semua ikan Pulau Kabut',2,'#a9c7c0','#f0fff9',()=>iniAlb(ISL[1].fish)],
[8,'Jawara Kawah','Dapat semua ikan Pulau Kawah',2,'#ff7a4a','#ffd9a0',()=>iniAlb(ISL[2].fish)],
[9,'Penguasa Bintang','Dapat semua ikan Pulau Bintang',2,'#b79bff','#f3e6ff',()=>iniAlb(ISL[3].fish)],
[10,'Sahabat Samudra','Dapat semua ikan event Putri Duyung',2,'#4fd8cf','#e4fffb',()=>iniAlb(DY.fish)],
[11,'Penakluk Lautan','Dapat semua ikan di game',3,'#5dffe1','#ff9be0',()=>iniAlb(ALL)],
[12,'Pemikat Duyung','Tangkap 1 Putri Duyung',1,'#ff9fc4','#ffe6f0',()=>[albN(DYID),1]],
[13,'Penakluk Duyung','Tangkap 3 Putri Duyung',2,'#ff6fae','#9ff5ff',()=>[albN(DYID),3]],
[14,'Raja Duyung','Tangkap 10 Putri Duyung',3,'#ff5fa2','#6ff0ff',()=>[albN(DYID),10]],
[15,'Tangan Hoki','Dapat ikan Secret pertama',1,'#5dffe1','#e8fffb',()=>[sv.rk.s||0,1]],
[16,'Pemburu Secret','Dapat 25 ikan Secret',2,'#38e0c8','#b6fff0',()=>[sv.rk.s||0,25]],
[17,'Penguasa Secret','Dapat 200 ikan Secret',3,'#3fb8ff','#7dffe0',()=>[sv.rk.s||0,200]],
[18,'Kolektor Mitos','Kumpulin 20 jenis ikan Mitos',2,'#ff6480','#ffd0d8',()=>[min(20,iniAlb(ALL.filter(f=>f.r==3))[0]),20]],
[19,'Anak Mutan','Dapat ikan bermutasi',1,'#c6ff6a','#f5ffd8',()=>[mutBit()?1:0,1]],
[20,'Profesor Mutasi','Dapat semua jenis mutasi',3,'#b6ff3d','#d08bff',()=>{const m=mutBit();return[MUT.filter((q,i)=>q&&m>>i&1).length,MUT.filter(Boolean).length]}],
[21,'Tenaga Kuli','Tarik ikan 1 ton lebih',1,'#ffb27a','#fff0dc',()=>[min(1000,floor(sv.rk.w||0)),1000]],
[22,'Maxton','Dapat ikan berlabel MAXTON',3,'#ffd257','#ff7a5a',()=>[Object.keys(sv.alb).some(k=>byId[k]&&isMT(byId[k],sv.alb[k].w))?1:0,1]],
[23,'Anak Pantai','Naik ke level 10',0,'#ffe3a0','#ffffff',()=>[min(10,myLv()),10]],
[24,'Penjelajah Pulau','Naik ke level 25',1,'#8dffb0','#eafff0',()=>[min(25,myLv()),25]],
[25,'Suhu Mancing','Naik ke level 50',2,'#d3abff','#fff0ff',()=>[min(50,myLv()),50]],
[26,'Dewa Mancing','Naik ke level 100',3,'#ffd257','#ff9be0',()=>[min(100,myLv()),100]],
[27,'Kolektor Joran','Punya semua pancingan',2,'#7fb8ff','#e6f1ff',()=>[sv.rods.length,RODS.length]],
[28,'Juragan Kapal','Punya semua perahu',2,'#f0a35c','#ffe9cf',()=>[sv.boats.length,BOATS.length]],
[29,'Crazy Rich','Pegang 1.000.000 koin sekaligus',2,'#ffd23a','#fffbe0',()=>[min(1e6,floor(sv.c)),1e6]],
[30,'Sultan','Jadi VIP',3,'#ffcf4a','#fff6d0',()=>[sv.vip?1:0,1]],
[31,'Anak Tongkrongan','Punya 5 teman',1,'#ffa6c9','#fff0f6',()=>[min(5,Object.keys(sv.tm).length),5]],
[32,'Rajin Absen','Klaim hadiah harian 7 kali',0,'#ffb0a0','#fff2ee',()=>[min(7,sv.hr.n||0),7]],
[33,'Nggak Pernah Bolos','Klaim hadiah harian 30 kali',2,'#ff8f8f','#ffe98a',()=>[min(30,sv.hr.n||0),30]]],
GELI=new Map(GEL.map(g=>[g[0],g])),TOPG=[null,[101,'TOP 1','Narik ikan paling banyak'],[102,'TOP 2','Peringkat dua di papan'],[103,'TOP 3','Peringkat tiga di papan']];
// tes: cuma buat owner di panel admin, cuma kelihatan di HP-nya sendiri. 1-3 = TOP, 0 = mati
const JT={t:0,cek:0,baru:{}};
function gelFix(){if(!fin1(sv.tarik)||sv.tarik<0){let n=0;for(const k in sv.alb)n+=sv.alb[k].n||0;sv.tarik=min(n,max(sv.n,0))}sv.tarik=floor(sv.tarik);const o={};for(const g of GEL)if(sv.gelarL&&sv.gelarL[g[0]])o[g[0]]=1;sv.gelarL=o;if(sv.gelar!=100&&!GELI.has(sv.gelar))sv.gelar=0;if(sv.gelarP==100||!GELI.has(sv.gelarP))sv.gelarP=0;if(![1,2,3].includes(sv.topR))sv.topR=0}
function fin1(x){return typeof x=='number'&&isFinite(x)}
const uidK=K=>K?K.slice(0,K.lastIndexOf('/')):'';
const topKu=()=>AD.real?0:PAP.r,gelPunya=i=>i>100?!AD.own&&topKu()==i-100:!!GELI.get(i)&&(AD.own||!!sv.gelarL[i]);
// title yang lagi dipakai: {i, n, cls, gaya}. 100 selalu dicek ke papan, jadi nggak bisa ngaku-ngaku TOP
const gelIsi=(i,top)=>{if(i==100||i>100){const r=i>100?i-100:top;return r>0&&r<4?{i:100+r,n:TOPG[r][1],k:'t'+r}:null}const g=GELI.get(i);return g?{i,n:g[1],k:'g'+g[3],a:g[4],b:g[5]}:null},
gelAku=()=>AD.own&&JT.t?gelIsi(100+JT.t):sv.gelar==100?gelIsi(100,topKu()):gelPunya(sv.gelar)?gelIsi(sv.gelar):null,gelO=o=>gelIsi(o.v?o.v.jl:o.jl||0,PAP.m.get(uidK(o.K))||0),gelKirim=()=>sv.gelar==100?topKu()?100:0:gelPunya(sv.gelar)?sv.gelar:0;
const gelEl=(e,g)=>{e.className='gel'+(g?' '+g.k:'');e.textContent=g?g.i>100?'[ '+g.n+' ]':g.n:'';if(g&&g.a){e.style.setProperty('--a',g.a);e.style.setProperty('--b',g.b)}};
function gelPakai(i){if(i>100)i=100;if(i&&i!=100&&!gelPunya(i))return;sv.gelar=sv.gelar==i?0:i;save();prCpt();snd('ev');if(i&&sv.gelar)buzz(20)}
// tiap dua detik: ada title baru nggak
function gelStep(){if(Date.now()<JT.cek||mode!='play'||tab&&tab!='prf')return;JT.cek=Date.now()+2e3;if(AD.own)return;const L=[];for(const g of GEL)if(!sv.gelarL[g[0]]){const[a,b]=g[6]();if(a>=b){sv.gelarL[g[0]]=1;JT.baru[g[0]]=1;L.push(g)}}
 if(L.length){save();if(L.length==1)toast('Title baru: '+L[0][1]+'. Pasang di Profil',4,L[0][4]);else toast('Kamu dapat '+L.length+' title. Pasang di Profil',4,'#ffd257');snd('win',2);if(tab=='prf')draw()}}
// ===== papan peringkat: tiga pemancing yang paling banyak narik ikan. Pemilik game nggak dihitung =====
const PAP={L:[],m:new Map(),r:0,ok:0,db:null,due:0,n0:null,t0:0,k:'',img:{},kc:'',g:null,cv:null,tx:null};
function papMulai(db){if(!db.papan||PAP.db==db)return;PAP.db=db;db.papan(8,(L,geser)=>{PAP.raw=L;PAP.ok=1;papUrut()})}
function papUrut(){if(!PAP.ok)return;const L=(PAP.raw||[]).filter(q=>q&&typeof q.id=='string'&&fin1(q.n)&&q.n>0).map(q=>({K:q.id,n:floor(q.n),m:nmV(clean(q.m,NMAX)||'Pemancing'),c:typeof q.l=='string'&&q.l[0]=='f'?'f':'m',l:q.l,t:q.t||0})).filter(q=>!AD.id||q.K!=AD.id).sort((a,b)=>b.n-a.n||a.t-b.t).slice(0,3);for(const q of L)q.l=lkPar(q.l)||lkFix(null,q.c);
 PAP.L=L;PAP.m=new Map(L.map((q,i)=>[q.K,i+1]));const r=AD.real?0:PAP.m.get(uid)||0,l=PAP.r;PAP.r=r;NSE.k='';papGambar();
 // baru masuk tiga besar: title-nya langsung kepasang, yang lama diinget. Keluar dari tiga besar: balik ke yang lama
 if(r&&!sv.topR){sv.gelarP=sv.gelar==100?0:sv.gelar;sv.gelar=100}if(!r&&sv.topR&&PAP.ok){if(sv.gelar==100)sv.gelar=sv.gelarP||0;if(mode=='play')toast('Kamu keluar dari tiga besar. Ayo narik lagi',3.5)}
 if(r&&r!=sv.topR&&(!sv.topR||r<sv.topR)){PAP.kabar=r}if(sv.topR!=r){sv.topR=r;save()}if(l!=r&&tab=='prf')draw()}
// nyetor hitungan: paling sering semenit sekali, kenaikannya dibatasi aturan server
async function papTulis(){if(PAP.kabar&&mode=='play'&&!tab&&!cineOn&&!PD.on){const r=PAP.kabar;PAP.kabar=0;banner('Kamu sekarang TOP '+r,['','#ffcf4a','#dfeaff','#ffb077'][r]);snd('win',3)}
 if(!PAP.db||!PAP.ok||!uid||AD.real||!AD.id&&!ADB.ok||AD.id==uid||mode!='play'||!sv.nick||PAP.busy||Date.now()<PAP.due||!(sv.tarik>0))return;const k=[sv.tarik,myNick(),lkStr(myLk(),sv.ch)].join('|');if(k==PAP.k)return;PAP.busy=1;PAP.due=Date.now()+6e4;
 try{const n=await PAP.db.papanTulis({n:sv.tarik,m:myNick(),l:lkStr(myLk(),sv.ch)});if(!(n<sv.tarik))PAP.k=k}catch(e){PAP.due=Date.now()+18e4}PAP.busy=0}
// ----- papannya: tiang kayu, atap, piala, dan gambar tiga besar -----
function papBuat(){const g=new T3.Group(),m=c=>new T3.MeshStandardMaterial({roughness:.75,envMapIntensity:.5,color:new T3.Color(c).convertSRGBToLinear()}),A=m('#8a5630'),Bc=m('#5f3a20'),R1=m('#c24a35'),E=m('#ffc838'),k=(geo,mt,x,y,z,rx=0,ry=0,rz=0)=>{const q=sh(new T3.Mesh(geo,mt));q.position.set(x,y,z);q.rotation.set(rx,ry,rz);g.add(q);return q};
 for(const s of[-1,1]){k(Y(.13,.16,3.5,9),Bc,s*1.95,1.55,0);k(Y(.2,.24,.24,9),A,s*1.95,.12,0);k(new T3.SphereGeometry(.17,12,9),E,s*1.95,3.36,0)}
 k(B(3.9,2.52,.16),A,0,1.95,0);for(const y of[.66,3.24])k(B(4.14,.15,.26),Bc,0,y,.02);
 k(B(2.45,.1,.85),R1,-1.12,3.70,0,0,0,.24);k(B(2.45,.1,.85),R1,1.12,3.70,0,0,0,-.24);k(B(.22,.2,.92),Bc,0,3.99,0);
 // piala
 k(Y(.3,.36,.13,12),Bc,0,4.13,0);k(Y(.06,.1,.24,9),E,0,4.3,0);k(Y(.29,.13,.36,14),E,0,4.58,0);for(const s of[-1,1])k(new T3.TorusGeometry(.13,.035,7,14),E,s*.3,4.6,0);
 const c=PAP.cv=document.createElement('canvas');c.width=768;c.height=512;PAP.tx=new T3.CanvasTexture(c);PAP.tx.encoding=T3.sRGBEncoding;PAP.tx.anisotropy=4;
 PAP.pl=new T3.Mesh(new T3.PlaneGeometry(3.6,2.4),new T3.MeshStandardMaterial({map:PAP.tx,roughness:1,envMapIntensity:.25,color:'#a8a8a8'}));PAP.pl.position.set(0,1.95,.095);g.add(PAP.pl);PAP.g=g;papGambar()}
// tempatnya dicari sendiri: dekat dermaga, nggak nutupin toko, spot foto, atau jalan
function papTaruh(i){if(!PAP.g)papBuat();const a=PIER.a,c=K(a),s=S(a),sf=shopFront();let bk=null,bs=1e9;for(let u=1.5;u<12;u+=.75)for(let v=3.2;v<9.5;v+=.6)for(const q of[-1,1]){const r=Rad(a)-u,x=c*r-s*v*q,z=s*r+c*v*q,sc1=v+u*.7;if(sc1>=bs||shore(x,z)<2.2||hyp(x-SHOPP[0],z-SHOPP[2])<5||hyp(x-sf[0],z-sf[1])<3.6||obs.some(o=>hyp(o.x-x,o.z-z)<o.r+2.3)||GEO.sp[i].some(e=>hyp(x-e.x,z-e.z)<5||segD(x,z,e.x,e.z,e.x+S(e.f)*(e.d+1.5),e.z+K(e.f)*(e.d+1.5))<2.6))continue;bs=sc1;bk=[x,z]}
 if(!bk)return;const[x,z]=bk,p=pierPt(1,0),g=PAP.g;g.rotation.y=atan2(p[0]-x,p[1]-z);const rx=K(g.rotation.y),rz=-S(g.rotation.y);g.position.set(x,min(landH(x,z),landH(x+rx*1.9,z+rz*1.9),landH(x-rx*1.9,z-rz*1.9))-.04,z);PAP.p=[x,z];for(const w of[-1.9,-.95,0,.95,1.9])obs.push({x:x+rx*w,z:z+rz*w,r:.5});sc.add(g);land.push(g)}
function papGambar(){const c=PAP.cv;if(!c)return;const x=c.getContext('2d'),W=c.width,H=c.height,L=PAP.L;for(const q of L){q.k=lkStr(q.l,q.c);if(!PAP.img[q.k]&&mode=='play'){const e=PAP.img[q.k]=new Image();e.onload=papGambar;e.src=potret(q.l,q.c,1)}}
 const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,'#fff4d6');g.addColorStop(1,'#eed7a2');x.fillStyle=g;x.fillRect(0,0,W,H);x.strokeStyle='#26385c';x.lineWidth=7;x.strokeRect(13,13,W-26,H-26);x.fillStyle='#bf3a2b';x.fillRect(16,16,W-32,86);x.textAlign='center';x.textBaseline='middle';x.fillStyle='#fff8e6';x.font='52px G,H,sans-serif';x.fillText('Top 3 Pemancing',W/2,62);
 [[1,.19,0],[0,.5,-22],[2,.81,8]].forEach(([i,u,dy])=>{const q=L[i],X=W*u,R0=i?70:86,Yc=226+dy,C=['#f5b921','#a9bacb','#cf8147'][i];x.save();x.beginPath();x.arc(X,Yc,R0,0,7);x.fillStyle=['#fff0b0','#e9f1f8','#f6d8bd'][i];x.fill();x.clip();const im=q&&PAP.img[q.k];if(im&&im.complete&&im.naturalWidth)x.drawImage(im,X-R0,Yc-R0,R0*2,R0*2);else{x.fillStyle='#26385c44';x.font='70px G,H,sans-serif';x.fillText('?',X,Yc)}x.restore();x.beginPath();x.arc(X,Yc,R0,0,7);x.lineWidth=9;x.strokeStyle=C;x.stroke();
  x.beginPath();x.arc(X,Yc+R0,27,0,7);x.fillStyle=C;x.fill();x.lineWidth=4;x.strokeStyle='#fff8e6';x.stroke();x.fillStyle='#1d2a49';x.font='36px G,H,sans-serif';x.fillText(i+1,X,Yc+R0+1);
  if(!i){x.fillStyle=C;x.strokeStyle='#8a5a10';x.lineWidth=3;x.beginPath();const y=Yc-R0-2;x.moveTo(X-34,y);x.lineTo(X-40,y-34);x.lineTo(X-17,y-17);x.lineTo(X,y-42);x.lineTo(X+17,y-17);x.lineTo(X+40,y-34);x.lineTo(X+34,y);x.closePath();x.fill();x.stroke()}
  x.fillStyle='#1d2a49';let f=i?34:40;const n=q?q.m:'Belum ada';do{x.font=f+'px H,sans-serif';f-=2}while(x.measureText(n).width>232&&f>14);x.fillText(n,X,400);x.fillStyle='#8c2c20';x.font='31px H,sans-serif';if(q)x.fillText(rp(q.n)+' ikan',X,442)});
 x.fillStyle='#5a5140';x.font='22px H,sans-serif';x.fillText('Yang paling banyak narik ikan',W/2,480);PAP.tx.needsUpdate=true}
// ===== aura TOP: yang pertama tebal kayak Joran Rahasia tapi emas, kedua dan ketiga lebih tipis =====
const auT=[null,'vec3(.62,.16,.01),vec3(1.,.60,.07),smoothstep(0.,.5,h)),vec3(1.,.97,.80)','vec3(.16,.24,.44),vec3(.60,.74,.93),smoothstep(0.,.5,h)),vec3(1.,1.,1.)','vec3(.36,.07,.02),vec3(.88,.40,.16),smoothstep(0.,.5,h)),vec3(1.,.87,.70)'].map(q=>q&&`vec3 auW(float h){return mix(mix(${q},smoothstep(.5,1.,h));}`),auWarna=(m,r)=>{m.material.fragmentShader=m.material.fragmentShader.replace(auW,auT[r]);return m};
function topBuat(r){const o={r,R:new Riwayat(),la:auWarna(r==1?laBuat(1.95,5.2,1,.23):laBuat(1.5,3.7,1,.23+r*.2),r),kl:auWarna(klBuat(),r),pt:(r==1?[0,1,2]:[1]).map(i=>auWarna(ptBuat(i),r)),v:V3()};if(r==1){o.lb=auWarna(laBuat(1.6,4.4,1,.71),r);o.bd=krBuat(120,'#ff8a10','#ffe48a',{h:3.4,r:.92,z:1.1})}else o.kl.scale.set(2.7,1,2.7);sc.add(o.la,o.kl,...o.pt);if(o.lb)sc.add(o.lb,o.bd);return o}
function topBuang(o){if(!o)return;for(const m of[o.la,o.lb,o.kl,o.bd,...o.pt])if(m){sc.remove(m);m.material.dispose();if(m.n)m.geometry.dispose()}}
function topJalan(o,p,on,dt,y,kaki){const v=on?o.r==1?1:.78:0;o.R.isi(p,dt);o.la.position.set(p.x,p.y-.12,p.z);laJalan(o.la,o.R,p,v,dt,.1);if(o.lb){o.lb.position.copy(o.la.position);laJalan(o.lb,o.R,p,low<2?v:0,dt,.1,.055)}o.pt.forEach((m,i)=>ptJalan(m,o.R,i<(low>1?1:3)?v:0,dt,T,.05));const k=o.kl.material.uniforms.uK;k.value=mix(k.value,kaki?v:0,1-Math.exp(-dt*4));o.kl.visible=k.value>.01;o.kl.position.set(p.x,y+.07,p.z);if(o.bd){o.bd.position.copy(p);krJalan(o.bd,v,dt,0)}}
let TPA=null;const topNo=g=>g&&g.i>100?g.i-100:0;
function topAku(dt,hid){const r=topNo(gelAku());if(TPA&&r&&TPA.r!=r){topBuang(TPA);TPA=null}if(!r&&!TPA)return;if(!TPA)TPA=topBuat(r);topJalan(TPA,hero.position,!!r&&!hid&&hero.visible&&!st.ht,dt,P.sail?hero.position.y:heroY(),!P.sail);if(!r&&!TPA.la.visible&&!TPA.kl.visible){topBuang(TPA);TPA=null}}
function topTeman(o,dt){const r=topNo(gelO(o));if(o.tp&&o.tp.r!=r){topBuang(o.tp);o.tp=null}if(!r)return;if(!o.tp)o.tp=topBuat(r);topJalan(o.tp,o.g.position,!st.ht,dt,o.g.position.y,!o.v.b)}
// ----- tester di panel admin: nyobain title dan aura TOP di karakter sendiri -----
function drawTes(b){const g=gelAku();b.innerHTML=`<div class="srs adb"><div class="sr">${ic('piala')}<div><b>Coba title TOP</b><span>Sama auranya. Cuma kelihatan di HP kamu, hilang kalau game ditutup</span></div></div><div class="gkl tes">${[1,2,3].map(i=>`<button class="gk t${i}${JT.t==i?' on':''}" data-jt="${i}" aria-pressed="${JT.t==i}"><span class="gn"><b>[ TOP ${i} ]</b></span><span class="gx">${['','Aura emas, paling tebal','Aura perak, tipis','Aura perunggu, tipis'][i]}</span><em>${JT.t==i?ic('check')+'Lagi dicoba':'Coba'}</em></button>`).join('')}</div>${JT.t?'<button class="use" data-jt="0">Matiin tes</button>':''}<h3>Papan peringkat sekarang</h3>${PAP.L.length?PAP.L.map((q,i)=>`<div class="sr"><b class="tno">${i+1}</b><div><b class="tnm"></b><span>${rp(q.n)} ikan</span></div></div>`).join(''):`<p class="sub">${PAP.ok?'Belum ada yang masuk papan.':'Papannya belum kebaca.'}</p>`}</div>`;b.querySelectorAll('.tnm').forEach((e,i)=>e.textContent=PAP.L[i].m)}
