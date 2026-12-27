// ikan laut: modelnya di berkas terpisah, dimuat di latar belakang. Paket 4 = ikan dasar (nomor 0-49), sisanya satu paket per pulau, yang lagi didatangi duluan
const LTM={q:[0,0,0,0,0],n:[0,0,0,0,0]},LTF=['ikan/laut0.txt','ikan/laut1.txt','ikan/laut2.txt','ikan/laut3.txt','ikan/dasar.txt'],ltI=i=>i==4?ALL.filter(f=>f.k<50):ISL[i].fish.filter(f=>f.k>49);
async function lautMuat(i){
 if(LAUTOK[i]||LTM.q[i])return;LTM.q[i]=1;
 try{const[H,D]=await bongkar(window.LAUTB?window.LAUTB[i].trim():LTF[i]);await isiMesh(H,D,{...H.o},1);
  for(const f of ltI(i))if(!MD.g['f'+f.k])throw 0;
  LAUTOK[i]=1;for(const f of ltI(i)){delete FB[f.id];for(const o of[IC,MGG])for(const k in o)if(k.startsWith(f.id))delete o[k]}
  if(tab=='alb'||tab=='bag'||tab=='sell'||tab=='gif'||tab=='prf'){const s=$('#pb').scrollTop;draw();$('#pb').scrollTop=s}
 }catch(e){LTM.q[i]=0;const n=++LTM.n[i];setTimeout(()=>lautMuat(i).then(lautLain),min(60,5*n)*1e3)}}
const lautLain=async()=>{const a=sv.isl;for(const i of[4,a,...[0,1,2,3].filter(i=>i!=a)])if(!LAUTOK[i]&&!LTM.n[i]){await lautMuat(i);if(i<4)await new Promise(r=>setTimeout(r,900))}};
setTimeout(lautLain,0);
// gambar ikan dicicil biar album nggak nyangkut
let cicN=0;function cicil(L){const n=++cicN;L=L.filter(f=>!IC[f.id]);(function f(){if(n!=cicN||tab!='alb')return;const q=L.splice(0,4);if(!q.length)return;icons(q);for(const f of q){const e=document.querySelector(`[data-ic="${f.k}"]`);if(e){e.src=IC[f.id];e.style.opacity=1}}setTimeout(f,16)})()}
// batang koleksi: satu ruas per kelangkaan
const adaN=F=>AD.own?F.length:F.filter(f=>sv.alb[f.id]).length,ikBar=F=>`<div class="ik" role="img" aria-label="${adaN(F)} dari ${F.length} jenis ikan sudah didapat">${RAR.map((r,i)=>{const L=F.filter(f=>f.r==i);return`<i style="overflow:hidden"><u style="display:block;height:100%;width:${100*adaN(L)/L.length}%;background:color-mix(in srgb,${r.c} 62%,#2b2140)"></u></i>`}).join('')}</div>`;
let ALP=-1;
function drawAlb(b){const p=ALP<0?(P.sail&&dyIn()?EVI:sv.isl):ALP,q=ZN[p],F=[...q.fish].sort((a,b)=>a.r-b.r);ALP=p;
 b.innerHTML=`<div class="sg" role="group" aria-label="Pilih tempat">${ZN.map((z,i)=>`<button data-al="${i}" aria-pressed="${i==p}">${i==EVI?'Event':z.n.replace('Pulau ','')} ${adaN(z.fish)}/${z.fish.length}</button>`).join('')}</div><p class="sub">Ketemu ${adaN(ALL)} dari ${ALL.length} ikan${saveOk?'':'. Browser ini nggak bisa nyimpen progres'}</p>`+RAR.map((r,i)=>{const L=F.filter(f=>f.r==i);return`<h3>${r.n} ${adaN(L)}/${L.length}</h3><div class="alb">${L.map(f=>{const o=sv.alb[f.id],s=IC[f.id];return`<div class="${o||AD.own?'':'no'}" style="--rc:${r.c}"><img data-ic="${f.k}" src="${s||'data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 3 2%22/%3E'}" alt="" style="aspect-ratio:3/2;transition:opacity .25s;opacity:${s?1:0}"><b>${o||AD.own?f.n:'???'}</b><em>${r.n}</em><span>${o?o.n+'x, '+(isMT(f,o.w)?'maxton ':'')+kg(o.w):AD.own?'Belum pernah ditarik':'Belum ketemu'}</span>${o&&o.m?`<span class="md" role="img" aria-label="Mutasi: ${MUT.filter((q,i)=>q&&o.m>>i&1).map(q=>q.n).join(', ')}">${MUT.map((q,i)=>q&&o.m>>i&1?`<i style="--mc:${q.c}"></i>`:'').join('')}</span>`:''}</div>`}).join('')}</div>`}).join('');cicil(F)}
$('#pb').addEventListener('click',e=>{const d=e.target.closest('[data-al]');if(!d||tab!='alb')return;ALP=+d.dataset.al;snd('open');draw();$('#pb').scrollTop=0});
