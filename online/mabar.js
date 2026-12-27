// ===== server mabar: chat, posisi pemain, suara mic, teman, gift, dan panel admin lewat Firebase Realtime Database =====
// Game-nya dari dulu ngomong ke "ruang" dan "database" bikinan claude.ai. Di sini bentuknya ditiru, jadi kode chat.js dkk nggak berubah.
// ruang/{lobby|server-N}/{pemain} = {u: id akun, v: {...}}. Isi v.p (posisi) dipecah per kolom biar yang dikirim cuma yang berubah
// Karakter hantu: tiap pemain ngasih detak "t" tiap 50 detik. Yang diam lebih dari 150 detik dihapus sama pemain lain (diizinin aturan server)
// Yang nggak punya detak sama sekali itu sisa versi lama: 40 detik nggak gerak langsung dihapus
const DETAK=5e4,BASI=15e4,TUA=4e4;
const KRN=(()=>{const RG=new Set();let geser=0;let D=null,U='',nyala=false;const B=()=>window.FBS,sal=e=>Object.assign(new Error('mabar'),{code:/permission/i.test(String(e&&(e.code||e.message)))?'not_permitted':'unavailable'}),R=k=>B().ref(D,k),kosong=v=>v===undefined?null:v;
 const bungkus=v=>v==null?null:JSON.stringify(v),buka=s=>{try{return typeof s=='string'?JSON.parse(s):undefined}catch(e){return undefined}};
 const pBungkus=p=>{const o={};for(const k in p){const v=p[k];if(v==null||typeof v=='number'&&!isFinite(v))continue;o[k]=typeof v=='object'?'~'+JSON.stringify(v):v}return o},pBuka=p=>{const o={};for(const k in p)o[k]=typeof p[k]=='string'&&p[k][0]=='~'?buka(p[k].slice(1)):p[k];return o};
 const isi=v=>{const o={};if(v&&typeof v=='object')for(const k in v)o[k]=k=='p'?v.p&&typeof v.p=='object'?pBuka(v.p):undefined:buka(v[k]);return o};
 // mulai setelah login dan masuk game
 const siap=new Promise(ok=>{const t=setInterval(()=>{if(!(AWN&&AWN.siap&&AWN.u&&mode=='play'&&B()&&B().getDatabase))return;clearInterval(t);U=AWN.u.uid;D=B().getDatabase(AWN.app);if(window.FBE&&!nyala)B().connectDatabaseEmulator(D,'127.0.0.1',9200);nyala=true;B().onValue(R('.info/serverTimeOffset'),s=>{geser=+s.val()||0});ok()},300)});
 async function ruang(nama){const jl='ruang/'+nama,saya=B().push(R(jl)),id=saya.key,P=new Map(),H=[],K=[],me={},V={cb:null,L:new Map(),t:0};let hid=true,con=false,awal,isiP={},pT=0,pK=0,ub={j:new Map(),u:new Map(),l:new Map()},ubT=0;
  const LH=new Map(),TD=new Set(),basi=(k,t)=>k!=id&&(typeof t=='number'&&Date.now()+geser-t>BASI||Date.now()-(LH.get(k)||Date.now())>(TD.has(k)?TUA:BASI)),buang=k=>{B().remove(R(jl+'/'+k)).then(()=>B().remove(R('suara/'+nama+'/'+k))).catch(()=>{})};
  const orang=s=>{const v=s.val()||{};return{peer:s.key,by:v.u,isMe:v.u==U,sameTab:s.key==id,presence:isi(v.v)}};
  const kabar=()=>{ubT=0;const c={peers:[...P.values()],joined:[...ub.j.values()],updated:[...ub.u.values()],left:[...ub.l.values()]};ub={j:new Map(),u:new Map(),l:new Map()};for(const f of H)f(c)},nanti=()=>{if(!ubT)ubT=setTimeout(kabar,30)};
  const masuk=s=>{const T=s.val()&&s.val().t;if(basi(s.key,T))return buang(s.key);typeof T=='number'?TD.delete(s.key):TD.add(s.key);LH.set(s.key,Date.now());const o=orang(s),b=P.has(o.peer)&&!ub.j.has(o.peer);P.set(o.peer,o);ub.l.delete(o.peer);(b?ub.u:ub.j).set(o.peer,o);nanti()};
  const off=[B().onChildAdded(R(jl),masuk,()=>{}),B().onChildChanged(R(jl),masuk),B().onChildRemoved(R(jl),s=>{LH.delete(s.key);if(s.key==id){if(hid&&con)setTimeout(()=>{if(hid&&con)daftar().catch(()=>{})},500);return}if(!P.has(s.key))return;P.delete(s.key);ub.j.delete(s.key);ub.u.delete(s.key);ub.l.set(s.key,{peer:s.key});dengar(s.key,0);nanti()})];
  const semua=()=>{const v={};for(const k in me)v[k]=k=='p'?me.p:bungkus(me[k]);return{u:U,v,t:B().rtStamp()}};
  // tiap nyambung: taruh data lengkap, terus titip pesan "hapus aku kalau putus" (server nolak titipan kalau datanya belum ada)
  let DF={};const daftar=async()=>{if(me.p)isiP={...me.p};const S=semua();DF={};for(const k in S.v)if(k!='p')DF[k]=S.v[k];await B().set(saya,S);await B().onDisconnect(saya).remove();await B().onDisconnect(R('suara/'+nama+'/'+id)).remove()};
  // perubahan yang kejadian selagi daftar (con masih mati) belum ikut kekirim: susulin
  const susul=()=>{const u={};for(const k of new Set([...Object.keys(me),...Object.keys(DF)]))if(k!='p'){const b=me[k]==null?null:kosong(bungkus(me[k]));if(b!==(DF[k]??null))u[k]=b}if(Object.keys(u).length)B().update(R(jl+'/'+id+'/v'),u).catch(()=>{});if(me.p&&!pT)pT=setTimeout(kirimP,50)};
  await new Promise((ok,no)=>{awal=setTimeout(()=>no(sal()),2e4);off.push(B().onValue(R('.info/connected'),async s=>{con=false;if(!s.val()){for(const f of K)f(false);return}if(!hid)return;try{await daftar();clearTimeout(awal);con=true;for(const f of K)f(true);ok();susul()}catch(e){no(sal(e))}}))});
  const detak=setInterval(()=>{if(con&&hid)B().set(R(jl+'/'+id+'/t'),B().rtStamp()).catch(()=>{})},DETAK),sapu=setInterval(()=>{if(con&&hid)for(const k of P.keys())if(basi(k))buang(k)},1e4);
  // posisi: paling sering 5x sedetik, cuma kolom yang beda
  const kirimP=()=>{pT=0;if(!con||!hid)return;pK=Date.now();const a=me.p,u={};if(!a){isiP={};return B().remove(R(jl+'/'+id+'/v/p')).catch(()=>{})}for(const k in a)if(isiP[k]!==a[k])u[k]=a[k];for(const k in isiP)if(!(k in a))u[k]=null;isiP={...a};if(Object.keys(u).length)B().update(R(jl+'/'+id+'/v/p'),u).catch(()=>{isiP={}})};
  // suara: cuma dengerin orang yang lagi dekat, biar kuota nggak kebuang
  function dengar(k,on){const f=V.L.get(k);if(!on){if(f){f();V.L.delete(k)}return}if(f)return;let n=0;V.L.set(k,B().onValue(R('suara/'+nama+'/'+k),s=>{if(n++&&s.val()&&V.cb)V.cb({peer:k,sameTab:false,data:s.val()})},()=>{}))}
  const cekSuara=()=>{for(const o of P.values())if(!o.sameTab)dengar(o.peer,V.cb&&sv.vo&&!document.hidden&&vVol(o.peer)>0)};
  const Z={name:nama,peers:()=>[...P.values()],onPeers(f){H.push(f);if(P.size)f({peers:[...P.values()],joined:[...P.values()],updated:[],left:[]})},onConnection(f){K.push(f);f(con)},
   async presence(v){const u={};for(const k in v){if(k=='p'){me.p=v.p?pBungkus(v.p):undefined;if(!pT)pT=setTimeout(kirimP,Math.max(0,200-(Date.now()-pK)));continue}if(v[k]==null)delete me[k];else me[k]=v[k];u[k]=kosong(bungkus(v[k]))}if(con&&Object.keys(u).length)try{await B().update(R(jl+'/'+id+'/v'),u)}catch(e){throw sal(e)}},
   on(t,f){if(t!='v')return;V.cb=f;V.t=setInterval(cekSuara,400)},
   async emit(t,d){if(!con)return;try{await B().set(R('suara/'+nama+'/'+id),d)}catch(e){throw sal(e)}},
   join:n=>ruang(n),async leave(){RG.delete(Z);hid=false;con=false;clearInterval(detak);clearInterval(sapu);clearInterval(V.t);clearTimeout(pT);for(const f of off)f();for(const k of[...V.L.keys()])dengar(k,0);await B().remove(R('suara/'+nama+'/'+id)).catch(()=>{});await B().remove(saya).catch(()=>{})}};RG.add(Z);return Z}
 const db={jam:()=>Date.now()+geser,collection:c=>{let q=()=>B().query(R(c),B().limitToFirst(500));const o={orderBy:k=>{o.k=k;return o},limit:n=>{q=()=>o.k?B().query(R(c),B().orderByChild(o.k),B().limitToLast(n)):B().query(R(c),B().limitToFirst(n));return o},onSnapshot:(f,g)=>B().onValue(q(),s=>{const L=[];s.forEach(x=>{const v=buka(x.val()&&x.val().j);if(v)L.push({id:x.key,t:x.val().t,data:()=>v})});f({docs:L,metadata:{fromCache:false}})},e=>g&&g(sal(e)))};return o},
  // papan peringkat: satu baris per akun, diurut dari yang paling banyak
  papan:(n,f)=>B().onValue(B().query(R('papan'),B().orderByChild('n'),B().limitToLast(n)),s=>{const L=[];s.forEach(x=>{L.push({...x.val(),id:x.key})});f(L)},()=>{}),
  async papanTulis(v){const k='papan/'+U,o=(await B().rtGet(R(k))).val(),j=Date.now()+geser;v={...v,n:Math.min(v.n,o?o.n+Math.floor(Math.max(0,j-o.t)/2500)+10:3000),t:B().rtStamp()};if(!o||v.n!=o.n||v.m!=o.m||v.l!=o.l)await B().set(R(k),v);return v.n},
  // mail: surat/global buat semua, surat/u/{akun} buat satu akun
  surat:f=>{for(const[k,j]of[['g','surat/global'],['u','surat/u/'+U]])B().onValue(R(j),s=>{const L=[];s.forEach(x=>{L.push({id:x.key,v:buka(x.val()&&x.val().j)})});f(k,L)},()=>{})},
  async suratKirim(u,id,v){try{await batas(B().set(R(u?'surat/u/'+u+'/'+id:'surat/global/'+id),{j:JSON.stringify(v),t:B().rtStamp()}))}catch(e){throw sal(e)}},
  async suratHapus(u,id){try{await batas(B().remove(R(u?'surat/u/'+u+'/'+id:'surat/global/'+id)))}catch(e){throw sal(e)}},
  // donate: kunci rahasia cuma kebuka buat pemilik
  async donKunci(v){try{if(v===undefined)return(await B().rtGet(R('kunci/donasi'))).val();await batas(B().set(R('kunci/donasi'),v))}catch(e){throw sal(e)}},
  async donHapus(id){try{await batas(B().remove(R('donasi/'+id)))}catch(e){throw sal(e)}},
  // kritik dan saran: saran/{akun}/{0-4}
  saranAku:f=>B().onValue(R('saran/'+U),s=>f(s.val()),()=>{}),
  saranSemua:(f,g)=>B().onValue(R('saran'),s=>{const v=s.val()||{},o={};for(const u in v){o[u]={};for(const k in v[u])o[u][k]={v:buka(v[u][k].j),t:v[u][k].t}}f(o)},()=>g()),
  async saranKirim(i,v){try{await batas(B().set(R('saran/'+U+'/'+i),{j:JSON.stringify(v),t:B().rtStamp()}))}catch(e){throw sal(e)}},
  async saranHapus(u,i){try{await batas(B().remove(R('saran/'+u+'/'+i)))}catch(e){throw sal(e)}},
  // laporan pemain: lapor/{akun pelapor}/{0-4}
  laporAku:f=>B().onValue(R('lapor/'+U),s=>f(s.val()),()=>{}),
  laporSemua:(f,g)=>B().onValue(R('lapor'),s=>{const v=s.val()||{},o={};for(const u in v){o[u]={};for(const k in v[u])o[u][k]={v:buka(v[u][k].j),t:v[u][k].t}}f(o)},()=>g()),
  async laporKirim(i,v){try{await batas(B().set(R('lapor/'+U+'/'+i),{j:JSON.stringify(v),t:B().rtStamp()}))}catch(e){throw sal(e)}},
  async laporHapus(u,i){try{await batas(B().remove(R('lapor/'+u+'/'+i)))}catch(e){throw sal(e)}},
  // ban: blokir/{akun} = {j, s: sampai kapan, t}
  blokirAku:(u,f)=>B().onValue(R('blokir/'+(u||U)),s=>{const v=s.val();f(v&&{...buka(v.j),s:v.s})},()=>{}),
  blokirSemua:(f,g)=>B().onValue(R('blokir'),s=>{const v=s.val()||{},o={};for(const u in v)o[u]={...buka(v[u].j),s:v[u].s};f(o)},()=>g()),
  async blokirSet(u,b){try{await batas(b?B().set(R('blokir/'+u),{j:JSON.stringify(b.v),s:b.s,t:B().rtStamp()}):B().remove(R('blokir/'+u)))}catch(e){throw sal(e)}},
  // keluarin dari semua server dan bersihin chat-nya. Ban selamanya: papan peringkatnya ikut dibuang
  async usir(u,abis){await B().remove(R('chat/'+u)).catch(()=>{});if(abis)await B().remove(R('papan/'+u)).catch(()=>{});await Promise.all(['lobby',...[1,2,3,4,5,6,7,8,9].map(n=>'server-'+n)].map(async r=>{const v=(await B().rtGet(R('ruang/'+r))).val()||{};for(const k in v)if(v[k]&&v[k].u==u)await B().remove(R('ruang/'+r+'/'+k)).catch(()=>{})}))},
  keluar:()=>Promise.all([...RG].map(r=>r.leave())).catch(()=>{}),gantiAkun:()=>awBanKeluar(),
  doc:k=>({set:async v=>{try{await B().set(R(k),{j:JSON.stringify(v),t:B().rtStamp()})}catch(e){throw sal(e)}}})};
 const orangku={id:async()=>U,isOwner:async()=>{const s=await B().rtGet(R('pemilik'));return s.val()===U}};
 return{boost:(n,f)=>B().onValue(R('boost/server-'+n),s=>f(s.val(),geser),()=>{}),async boostBeli(n,k,v){try{await batas(B().set(R('boost/server-'+n+'/'+k),{...v,u:Math.round(v.u+geser)}))}catch(e){throw e&&e.code=='lama'?e:sal(e)}},
  // lama bolak-balik ke server. null = belum nyambung pertama kali
  async ping(){if(!D)return null;const t=performance.now();await Promise.race([B().rtGet(R('pemilik')),new Promise((_,n)=>setTimeout(()=>n(Error('lama')),6e3))]);return Math.max(1,Math.round(performance.now()-t))},
  async use(n){if(!['user','db','room'].includes(n))return null;await siap;return n=='user'?orangku:n=='db'?db:ruang('lobby')},
  async hapus(){if(!D)return;for(const k of['chat/','prof/','papan/','surat/u/','saran/','lapor/'])await batas(B().remove(R(k+U)))},// keluar dari semua ruang selagi akunnya masih sah, kalau nggak karakternya nyangkut di server
  async tutup(){await Promise.race([Promise.all([...RG].map(r=>r.leave())),new Promise(r=>setTimeout(r,4000))])},putus(){if(D)B().goOffline(D)}}})();
