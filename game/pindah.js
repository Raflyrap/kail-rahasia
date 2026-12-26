// ===== transisi pindah pulau: ombak naik nutup layar, perahu nyeberang di peta, terus ombaknya surut =====
// pulaunya dibangun waktu layar ketutup penuh, jadi nggak kelihatan patah
// Biar mulus: yang bergerak cuma beberapa lapisan utuh (geser dan pudar), jadi tetap jalan walau game lagi sibuk nyiapin pulau.
// Perahunya baru berangkat setelah pulaunya siap, dan selama layar ketutup dunia 3D-nya nggak ikut digambar
const PD={on:0,tutup:0,g:0},PDW=['#7fd0ea','#2f8fc4','#0f5685'];
// satu lapisan ombak = satu gambar utuh, puncak ombak dan badannya nyambung
const pdOmbak=(c,k)=>{const W=240,p=['M0 22C30 22 38 6 66 7S104 24 128 24S168 11 190 13S220 22 240 22','M0 16C34 6 52 6 84 15S140 28 172 21S214 21 240 16','M0 20C22 28 48 26 76 16S128 5 156 11S212 12 240 20'][k];return`url("data:image/svg+xml,${encodeURIComponent(`<svg xmlns='http://www.w3.org/2000/svg' width='${W}' height='58' viewBox='0 0 240 40' preserveAspectRatio='none'><path d='${p}V41H0Z' fill='${c}'/><path d='${p}' fill='none' stroke='#fff' stroke-opacity='.75' stroke-width='3'/></svg>`).replace(/'/g,'%27')}")`};
// boleh gambar dunia 3D nggak: ketutup = berhenti, lagi buka/tutup = paling banyak 30 gambar per detik
function pdGambar(){if(!PD.on&&!PD.srt)return true;if(PD.tutup)return false;const t=performance.now();if(t-PD.g<30)return false;PD.g=t;return true}
// gambar kecil tiap pulau: kelapa, bambu, kawah, bintang, dan karang putri duyung
const PDG=['<path d="M31 33C30 24 32 17 35 12" stroke="#8a5a33" stroke-width="3.500" fill="none"/><path d="M35 12C29 6 22 8 19 14C26 11 31 11 35 13C40 7 48 8 52 14C45 11 39 11 35 13C37 17 37 20 35 24" fill="#3f9d4f" stroke="#256b38" stroke-width="1.200"/>',
 '<path d="M24 33V9M33 33V5M42 33V12" stroke="#5f9a4a" stroke-width="4.500"/><path d="M22 20h5M31 16h5M40 22h5M31 26h5" stroke="#e8f3c4" stroke-width="1.500"/><path d="M33 9l9-4-4 7zM24 13l-9-3 5 6z" fill="#7fbf62"/>',
 '<path d="M14 34L28 10L33 14L39 10L54 34Z" fill="#7a4038"/><path d="M28 10L33 14L39 10L36 20L33 17L31 24Z" fill="#ff8a3c"/><circle cx="33" cy="5" r="3" fill="#ffcf7a"/>',
 '<path d="M33 3l4.200 9 9.800 1.200-7.200 6.700 1.900 9.700L33 24.800 24.300 29.600l1.900-9.700L19 13.200l9.800-1.200z" fill="#ffd257" stroke="#b87f12" stroke-width="1.200"/>',
 '<path d="M33 33C24 26 24 14 33 13S42 24 37 28" stroke="#2f8fae" stroke-width="4" fill="none"/><path d="M33 13C27 11 24 6 24 3C29 4 32 7 33 10C34 7 38 4 43 3C43 7 39 11 33 13Z" fill="#4fd8cf" stroke="#1f6f86" stroke-width="1.200"/>'];
