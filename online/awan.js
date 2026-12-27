// ===== akun + save online (Firebase) =====
// Save di HP tetap yang utama, server jadi salinan amannya. Tiap kiriman punya nomor versi (r) yang naik satu-satu:
// kalau nomor di server lebih baru dari yang terakhir HP ini tahu, berarti akunnya dimainin di HP lain.
var AWN={siap:false,u:null,m:{u:'',r:0,k:0},nama:'',st:'',sibuk:0,due:0,beku:0};
const kr_AWK=KEY+'-awan',AWS=u=>KEY+'-s-'+u,NAMAR=/^[A-Za-z0-9][A-Za-z0-9 ._-]*$/,NAMAX=/^(admin|owner|moderator|kailrahasia|mancingbae|sistem|system|google)/,kunciN=n=>n.toLowerCase().replace(/[^a-z0-9]/g,'');
const lsG=k=>{try{return JSON.parse(localStorage.getItem(k)||'null')}catch(e){return null}},lsS=(k,v)=>{try{v==null?localStorage.removeItem(k):localStorage.setItem(k,typeof v=='string'?v:JSON.stringify(v));return true}catch(e){return false}};
{const m=lsG(kr_AWK);if(m&&typeof m.u=='string'&&Number.isInteger(m.r))AWN.m={u:m.u,r:m.r,k:m.k?1:0,w:m.w}}
const awM=()=>lsS(kr_AWK,AWN.m);
function awanKotor(){if(AWN.beku||mode!='play'&&!AWN.paksa||!AWN.m.u)return;AWN.vs=(AWN.vs||0)+1;if(!AWN.m.k){AWN.m.k=1;awM()}}
const batas=(p,ms=2e4)=>Promise.race([p,new Promise((_,j)=>setTimeout(()=>j(Object.assign(new Error('lama'),{code:'lama'})),ms))]);
const FBK=window.FBS,awD=(k,i)=>FBK.doc(AWN.db,k,i);
const awSalah=e=>{const c=String(e&&e.code||'');return/network|unavailable|lama/.test(c)||!navigator.onLine?'Internetnya lagi nggak nyambung':/popup-closed|cancelled|canceled/.test(c)?'Batal masuk':/popup-blocked/.test(c)?'Jendela Google diblokir browser, izinin pop-up dulu':/too-many|resource-exhausted/.test(c)?'Server lagi penuh, coba lagi nanti':'Gagal nyambung, coba lagi'};
// ---- kotak pertanyaan
function awTanya(j,x,L){return new Promise(r=>{const o=$('#awd');o.innerHTML='<div><b></b><p></p><nav></nav></div>';o.querySelector('b').textContent=j;o.querySelector('p').textContent=x;for(const[v,t,c]of L){const b=document.createElement('button');b.textContent=t;b.className=c||'';b.onclick=()=>{o.hidden=true;snd('open');r(v)};o.querySelector('nav').append(b)}o.hidden=false})}
const awInfo=d=>{try{const s=typeof d=='string'?JSON.parse(d):d,x=max(0,+s.xp||0);return`level ${lvDari(x)}, ${rp(+s.c||0)} koin, ${+s.n||0} ikan`}catch(e){return'data rusak'}};
const lvDari=x=>lvOf(x)[0];
// ---- ganti isi save terus buka ulang, biar semua bagian game mulai dari data yang sama. Setelan grafis dan ID HP tetap punya HP ini
function awPakai(d,m){let o;try{o=d?JSON.parse(d):null}catch(e){return false}if(d&&(!o||typeof o!='object'||Array.isArray(o)))return false;AWN.beku=1;o=o||{};o.pid=sv.pid;o.st=sv.st;o.acc=AWN.u.isAnonymous?'tamu':'google';if(!lsS(KEY,o)){AWN.beku=0;return false}AWN.m=m;awM();location.reload();return true}
function awTitip(){if(AWN.m.u)lsS(AWS(AWN.m.u),{d:JSON.stringify(sv),m:AWN.m})}
const awAmbil=async()=>{const s=await batas(FBK.getDoc(awD('simpan',AWN.u.uid)));return s.exists()?s.data():null};
// cocokin save di HP dengan server. Balikin true kalau game lagi dibuka ulang
async function awCocok(){const u=AWN.u.uid,c=await awAmbil(),m=AWN.m;
 if(m.u&&m.u!=u){awTitip();const t=lsG(AWS(u));lsS(AWS(u),null);if(t&&t.m&&t.m.u==u&&typeof t.d=='string')return awPakai(t.d,t.m);return awPakai(c?c.d:null,{u,r:c?c.r:0,k:0})}
 if(!c){AWN.m={u,r:0,k:1};awM();return false}
 if(!m.u){if(sv.n>0){if(await awPilih(c))return awPakai(c.d,{u,r:c.r,k:0});AWN.m={u,r:c.r,k:1};awM();return false}return awPakai(c.d,{u,r:c.r,k:0})}
 if(c.r==m.r)return false;
 if(m.w&&c.w==m.w){m.r=c.r;awM();return false}// kiriman terakhir ternyata nyampe, cuma jawabannya yang ilang
 if(m.k&&await awPilih(c)===false){m.r=c.r;awM();return false}return awPakai(c.d,{u,r:c.r,k:0})}
