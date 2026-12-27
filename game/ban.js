// ===== ban pemain: cuma pemilik. Yang jaga aturan server (blokir/{akun}): akun yang kena nggak bisa chat, masuk server, ngomong, atau naik papan peringkat =====
const BN={L:new Map(),db:null,me:null,o:null,j:0,h:1,x:0,y:0,f:0},BNL=9e15,BNH=[[1,'1 hari'],[7,'7 hari'],[30,'30 hari'],[0,'Selamanya']],BNX=['Curang','Kata kasar','Spam','Lainnya'],BNK=KEY+'-blk';
const akunK=K=>K.slice(0,K.lastIndexOf('/')),banOk=v=>v&&typeof v=='object'&&v.s>jamSv()?{n:clean(v.n,NMAX)||'Pemancing',x:clean(v.x,30)||'Lainnya',k:KR.test(v.k)?v.k:'',s:+v.s}:null,
 banS=s=>{if(s>=BNL)return'Selamanya';try{return'Sampai '+new Intl.DateTimeFormat('id-ID',{day:'numeric',month:'long',year:'numeric',hour:'2-digit',minute:'2-digit'}).format(s)}catch(e){return'Sampai '+new Date(s).toLocaleString()}},banU=K=>K?BN.L.get(akunK(K)):null;
// ----- sisi pemain -----
function banMulai(db){if(!db.blokirAku||BN.db)return;BN.db=db;let m=null;try{m=JSON.parse(localStorage.getItem(BNK)||'null')}catch(e){}
 db.blokirAku('',v=>{BN.me=banOk(v);if(BN.me&&!AD.real)try{localStorage.setItem(BNK,JSON.stringify({u:uid}))}catch(e){}banCek()});
 // tamu yang bikin akun baru di HP yang sama ikut akun lamanya
 if(m&&typeof m.u=='string'&&m.u!=uid&&sv.acc!='google')db.blokirAku(m.u,v=>{BN.o=banOk(v);if(!BN.o)try{localStorage.removeItem(BNK)}catch(e){}banCek()});
 setInterval(banCek,5e3)}
function banCek(){if(AD.real)return;const b=[BN.me,BN.o].find(q=>q&&q.s>jamSv()),e=$('#blk');if(!b){if(BN.y){BN.y=0;location.reload()}return}
 $('#blkx').textContent=b.x;$('#blks').textContent=banS(b.s);if(BN.y)return;BN.y=1;open('');openChat(false);if(sv.auto)setAuto(false);micOff();save();e.hidden=false;$('#blkb').focus({preventScroll:true});if(BN.db.keluar)BN.db.keluar()}
$('#blkb').onclick=()=>{$('#blkb').disabled=true;BN.db.gantiAkun()};
// ----- sisi pemilik: daftar yang kena, dipasang waktu akunnya kebukti pemilik -----
function banDaftar(){if(!AD.real||!BN.db||BN.f)return;BN.f=1;BN.db.blokirSemua(o=>{BN.L.clear();for(const u in o){const b=banOk(o[u]);if(b)BN.L.set(u,b)}if(tab=='adm'&&AF.t=='u'){if(!AU.K)userIsi();else if(document.activeElement!=$('#aut'))draw()}},()=>{BN.f=0})}
function banIsi(){const b=banU(AU.K),sg=(n,L,v)=>`<div class="aur" role="group">${L.map(q=>`<button data-${n}="${q[0]}" aria-pressed="${v==q[0]}">${q[1]}</button>`).join('')}</div>`;
 return b?`<div class="bnd"><h3>Lagi kena ban</h3><p class="sub">${b.x}. ${banS(b.s)}.</p><button class="use" data-bc="1">Cabut ban</button></div>`:`<div class="bnd"><h3>Ban pemain</h3>${sg('bh',BNH,BN.h)}${sg('bx',BNX.map((n,i)=>[i,n]),BN.x)}<button class="rd2" data-bb="1">${BN.j?'Yakin? Pencet sekali lagi':'Ban pemain ini'}</button><p class="sub">Langsung keluar dari server dan nggak bisa main sampai bannya habis. Progresnya nggak dihapus.</p></div>`}
function banClick(D){if('bh'in D)BN.h=+D.bh;else if('bx'in D)BN.x=+D.bx;else if(D.bb){if(!BN.j){BN.j=1;snd('open');draw();return true}banKirim(1);return true}else if(D.bc){banKirim(0);return true}else return false;BN.j=0;snd('open');draw();return true}
async function banKirim(on){const K=AU.K,u=akunK(K),n=AU.n;if(!AD.own||!BN.db)return;if(ADB.busy)return;ADB.busy=1;BN.j=0;try{await BN.db.blokirSet(u,on?{v:{n,x:BNX[BN.x],k:K},s:BN.h?Math.round(jamSv()+BN.h*864e5):BNL}:null);if(on)BN.db.usir(u,!BN.h).catch(()=>{});snd(on?'ev':'win',2);toast(on?n+' kena ban':'Ban '+n+' dicabut',3);AU.K=''}catch(e){toast(e&&e.code=='not_permitted'?'Cuma pemilik game yang bisa':'Gagal, coba lagi',3)}finally{ADB.busy=0;if(tab=='adm')draw()}}
