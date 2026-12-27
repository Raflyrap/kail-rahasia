const {sin:S,cos:K,PI,hypot:hyp,max,min,abs,floor,random:rand,atan2,sqrt}=Math,cl=(v,a=0,b=1)=>v<a?a:v>b?b:v,mix=(a,b,t)=>a+(b-a)*t;
let sd=7;const rs=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
// g: taps gampang -> susah. drain = tenaga ikan per detik
const RAR=[{n:'Common',c:'#d5e6ee',w:78,d:.07,z:1,v:20,s:1},{n:'Epic',c:'#c08bff',w:16.4,d:.11,z:.8,v:140,s:1.35},{n:'Legend',c:'#ffc93d',w:4.5,d:.15,z:.62,v:600,s:1.75},{n:'Mitos',c:'#ff6480',w:1,d:.185,z:.48,v:4000,s:2.3},{n:'Secret',c:'#5dffe1',w:.1,d:.22,z:.38,v:50000,s:2.8}];
// pancingan: sp = kecepatan narik (%), lo-hi = kekuatan (kg), lk = luck (+%), mt = peluang mutasi ikan Secret (%), p = tenaga dasar
const RODS=[{n:'Bambu Tua',r:0,g:250,sp:90,lo:5,hi:10,lk:10,mt:2,p:1,c:'#c9a35c'},{n:'Rotan Pantai',r:0,g:25000,sp:105,lo:15,hi:30,lk:25,mt:3,p:1.1,c:'#e2763f'},{n:'Karbon Biru',r:1,g:100000,sp:125,lo:60,hi:120,lk:50,mt:6,p:1.2,c:'#3b8ff0'},{n:'Tulang Ombak',r:1,g:350000,sp:138,lo:250,hi:450,lk:75,mt:10,p:1.35,c:'#e9f6f2'},{n:'Bara Kawah',r:2,g:1000000,sp:150,lo:580,hi:900,lk:110,mt:20,p:1.5,c:'#ff4b2e'},{n:'Rasi Utara',r:3,g:2500000,sp:170,lo:3000,hi:6000,lk:200,mt:30,p:1.7,c:'#a77bff'},{n:'Joran Rahasia',r:4,g:5000000,sp:220,lo:25000,hi:60000,lk:400,mt:45,p:1.9,c:'#4fb4ff'}],SECR=2; // SECR = kelas pancingan paling rendah yang kuat narik Secret
const F=(n,r,sh,a,b,c,lo,hi,...x)=>({n,r,sh,c:[a,b,c],lo,hi,x});
const ISL=[
{n:'Pulau Kelapa',g:0,m:1,d:1,x:'Pantai cerah, cocok buat mulai',sky:['#2f9fe6','#c9f1f5'],sea:['#5fe3d3','#1277b5'],sand:'#f3dca6',grass:'#6cc168',sun:1,hemi:.8,seed:1.2,fish:[
 F('Teri Perak',0,'std','#cfdde6','#ffffff','#7fa3b8',.1,.4),F('Kembung Pantai',0,'std','#3f8fbf','#e9f7ff','#2b6d99',.3,1.2,'stripe'),F('Nila Pasir',0,'round','#d9b06c','#fff0cc','#b07f3c',.5,2),F('Buntal Kelapa',0,'puff','#9a6b42','#fff0d8','#6d4627',.6,2.4),
 F('Kakap Senja',1,'round','#ff7048','#ffd9a0','#d8324a',3,9,'stripe'),F('Pari Layar',1,'ray','#3c6fae','#e6f1ff','#244a80',6,18,'spot'),F('Marlin Fajar',2,'sword','#2a5fd0','#ffd2a8','#ff8a4a',40,120),F('Hiu Karang Emas',2,'shark','#e6ae2e','#fff3c4','#b87a12',50,160),
 F('Naga Ombak',3,'dragon','#18a89a','#d8fff4','#ffd257',200,500,'horn'),F('Raja Kelapa',4,'whale','#4b9a4a','#fff2c9','#7a4c28',900,2500,'palm','crown')]},
{n:'Pulau Kabut',g:1500,m:2.2,d:1.15,x:'Bambu, lentera, dan danau yang sunyi',sky:['#5d7f93','#d3e0dc'],sea:['#8fc9b8','#2c5f6b'],sand:'#a9a894',grass:'#4f8a63',sun:.6,hemi:.85,seed:3.4,fish:[
 F('Lele Kabut',0,'long','#6b7480','#c9d3d6','#444c58',.4,2),F('Mas Lentera',0,'round','#ffa03a','#ffe7a8','#e0662a',.3,1.5),F('Gabus Bambu',0,'std','#5f8a3e','#e4efb8','#3c5f28',.5,3,'stripe'),F('Cumi Embun',0,'squid','#b9e3ea','#f2ffff','#7fb7c6',.2,1),
 F('Koi Purnama',1,'round','#fdf6ea','#ffffff','#e5482f',4,12,'spot'),F('Belut Giok',1,'long','#2fb583','#c9ffe2','#157a58',3,10),F('Arwana Tirai',2,'std','#d23a3a','#ffd9a0','#ffb53d',20,60,'crown'),F('Pari Candi',2,'ray','#8b8f98','#e4e2d5','#5c6068',60,180,'spot','horn'),
 F('Ubur Rembulan',3,'jelly','#e9e4ff','#fff7c9','#a69be8',150,420,'glow'),F('Penunggu Danau',4,'whale','#39505c','#a8c7bd','#ffcf5a',1200,3200,'lamp','horn')]},
{n:'Pulau Kawah',g:12000,m:5,d:1.35,x:'Gunung api aktif, ikannya galak',sky:['#4a2242','#ff9a5c'],sea:['#ffb05c','#5a2a4a'],sand:'#5b4b52',grass:'#77503f',sun:.85,hemi:.7,seed:5.1,fish:[
 F('Teri Bara',0,'std','#ff7a3c','#ffe08a','#c9321f',.2,.8),F('Buntal Arang',0,'puff','#3a3440','#ff9a4a','#ff5a2a',1,4),F('Nila Obsidian',0,'round','#332c44','#8f7ab8','#1f1a2c',1,4),F('Lele Magma',0,'long','#8a2c22','#ffb04a','#ff5a2a',1,5),
 F('Belut Api',1,'long','#ff4a1f','#ffe45c','#ffb02a',6,20,'spike'),F('Hiu Abu',1,'shark','#7a737c','#d9d2d0','#4b454f',30,90),F('Pedang Kawah',2,'sword','#c9262a','#ffcf6a','#3a1c28',70,200,'spike'),F('Cumi Vulkan',2,'squid','#a8203a','#ffb05c','#ff6a2a',60,220,'spot'),
 F('Naga Kawah',3,'dragon','#4a1c28','#ff8a3a','#ffd257',400,1000,'horn','spike'),F('Jantung Gunung',4,'whale','#2a2028','#ff6a2a','#ffcf4a',2000,5000,'spike','crown')]},
{n:'Pulau Bintang',g:80000,m:12,d:1.55,x:'Malam abadi, laut penuh cahaya',sky:['#0b1040','#5b4aa8'],sea:['#4ff0e0','#141a5c'],sand:'#8f94c9',grass:'#3f4f9a',sun:.55,hemi:.75,seed:8.3,night:1,fish:[
 F('Teri Komet',0,'std','#8fe8ff','#ffffff','#5a7bff',.2,1),F('Ubur Neon',0,'jelly','#ff7ad9','#ffe0f7','#7a5cff',.5,3,'glow'),F('Kakap Salju',0,'round','#dff3ff','#ffffff','#7fb4e8',2,7),F('Cumi Orbit',0,'squid','#7a5cff','#d9ceff','#4fe8e0',1,5),
 F('Pari Galaksi',1,'ray','#2c2470','#b89cff','#ff7ad9',20,60,'spot'),F('Marlin Es',1,'sword','#7fd4ff','#f2fdff','#3f7fd9',40,130),F('Paus Aurora',2,'whale','#2f6fae','#a8ffd9','#5dffb0',500,1400),F('Hiu Nebula',2,'shark','#6a3fc0','#ffc4f0','#ff7ad9',200,600,'spot'),
 F('Naga Rasi',3,'dragon','#2438a8','#e6ecff','#ffe98a',900,2400,'horn','glow'),F('Bulan Tenggelam',4,'moon','#fff2b8','#ffffff','#9fb0ff',4000,9999,'crown','glow')]}];