const awPilih=async c=>await awTanya('Progresnya beda','Di server: '+awInfo(c.d)+'. Di HP ini: '+awInfo(sv)+'. Yang nggak dipilih bakal ketimpa.',[[true,'Pakai server','yl'],[false,'Pakai HP ini']]);
// ---- kirim ke server
// kalau masih ada kiriman jalan, tunggu dulu baru kirim perubahan yang lebih baru
async function awKirim(){while(AWN.kj)await AWN.kj;const p=awKirim1();AWN.kj=p;try{return await p}finally{if(AWN.kj==p)AWN.kj=null}}
async function awKirim1(){if(!AWN.m.k)return true;if(!AWN.siap||!AWN.u||AWN.beku||AWN.m.u!=AWN.u.uid)return false;AWN.sibuk=1;AWN.st='kirim';const m=AWN.m,vs=AWN.vs,w=mid().slice(0,16),d=JSON.stringify(sv);m.w=w;awM();let c=null;
 try{await batas(FBK.runTransaction(AWN.db,async t=>{const r=awD('simpan',AWN.u.uid),s=await t.get(r);c=s.exists()?s.data():null;if((c?c.r:0)!=m.r)throw Object.assign(new Error('beda'),{code:'beda'});t.set(r,{d,r:m.r+1,w,t:FBK.serverTimestamp()})}));m.r++;m.k=AWN.vs==vs?0:1;awM();AWN.st='ok';AWN.jam=Date.now();AWN.due=Date.now()+6e4;return true}
 catch(e){if(e.code=='beda'){if(c&&c.w==w){m.r=c.r;m.k=AWN.vs==vs?0:1;awM();AWN.st='ok';return true}AWN.st='beda';if(!c){m.r=0;awM();AWN.due=0;return false}if(await awPilih(c))awPakai(c.d,{u:AWN.u.uid,r:c.r,k:0});else{m.r=c.r;awM();AWN.due=0}return false}
  AWN.st='putus';AWN.due=Date.now()+3e4;return false}
 finally{AWN.sibuk=0;if(tab=='set'&&setT=='akun'&&document.activeElement!=$('#nick'))draw()}}
setInterval(()=>{if(AWN.siap&&AWN.m.k&&!AWN.kj&&mode=='play'&&Date.now()>AWN.due&&navigator.onLine)awKirim()},5e3);
document.addEventListener('visibilitychange',()=>{if(document.hidden&&mode=='play'){AWN.due=0;awKirim()}});addEventListener('online',()=>{AWN.due=0;if(!AWN.siap&&AWN.au)awMulai()});
// ---- username: satu nama satu pemilik
const namaCek=n=>n.length<2?'Username minimal 2 huruf':!NAMAR.test(n)||kunciN(n).length<2?'Pakai huruf, angka, spasi, titik, atau garis':NAMAX.test(kunciN(n))||kasar(n)?'Nama itu nggak boleh dipakai':'';
async function awNama(n){const x=namaCek(n);if(x)return x;if(!AWN.u||!AWN.siap)return'Butuh internet buat ganti username';if(n==AWN.nama)return'';const u=AWN.u.uid,k=kunciN(n),k0=AWN.nama&&kunciN(AWN.nama);
 try{if(k!=k0){const s=await batas(FBK.getDoc(awD('nama',k)));if(s.exists()&&s.data().u!=u)return'Username itu udah dipakai orang'}const b=FBK.writeBatch(AWN.db);if(k!=k0){b.set(awD('nama',k),{u});if(k0)b.delete(awD('nama',k0))}b.set(awD('profil',u),{n,k,t:FBK.serverTimestamp()});await batas(b.commit());AWN.nama=n;return''}catch(e){return e.code=='permission-denied'?'Username itu udah dipakai orang':awSalah(e)}}