const pdPulau=(i,x)=>`<g transform="translate(${x} 0)"><ellipse cx="34" cy="37" rx="28" ry="7" fill="${['#f0d390','#8fb06a','#5b4650','#6c63a8','#e8a7a0'][i]}" stroke="#0a2c4a" stroke-width="1.500"/>${PDG[i]}</g>`;
function pindah(i,fn){
 if(PD.on||mode!='play'){if(!PD.on)fn();return}PD.on=1;PD.tutup=PD.srt=0;const lama=$('#pdh');if(lama)lama.remove();
 const dr=P.sail&&dyIn()?EVI:IS,e=document.createElement('div'),n=ZN[i].n,tg=t=>new Promise(r=>setTimeout(r,t)),fr=()=>Promise.race([new Promise(r=>requestAnimationFrame(r)),tg(250)]);e.id='pdh';e.className=calm?'diem':'';e.setAttribute('role','status');e.setAttribute('aria-label','Pindah ke '+n);
 // 'fd' = nyaris nggak tembus. Kalau dibikin rapat total, browser ngelewatin gambar di belakangnya dan sempat bolong waktu ombaknya surut
 e.innerHTML=PDW.map((c,k)=>`<i class="pdo o${k}" style="--c:${c}fd"><i style="--b:${pdOmbak(c,k).replace(/"/g,"'")}"></i></i>`).join('')
 +`<div class="pdi"><div class="pdj"><svg viewBox="0 0 300 62" aria-hidden="true"><path d="M58 36C110 58 190 58 242 36" fill="none" stroke="#fff8e6" stroke-width="2.500" stroke-dasharray="2 8" stroke-linecap="round" opacity=".85"/>${dr==i?'':pdPulau(dr,4)}${pdPulau(i,226)}</svg><div class="pdx"><div class="pdy"><svg viewBox="-15 -23 30 33" aria-hidden="true"><path d="M-13 0h26l-5 8h-16z" fill="#c8543a" stroke="#4b1d17" stroke-width="1.500" stroke-linejoin="round"/><path d="M0-1V-20L12-4H0Z" fill="#fff8e6" stroke="#26385c" stroke-width="1.300" stroke-linejoin="round"/></svg></div></div></div><small>Menuju</small><b>${n}</b></div>`;
 $('#app').append(e);snd('warp');if(SFX&&sv.sfx)bunyi('byur',{g:.4,r:.7,lp:1600,dl:.12});
 (async()=>{let beres=0;const buka=()=>{if(beres)return;beres=1;PD.tutup=0;PD.srt=1;PD.on=0;e.classList.add('pds');if(SFX&&sv.sfx)bunyi('byur',{g:.35,r:1,lp:3200});setTimeout(()=>{if(!PD.on)PD.srt=0;e.remove()},calm?260:1050)};
  setTimeout(buka,9e3);
  await tg(calm?220:900);PD.tutup=1;await fr();
  try{if(mode=='play')fn()}catch(x){console.error(x)}
  // gambar pulaunya sekali di balik ombak, biar bahan-bahannya siap sebelum layar kebuka
  await fr();try{pdSiap()}catch(x){console.error(x)}
  // tunggu sampai HP-nya lega lagi: tiga gambar berturut-turut lancar
  const lega=async(n,b)=>{PD.tutup=0;for(let k=0,j=0,t=performance.now(),m=t;j<n||k<3&&t-m<b;j++){await fr();const u=performance.now();k=u-t<45?k+1:0;t=u}};await lega(6,1200);
  if(!calm){PD.tutup=1;e.classList.add('jln');await tg(1050);await lega(2,300)}
  buka()})()}
function pdSiap(){camGoal(1);cp.copy(GP);cam.position.copy(cp);cam.updateMatrixWorld();const L=[];sc.traverse(o=>{if((o.isMesh||o.isSprite||o.isPoints||o.isLine)&&o.frustumCulled&&o.visible){L.push(o);o.frustumCulled=false}});try{R.render(sc,cam);const g=R.getContext(),x=new Uint8Array(4);g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,x)}finally{for(const o of L)o.frustumCulled=true}}