// zona event di laut: 10 ikan sendiri, rahasianya putri duyung. ZN = semua tempat mancing (4 pulau + event)
const EVI=4,DY={n:'Pemburu Putri Duyung',m:9,d:1.45,x:'Kotak di tengah laut, tepat di antara keempat pulau',fish:[
 F('Teri Mutiara',0,'std','#e8d9ea','#ffffff','#c79fd0',.2,.9),F('Kembung Selendang',0,'round','#e0679a','#ffe6ef','#ffc04a',.6,2.4,'stripe'),F('Buntal Kerang',0,'puff','#5fb8c4','#f6fbf4','#e58fb0',.8,3.2),F('Cumi Tirta',0,'squid','#4a86d8','#e6f3ff','#f0a8d0',.6,3),
 F('Kerapu Purnama',1,'round','#3d6fb8','#f3ecff','#ffd98a',8,26,'spot'),F('Belut Sutra',1,'long','#b06fd8','#ffeefc','#5fd8d0',6,22),F('Marlin Trisula',2,'sword','#1f7f8f','#ffeccb','#ff9a6a',90,260,'crown'),F('Hiu Pengawal',2,'shark','#5a5fb0','#e6e9ff','#e8b84a',120,380,'spot'),
 F('Naga Istana Laut',3,'dragon','#a8386f','#ffe9c9','#4fd8cf',500,1300,'horn','glow'),F('Putri Duyung',4,'duyung','#e58f4e','#ffd9a0','#2f8fae',120,300)]},ZN=[...ISL,DY];