async function awProfil(){const s=await batas(FBK.getDoc(awD('profil',AWN.u.uid)));AWN.nama=s.exists()?s.data().n:'';if(AWN.nama){if(sv.nick!=AWN.nama){sv.nick=AWN.nama;save()}return}if(sv.nick){const x=await awNama(sv.nick);if(x){AWN.nm=x;AWN.nl=sv.nick;sv.nick='';save()}}}
// ---- login. Di aplikasi Android jendela Google-nya dari aplikasi (KailNative.google), di browser pakai pop-up
const awGP=()=>{const g=new FBK.GoogleAuthProvider();g.setCustomParameters({prompt:'select_account'});return g},awKred=async()=>window.KailNative&&KailNative.google?FBK.GoogleAuthProvider.credential(await KailNative.google()):null;
async function awGoogle(){const u=AWN.au.currentUser,c=await awKred();if(u&&u.isAnonymous){try{return(await(c?FBK.linkWithCredential(u,c):FBK.linkWithPopup(u,awGP()))).user}catch(e){if(!/credential-already-in-use|email-already-in-use/.test(e.code))throw e;const k=FBK.GoogleAuthProvider.credentialFromError(e)||c;if(!k)throw e;
  if(!await awTanya('Akun Google ini udah punya progres','Kalau lanjut, progres tamu di HP ini ('+awInfo(sv)+') nggak ikut kebawa dan nggak bisa dibuka lagi.',[[false,'Batal'],[true,'Pakai akun Google','yl']]))throw Object.assign(new Error(),{code:'cancelled'});return(await FBK.signInWithCredential(AWN.au,k)).user}}
 return(await(c?FBK.signInWithCredential(AWN.au,c):FBK.signInWithPopup(AWN.au,awGP()))).user}
const awTombol=(x,t)=>{$('#lgg').disabled=$('#lgt').disabled=$('#go').disabled=!!x;$('#lggn').textContent=x==2?'Menghubungkan':'Masuk dengan Google';if(t!=null)$('#awt').textContent=t};
async function awMasuk(k){if(lgB)return;audio();lgB=1;awTombol(2,'');try{AWN.u=k=='google'?await awGoogle():AWN.au.currentUser||(await batas(FBK.signInAnonymously(AWN.au))).user;const a=AWN.u.isAnonymous?'tamu':'google';AWN.siap=true;if(await awCocok())return true;sv.acc=a;await awProfil();save();AWN.m.k=1;awM();awKirim();snd('win',1);if(sv.nick)MK=0;else awIsiNama();titleUi();awTombol(0,'');return true}
 catch(e){AWN.siap=false;awTombol(0,awSalah(e));return false}finally{lgB=0}}
function awIsiNama(){MK=1;titleUi();$('#nm').value=AWN.nl||'';nmC();if(AWN.nm){$('#nme').textContent=AWN.nm;AWN.nm=''}HR.play('idle');HR.play('greet',.2,2)}
async function awKirimNama(){const n=clean($('#nm').value,NMAX),b=$('#mk button[type=submit]')||$('#mk .big');if(AWN.nb)return;AWN.nb=1;if(b)b.disabled=true;const x=await awNama(n);AWN.nb=0;if(b)b.disabled=false;if(x){$('#nme').textContent=x;return}sv.nick=n;AWN.paksa=1;save();AWN.paksa=0;$('#nm').blur();MK=0;titleUi();start();awKirim()}
async function awKait(b){if(lgB)return;lgB=1;b.disabled=true;try{const u0=AWN.u&&AWN.u.uid;AWN.u=await awGoogle();if(AWN.u.uid!=u0){if(await awCocok())return;await awProfil()}sv.acc='google';save();await awKirim();snd('win',1);toast('Google udah terkait, progres aman')}catch(e){toast(awSalah(e),3)}finally{lgB=0;if(tab=='set')draw()}}
async function awKeluar(){if(AWN.siap&&AWN.m.k){toast('Nyimpan progres dulu');if(!await awKirim()&&!await awTanya('Progres belum kekirim','Internetnya lagi putus. Progres tetap kesimpan di HP ini dan dikirim pas masuk lagi di sini.',[[false,'Batal'],[true,'Tetap keluar','yl']]))return}
 const g=AWN.u&&!AWN.u.isAnonymous;if(logout()===false)return;await awKirim();await KRN.tutup();if(g){try{await FBK.signOut(AWN.au)}catch(e){}AWN.u=null;AWN.siap=false}KRN.putus();AWN.beku=1;location.reload()}
