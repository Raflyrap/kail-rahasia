// ===== transisi pindah pulau: ombak naik nutup layar, perahu nyeberang di peta, terus ombaknya surut =====
// pulaunya dibangun waktu layar ketutup penuh, jadi nggak kelihatan patah
const PD={on:0,t:[]},PDW=['#8fd8ef','#3f9fce','#1b6ea6','#0c4473'];
const pdOmbak=(c,a)=>`url("data:image/svg+xml,${encodeURIComponent(`<svg xmlns='http://www.w3.org/2000/svg' width='240' height='${a}' viewBox='0 0 240 40' preserveAspectRatio='none'><path d='M0 22C30 22 38 4 66 5S104 24 128 24S168 9 190 11S220 22 240 22V41H0Z' fill='${c}'/><path d='M0 22C30 22 38 4 66 5S104 24 128 24S168 9 190 11S220 22 240 22' fill='none' stroke='#fff' stroke-opacity='.7' stroke-width='3'/></svg>`).replace(/'/g,'%27')}")`;
// gambar kecil tiap pulau: kelapa, bambu, kawah, bintang, dan karang putri duyung
const PDG=['<path d="M31 33C30 24 32 17 35 12" stroke="#8a5a33" stroke-width="3.500" fill="none"/><path d="M35 12C29 6 22 8 19 14C26 11 31 11 35 13C40 7 48 8 52 14C45 11 39 11 35 13C37 17 37 20 35 24" fill="#3f9d4f" stroke="#256b38" stroke-width="1.200"/>',
 '<path d="M24 33V9M33 33V5M42 33V12" stroke="#5f9a4a" stroke-width="4.500"/><path d="M22 20h5M31 16h5M40 22h5M31 26h5" stroke="#e8f3c4" stroke-width="1.500"/><path d="M33 9l9-4-4 7zM24 13l-9-3 5 6z" fill="#7fbf62"/>',
 '<path d="M14 34L28 10L33 14L39 10L54 34Z" fill="#7a4038"/><path d="M28 10L33 14L39 10L36 20L33 17L31 24Z" fill="#ff8a3c"/><circle cx="33" cy="5" r="3" fill="#ffcf7a"/>',
 '<path d="M33 3l4.200 9 9.800 1.200-7.200 6.700 1.900 9.700L33 24.800 24.300 29.600l1.900-9.700L19 13.200l9.800-1.200z" fill="#ffd257" stroke="#b87f12" stroke-width="1.200"/>',
 '<path d="M33 33C24 26 24 14 33 13S42 24 37 28" stroke="#2f8fae" stroke-width="4" fill="none"/><path d="M33 13C27 11 24 6 24 3C29 4 32 7 33 10C34 7 38 4 43 3C43 7 39 11 33 13Z" fill="#4fd8cf" stroke="#1f6f86" stroke-width="1.200"/>'];
const pdPulau=(i,x)=>`<g transform="translate(${x} 0)"><ellipse cx="34" cy="37" rx="28" ry="7" fill="${['#f0d390','#8fb06a','#5b4650','#6c63a8','#e8a7a0'][i]}" stroke="#0a2c4a" stroke-width="1.500"/>${PDG[i]}</g>`;
function pindah(i,fn){
 if(PD.on||mode!='play'){if(!PD.on)fn();return}PD.on=1;
 const dr=P.sail&&dyIn()?EVI:IS,e=document.createElement('div'),n=ZN[i].n,cp=calm?.5:1;e.id='pdh';e.className=calm?'diem':'';e.setAttribute('role','status');e.setAttribute('aria-label','Pindah ke '+n);
 e.innerHTML=PDW.map((c,k)=>`<i class="pdo" style="--c:${c};--d:${k*.075}s;--s:${7-k*1.1}s;--b:${pdOmbak(c,56-k*4).replace(/"/g,"'")}"></i>`).join('')
 +`<div class="pdi"><svg viewBox="0 0 300 62" aria-hidden="true"><path d="M58 36C110 58 190 58 242 36" fill="none" stroke="#fff8e6" stroke-width="2.500" stroke-dasharray="2 8" stroke-linecap="round" opacity=".85"/>${dr==i?'':pdPulau(dr,4)}${pdPulau(i,226)}<g class="pdb"><g><path d="M-13 0h26l-5 8h-16z" fill="#c8543a" stroke="#4b1d17" stroke-width="1.500" stroke-linejoin="round"/><path d="M0-1V-20L12-4H0Z" fill="#fff8e6" stroke="#26385c" stroke-width="1.300" stroke-linejoin="round"/></g></g></svg><small>Menuju</small><b>${[...n].map((h,k)=>`<u style="animation-delay:${(.34+k*.028).toFixed(3)}s">${h==' '?'&nbsp;':h}</u>`).join('')}</b></div>`
 +[...Array(calm?0:12)].map(()=>`<s style="left:${(rand()*100).toFixed(1)}%;--z:${(5+rand()*13).toFixed()}px;animation-duration:${(1.3+rand()*1.4).toFixed(2)}s;animation-delay:${(.3+rand()*.9).toFixed(2)}s"></s>`).join('');
 $('#app').append(e);snd('warp');if(SFX&&sv.sfx)bunyi('byur',{g:.4,r:.7,lp:1600,dl:.12});
 setTimeout(()=>{try{if(mode=='play')fn()}finally{
  // tunggu pulaunya sudah kegambar, baru ombaknya surut
  const t0=performance.now(),surut=()=>{e.classList.add('srt');if(SFX&&sv.sfx)bunyi('byur',{g:.35,r:1,lp:3200});PD.on=0;setTimeout(()=>e.remove(),calm?260:820)};
  requestAnimationFrame(()=>requestAnimationFrame(()=>setTimeout(surut,max(60,(calm?500:950)-(performance.now()-t0)))));setTimeout(()=>{if(!e.classList.contains('srt'))surut()},4000)}},calm?220:760)}