// k = nomor model. 50 yang pertama nempel di game, sisanya (LAUT) ada di berkas ikan/ dan nyusul
{let k=0;for(const q of ZN)for(const f of q.fish)f.k=k++;LAUT.forEach((L,p)=>L.forEach(([n,r,sh,lo,hi])=>ISL[p].fish.push({n,r,sh,lo,hi,c:[],x:[],k:k++})))}
const LAUTOK=[0,0,0,0,0],siapF=f=>f.k<50||!!LAUTOK[f.i],siapG=f=>siapF(f)&&!!MD.g['f'+f.k],ALL=ZN.flatMap((q,i)=>q.fish.map(f=>Object.assign(f,{i,id:f.n})));
// perintah admin yang lagi jalan. Kalau global dan server dua-duanya nyala, yang dipakai yang paling gede
const AD={all:{},id:'',own:false,real:false,rl:{},n:0},adS=()=>['server-'+AD.n,'global'],admA=(k,t=Date.now())=>{let b=null;for(const sc of adS()){const a=AD.all[sc]&&AD.all[sc][k];if(a&&t<a.u&&(!b||a.x>b.x))b={...a,sc}}return b},admX=k=>{const a=admA(k);return a?a.x:1},admD=t=>{for(const sc of adS()){const a=AD.all[sc]&&AD.all[sc].d;if(a&&(a.m=='off'||t<a.u))return a}return null};
const ADB={c:null,ok:0,busy:0,q:[],b:{},j:0};
// hoki admin (a) bikin Secret naik lebih kenceng daripada Mitos, biar x1000 kerasa
const odds=(l,a=admX('l'))=>{const w=RAR.map((r,i)=>r.w*[1,l**.5,l**.8,l,l*a**.35][i]),s=w.reduce((a,b)=>a+b);return w.map(x=>x/s)};
// kekuatan: K = [aman, mentok, boleh Secret]. Ikan yang paling ringannya masih di atas mentok nggak bakal nyangkut; Secret butuh pancingan kelas SECR
const kuatD=(r,h)=>{const q=RODS[r],k=1+HOOKS[h].kg/100;return[q.lo*k,q.hi*k,q.r>=SECR]},bisaT=(f,K)=>!K||f.lo<=K[1]&&(f.r<4||K[2]);
// peluang yang beneran dipakai: kelas yang nggak kuat ditarik jatahnya turun ke kelas di bawahnya
const peluang=(il,l,K,a)=>{const o=odds(l,a);for(let r=4;r>0;r--)if(!ZN[il].fish.some(f=>f.r==r&&bisaT(f,K))){o[r-1]+=o[r];o[r]=0}return o};
const roll=(il,l,wm=1,semua=0,K=null)=>{let q=rand(),r=0;const o=peluang(il,l,K);while(r<4&&(q-=o[r])>=0)r++;while(r>0&&!o[r])r--;let c=[];for(;r>=0&&!c.length;r--)c=ZN[il].fish.filter(f=>f.r==r&&(semua||siapF(f))&&bisaT(f,K));r=c[0].r;const f=c[floor(rand()*c.length)],mx=K?K[1]:1e9;
 if(f.hi*wm>mx)wm=min(wm,max(1,mx/f.hi)); // berat ikan nggak pernah lewat batas mentok
 const k=min(1,(mx/wm-f.lo)/(f.hi-f.lo))*rand()**1.7;let w=(f.lo+(f.hi-f.lo)*k)*wm;const p=RAR[r].v*ZN[il].m;if(r==4){if(rand()<MTP&&maxT(f)<=mx)return{f,w:maxT(f),v:Math.round(p*1.65*WMAX)};w=min(w,maxT(f)*.96)}return{f,w,v:Math.round(p*(.75+k*.9)*wm)}};