// keluar dari layar ban: progres dikirim dulu, terus balik ke layar masuk
async function awBanKeluar(){try{if(AWN.m.k)await Promise.race([awKirim(),new Promise(r=>setTimeout(r,6e3))])}catch(e){}const g=AWN.u&&!AWN.u.isAnonymous;sv.acc='';save();AWN.beku=1;KRN.putus();if(g)try{await FBK.signOut(AWN.au)}catch(e){}location.reload()}
// ---- hapus akun: progres, username, dan akunnya sendiri
async function awHapus(){let jln=0;if(!AWN.siap)return toast('Butuh internet buat hapus akun');if(!await awTanya('Hapus akun selamanya?','Semua progres ('+awInfo(sv)+') dan username '+sv.nick+' dihapus dan nggak bisa dibalikin.',[[false,'Batal','yl'],[true,'Hapus','rd2']]))return;if(!await awTanya('Yakin banget?','Ini kesempatan terakhir buat batal.',[[false,'Nggak jadi','yl'],[true,'Ya, hapus','rd2']]))return;
 try{const u=AWN.u;if(!u.isAnonymous){const c=await awKred();await(c?FBK.reauthenticateWithCredential(u,c):FBK.reauthenticateWithPopup(u,awGP()))}AWN.beku=1;jln=1;cDb=null;PR.ok=0;for(let i=0;(AWN.sibuk||PR.busy||dbBusy)&&i<60;i++)await new Promise(r=>setTimeout(r,200));await KRN.tutup();await KRN.hapus();const b=FBK.writeBatch(AWN.db);b.delete(awD('simpan',u.uid));const s=await batas(FBK.getDoc(awD('profil',u.uid)));if(s.exists()){b.delete(awD('nama',s.data().k));b.delete(awD('profil',u.uid))}await batas(b.commit());try{await FBK.deleteUser(u)}catch(e){await FBK.signOut(AWN.au).catch(()=>{})}for(const k of[KEY,kr_AWK,AWS(u.uid)])lsS(k,null);location.reload()}catch(e){AWN.beku=0;toast(awSalah(e),3);if(jln)setTimeout(()=>location.reload(),2500)}}
// ---- baris di Setelan > Akun
const awJam=()=>AWN.st=='kirim'?'Lagi nyimpan ke server':!AWN.siap?'Lagi offline, progres kesimpan di HP ini dulu':AWN.m.k?AWN.st=='putus'?'Internet putus, nanti dikirim sendiri':'Ada progres baru, dikirim sebentar lagi':'Progres udah aman di server';
// ---- waktu game dibuka
async function awMulai(){if(AWN.jln)return;AWN.jln=1;try{if(!AWN.au){const a=AWN.app=FBK.initializeApp(window.FBC);AWN.au=FBK.initializeAuth(a,{persistence:[FBK.indexedDBLocalPersistence,FBK.browserLocalPersistence],popupRedirectResolver:FBK.browserPopupRedirectResolver});AWN.db=FBK.getFirestore(a);if(window.FBE){FBK.connectAuthEmulator(AWN.au,'http://127.0.0.1:9199',{disableWarnings:true});FBK.connectFirestoreEmulator(AWN.db,'127.0.0.1',8180)}}
 if(sv.acc)awTombol(1,'Ngecek progres di server');await batas(AWN.au.authStateReady());const u=AWN.au.currentUser;if(!u){if(sv.acc&&mode!='play'){sv.acc='';save()}return awTombol(0,'')}
 if(!sv.acc&&mode!='play')return awTombol(0,'');AWN.u=u;AWN.siap=true;if(await awCocok())return;if(sv.acc)sv.acc=u.isAnonymous?'tamu':'google';await awProfil();if(!sv.nick&&mode!='play')awIsiNama();awTombol(0,'');if(AWN.m.k)awKirim()}
 catch(e){AWN.siap=false;AWN.er=String(e&&(e.code||e.message));awTombol(0,sv.acc?'Main offline dulu, progres dikirim pas internet nyambung':awSalah(e));setTimeout(()=>{if(!AWN.siap&&navigator.onLine&&sv.acc)awMulai()},1e4)}finally{AWN.jln=0;titleUi()}}
awMulai();
