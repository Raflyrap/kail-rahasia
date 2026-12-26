// ===== boost server: hoki dan mutasi dari shop kena ke semua pemain di server yang sama =====
// boost/server-N/{l|m} = {x tingkat, u sampai kapan, n nama pembeli, b akun}. Aturan database cuma ngizinin naik satu tingkat dari yang lagi aktif,
// jadi kalau dua orang beli barengan yang telat ditolak dan nggak kepotong duitnya. Tanpa server (versi uji) jatuhnya ke pemain sendiri
var SB={n:0,off:null,d:{},q:[],w:{},z:0,b:0};
const SBK={l:['bl','bu','Hoki'],m:['ml','mu','Mutasi']},sbOn=()=>typeof KRN!='undefined';
// yang lagi berlaku: {x tingkat, u, n}. Boost pribadi dari versi lama tetap jalan sampai habis
function bAk(k,t=Date.now()){const[a,b]=SBK[k],s=SB&&SB.d[k],o=sv[a]>0&&t<sv[b]?{x:min(5,sv[a]),u:sv[b],n:''}:null,r=s&&srvN==SB.n&&t<s.u?s:null;return r&&(!o||r.x>=o.x)?r:o||{x:0,u:0,n:''}}
// boost server aja (dipakai halaman shop, soalnya yang dijual di situ boost server)
const sbAk=k=>{if(!sbOn())return bAk(k);const s=SB.d[k];return s&&srvN==SB.n&&Date.now()<s.u?s:{x:0,u:0,n:''}};
const bX=(k,t)=>BOOST[bAk(k,t).x].x;
function sbMulai(n){if(!sbOn()||SB.n==n&&SB.off)return;if(SB.off)SB.off();SB.n=n;SB.d={};SB.w={};let awal=true;SB.off=KRN.boost(n,(v,g)=>{const d={};for(const k of['l','m']){const q=v&&v[k];if(!q||!Number.isInteger(q.x)||q.x<1||q.x>5||typeof q.u!='number')continue;d[k]={x:q.x,u:min(q.u-g,Date.now()+5*HOUR+6e4),n:clean(q.n,NMAX)||'Pemancing',b:q.b};const w=q.x+':'+q.u;if(!awal&&SB.w[k]!=w)SB.q.push([k,d[k]]);SB.w[k]=w}SB.d=d;awal=false;hudLuck();if(tab=='luck'||tab=='mut')draw()})}
// kabar buat semua orang di server; nunggu kalau lagi narik ikan
function sbStep(){for(const k of['l','m']){const s=SB.d[k];if(s&&Date.now()>=s.u){delete SB.d[k];toast((k=='l'?'Hoki':'Mutasi')+' server sudah habis');if(tab)draw()}}if(!SB.q.length||mode!='play'||$('#app').classList.contains('narik')||Date.now()<SB.z)return;const[k,s]=SB.q.shift();SB.z=Date.now()+3200;toast((s.b==uid?'Kamu':s.n)+' nyalain '+SBK[k][2]+' x'+BOOST[s.x].x+' buat 1 server',3)}
async function bBeli(k){const[a,b]=SBK[k],on=sbOn(),s=on?SB.d[k]:null,lv=on?s&&Date.now()<s.u?s.x:0:bAk(k).x,q=BOOST[lv+1],u=(lv?on?s.u:sv[b]:Date.now())+HOUR;if(!q||sv.c<cost(q.g)||SB.b)return;
 if(on){if(!srv||!SB.off||SB.n!=srvN)return toast('Belum terhubung ke server, coba sebentar lagi',3);SB.b=1;draw();let e=0;try{await KRN.boostBeli(SB.n,k,{x:lv+1,u,n:myNick(),b:uid})}catch(x){e=x&&x.code||1}SB.b=0;if(e){toast(e=='not_permitted'?'Keduluan pemain lain, tingkatnya udah berubah':'Gagal beli, cek internet kamu',3);if(tab)draw();return}}
 else{sv[b]=u;sv[a]=lv+1}
 sv.c-=cost(q.g);save();snd('win',min(3,lv));ui();if(tab)draw()}
// isi halaman Hoki dan Mutasi di shop
function bUI(k,nm){const s=sbAk(k),lv=s.x,nx=BOOST[lv+1],on=sbOn(),[pa,pb]=SBK[k],pr=on&&sv[pa]>0&&Date.now()<sv[pb],I=k=='l'?'clover':'dna';return`<div class="lad">${BOOST.slice(1).map((q,i)=>`<span class="${i<lv?'on':i==lv?'nx':''}">${ic(I)}x${q.x}</span>`).join('')}</div><div class="buyl"><div><b>${nx?nm+' x'+nx.x+(on?' buat 1 server':''):nm+' x10, sudah mentok'}</b><span>${lv?`Aktif x${BOOST[lv].x}, sisa <i id="${k=='l'?'left':'mleft'}">${tm(s.u-Date.now())}</i>${s.n?', dari <u class="bnm"></u>':''}`:on?'Semua pemain di server ini ikut kebagian, 1 jam':'Berlaku 1 jam sejak dibeli'}</span>${pr?`<span>Ramuan kamu x${BOOST[sv[pa]].x} juga lagi nyala, yang dipakai yang paling gede</span>`:''}${nx&&lv?'<span>Siapa aja bisa naikin tingkatnya, waktunya nambah 1 jam</span>':''}</div>${nx?`<button class="yl" data-${k=='l'?'b':'mb'}="1" ${sv.c<cost(nx.g)||SB.b?'disabled':''}>${price(nx.g)}</button>`:ic('check','bigc')}</div>`}
const bNama=(b,k)=>{const e=b.querySelector('.bnm');if(e)e.textContent=bAk(k).n};