// peluang senar putus: 0 sampai batas aman, naik pelan sampai 50% di batas mentok
const putusP=(w,K)=>w<=K[0]?0:.5*cl((w-K[0])/(K[1]-K[0]));
// adu tarik: dipakai game dan tes
// v = laju: bar jalan lebih cepat / lambat tanpa bikin ikannya tambah kuat. px = senar putus waktu bar sampai segini
const newFight=(f,p,v=1,px=0)=>({f,p,v,px,k:.36,t:0,b:2+rand()*1.5,bt:0,ul:1,ut:.5,ub:.5,m:.3});
// narik ulur narik ulur: ul = lagi diulur, m = tenaga. Waktu diulur bar hampir diam, dibayar waktu narik, jadi rata-ratanya tetap 1
const ulurN=q=>{if(q.ul){q.ul=0;q.ut=.85+rand()*.55;q.m=1+.7*q.ub/q.ut}else{q.ul=1;q.ub=q.ut=.5+q.f.r*.08+rand()*.3;q.m=.3}},ulurM=q=>q.bt?max(1,q.m):q.m;
const fightTap=q=>{q.k+=.045*q.p*RAR[q.f.r].z*ulurM(q)*q.v};
const fightStep=(q,dt)=>{q.t+=dt;if((q.ut-=dt)<0)ulurN(q);q.b-=dt;if(q.b<0&&q.f.r){q.bt=.8;q.b=2.6+rand()*2}q.bt=max(0,q.bt-dt);q.k-=RAR[q.f.r].d*RAR[q.f.r].z*ZN[q.f.i].d*cl(q.t/.9)*(ulurM(q)+(q.bt?.6:0))*q.v*dt;if(q.px&&q.k>=q.px)return-2;return q.k>=1?1:q.k<=0?-1:0};

