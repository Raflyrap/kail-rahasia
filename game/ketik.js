// ===== layar penuh + papan ketik sendiri: ngetik tetap miring, HP nggak perlu diberdiriin =====
// Android: layar penuh dan dikunci landscape dari sentuhan pertama. Kalau dikeluarin sendiri, nggak dipaksa lagi (tombolnya ada di Setelan)
const LPN={no:0,ja:0};
async function layarPenuh(){const e=document.documentElement;if(LPN.ja||!e.requestFullscreen)return;LPN.ja=1;try{if(!document.fullscreenElement)await e.requestFullscreen({navigationUI:'hide'});await screen.orientation.lock('landscape')}catch(_){}LPN.ja=0}
if(coarse&&!window.TANPATU){const pasang=e=>{if(e.pointerType=='mouse'||LPN.no||document.fullscreenElement||mode!='play'&&!(e.target.closest&&e.target.closest('#go,#lgt,#mk,#buka.naik')))return;layarPenuh()};addEventListener('pointerup',pasang,true);
 document.addEventListener('fullscreenchange',()=>{if(!document.fullscreenElement&&!document.hidden&&document.hasFocus())LPN.no=1;setTimeout(resize,80)})}
// Papan ketik ini cuma kepakai kalau layarnya kita putar sendiri (rot), soalnya papan ketik HP bakal muncul berdiri
const KTK={on:null,el:null,hal:0,sf:0,ul:0},KTH=[['qwertyuiop','asdfghjkl','zxcvbnm'],['1234567890','@#&-+()/%','*"\':;!?']];
{const E=document.createElement('div');E.id='ktk';E.hidden=true;E.setAttribute('role','group');E.setAttribute('aria-label','Papan ketik');$('#app').append(E);KTK.el=E;
 const bisa=e=>e&&(e.tagName=='TEXTAREA'||e.tagName=='INPUT'&&(e.type=='text'||e.type=='search')),
 gambar=()=>{const b=(k,t,c='')=>`<button type="button" tabindex="-1" data-kt="${k}" class="${c}" aria-label="${{shift:'Huruf besar',hapus:'Hapus',tutup:'Tutup papan ketik',spasi:'Spasi',hal:KTK.hal?'Huruf':'Angka dan simbol',kirim:'Kirim'}[k]||k.replace('"','petik')}">${t}</button>`,hr=r=>[...KTH[KTK.hal][r]].map(c=>{const x=KTK.sf&&!KTK.hal?c.toUpperCase():c,q=x.replace('&','&amp;').replace('"','&quot;');return b(q,q)}).join('');
  E.innerHTML=`<div class="kta"><p></p>${b('tutup',ic('close'),'l')}</div><div>${hr(0)}</div><div class="t">${hr(1)}</div><div>${KTK.hal?'':b('shift',ic('lipat'),'l sf'+(KTK.sf?' on':''))}${hr(2)}${b('hapus',ic('lipat'),'l')}</div><div>${b('hal',KTK.hal?'ABC':'123','l')}${b(',',',')}${b('spasi','Spasi','sp')}${b('.','.')}${b('kirim',KTK.on&&KTK.on.id=='chi'?'Kirim':'Oke','l ok')}</div>`;lihat()},
 lihat=()=>{const e=KTK.on,p=E.querySelector('p');if(!e||!p)return;const a=e.selectionStart??e.value.length,i=document.createElement('i');p.replaceChildren(e.value.slice(0,a),i,e.value.slice(a));if(!e.value){const s=document.createElement('s');s.textContent=e.placeholder||'';p.append(s)}i.scrollIntoView({block:'nearest',inline:'nearest'})},
 ubah=(t,hps)=>{const e=KTK.on;let a=e.selectionStart??e.value.length,b=e.selectionEnd??a;if(hps){if(a==b){if(!a)return;a-=[...e.value.slice(0,a)].pop().length}}else if(e.maxLength>0&&e.value.length-(b-a)+t.length>e.maxLength)return;e.setRangeText(t,a,b,'end');KTK.ub=1;e.dispatchEvent(new Event('input',{bubbles:true}))},
 stop=()=>{clearInterval(KTK.ul);clearTimeout(KTK.ul)},
 pencet=k=>{const e=KTK.on;if(!e)return;if(k=='tutup')return e.blur();if(k=='shift'){KTK.sf=!KTK.sf;return gambar()}if(k=='hal'){KTK.hal=KTK.hal?0:1;return gambar()}
  if(k=='kirim'){if(e.form)e.form.requestSubmit();if(e.id!='chi')e.blur();return lihat()}
  if(k=='hapus')ubah('',1);else ubah(k=='spasi'?' ':k);if(KTK.sf&&k.length==1){KTK.sf=0;gambar()}else lihat()};
 // sebelum fokus: papan ketik bawaan HP dimatiin dulu
 addEventListener('pointerdown',e=>{if(!bisa(e.target))return;const t=e.target;if(rot&&coarse){if(t.inputMode!='none'){t.dataset.im=t.inputMode;t.inputMode='none'}}else if('im' in t.dataset){t.inputMode=t.dataset.im;delete t.dataset.im}},true);
 document.addEventListener('focusin',e=>{if(!rot||!coarse||!bisa(e.target))return;e.target.inputMode='none';KTK.on=e.target;KTK.ub=0;KTK.hal=e.target.dataset.ai?1:0;KTK.sf=!e.target.value;E.hidden=false;$('#app').classList.add('ktk');gambar()});
 document.addEventListener('focusout',e=>{if(e.target!=KTK.on)return;stop();const t=KTK.on,u=KTK.ub;KTK.on=null;E.hidden=true;$('#app').classList.remove('ktk');if(u&&t.isConnected)t.dispatchEvent(new Event('change',{bubbles:true}))});
 document.addEventListener('selectionchange',()=>{if(KTK.on)lihat()});
 E.addEventListener('pointerdown',e=>{e.preventDefault();e.stopPropagation();const b=e.target.closest('[data-kt]');if(!b)return;const k=b.dataset.kt;audio();snd('pop');stop();pencet(k);if(k=='hapus')KTK.ul=setTimeout(()=>{KTK.ul=setInterval(()=>pencet('hapus'),70)},420)});
 for(const t of['mousedown','touchstart','click'])E.addEventListener(t,e=>{e.preventDefault();e.stopPropagation()},{passive:false});for(const t of['pointerup','pointercancel'])addEventListener(t,stop);
 addEventListener('resize',()=>{if(KTK.on&&(innerWidth>innerHeight))KTK.on.blur()})}