// toko bayar pakai koin hasil mancing. Khusus owner semuanya gratis
const cost=g=>AD.own?0:g;
const BAITS=[{id:'cacing',n:'Cacing Tanah',lk:20,mt:0,g:100,c:'#e58a7a'},{id:'udang',n:'Udang Segar',lk:40,mt:1,g:600,c:'#ff9a5c'},{id:'cumi',n:'Cumi Potong',lk:70,mt:2,g:4000,c:'#f3d9ff'},{id:'kunang',n:'Kunang Laut',lk:120,mt:4,g:25000,c:'#b8ff6a'},{id:'mutiara',n:'Mutiara Hitam',lk:200,mt:8,g:120000,c:'#5a4a8c'}],PACK=100,BMAX=9999;
// hoki toko: tiap beli naik satu tingkat dan nambah 1 jam
const BOOST=[{x:1,g:0},{x:2,g:2000},{x:4,g:10000},{x:6,g:40000},{x:8,g:120000},{x:10,g:300000}],HOUR=3600e3;

// kail: l = hoki, w = pengali berat ikan (ikan lebih berat = lebih mahal)
// skill kail: kg = tambahan kekuatan (%), sp = kecepatan, lk = luck, mt = mutasi. w = ikan yang nyangkut lebih gede
const HOOKS=[{n:'Kail Besi',r:0,g:150,kg:0,sp:0,lk:0,mt:0,w:1,c:'#b9c6cf'},{n:'Kail Kuningan',r:0,g:250,kg:10,sp:0,lk:5,mt:1,w:1.15,c:'#d9a94a'},{n:'Kail Duri Karang',r:1,g:2500,kg:25,sp:5,lk:15,mt:2,w:1.4,c:'#a06be0'},{n:'Kail Emas',r:2,g:18000,kg:50,sp:10,lk:30,mt:4,w:1.75,c:'#ffc93d'},{n:'Kail Taring Naga',r:3,g:90000,kg:90,sp:15,lk:50,mt:7,w:2.3,c:'#ff5470'},{n:'Kail Inti Bintang',r:4,g:500000,kg:150,sp:25,lk:80,mt:12,w:3.2,c:'#4fb4ff'}];
// perahu: sp = kecepatan, cap = jumlah orang termasuk pengemudi
const BOATS=[{n:'Sampan Kayu',r:0,g:0,sp:9,cap:1,col:['#8a5a30','#c9935a','#5b9ad0']},{n:'Jukung Layar',r:0,g:800,sp:11.5,cap:2,col:['#2f7fa8','#fff3dc','#e8623c']},{n:'Perahu Naga',r:1,g:8000,sp:14.5,cap:4,col:['#a81f33','#ffd257','#c9364a']},{n:'Kapal Mahkota Karang',r:2,g:45000,sp:18,cap:6,col:['#b87a12','#ffd98a','#ff8a6a']},{n:'Bahtera Sayap Fajar',r:3,g:200000,sp:22,cap:8,col:['#8f2f52','#ffc4d2','#ff6480']},{n:'Kapal Api Samudra',r:4,g:900000,sp:27,cap:12,col:['#0b2f38','#2be0c0','#0f8a80']}];
const WX={hujan:{n:'Hujan',l:2,w:1,g:1500,i:'rain',x:'Air naik, ikan keluar'},badai:{n:'Badai Petir',l:3,w:1.3,g:8000,i:'storm',x:'Gelap, hujan deras, petir'},aurora:{n:'Aurora',l:5,w:1,g:40000,i:'aurora',x:'Langit malam menari'}},WXT=300e3,VIPG=1000000;
[1,1,1.1,1.15,1.3,1.5,2].forEach((w,i)=>RODS[i].w=w);[[1,1],[1.1,1],[1.2,1.1],[1.4,1.2],[1.7,1.4],[2.5,1.8]].forEach(([l,w],i)=>{BOATS[i].l=l;BOATS[i].w=w});
// maxton: batas berat paling mentok tiap ikan Secret. Tiap dapat Secret ada peluang MTP langsung mentok; selain itu selalu di bawahnya
const WMAX=max(...HOOKS.map(q=>q.w))*max(...RODS.map(q=>q.w))*max(...BOATS.map(q=>q.w))*1.3,MTP=.08,maxT=f=>floor(f.hi*WMAX/1000)*1000,isMT=(f,w)=>f.r==4&&w>=maxT(f)-.5;
