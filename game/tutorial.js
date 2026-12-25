// ===== tutorial pemain baru: modal 500 koin, dipaksa belanja, mancing sekali, terus jual ikan =====
// sv.tu: 0 belum dicek, 1 sapaan, 2 belanja, 3 mancing, 4 jual, 5 penutup, 99 kelar.
// Petunjuknya dihitung dari keadaan game sekarang, bukan dari urutan klik, jadi kalau game ketutup di tengah jalan tetap nyambung
const TUM=500,TU={el:null,k:'',ok:null,t0:0,bebas:0,nx:null,r:''};
const tuJalan=()=>mode=='play'&&sv.tu>0&&sv.tu<99,tuTahan=()=>tuJalan()&&(sv.tu==3||sv.tu==4);
function tuMulai(){if((sv.tu==1||sv.tu==2)&&sv.c==TUM&&!sv.n&&sv.rods.length<2&&sv.hooks.length<2){sv.rods=[];sv.hooks=[]}if(sv.tu)return;const baru=!window.TANPATU&&!sv.n&&!sv.xp&&!sv.c&&sv.rods.length<2&&sv.hooks.length<2&&!Object.keys(sv.bait).length;sv.tu=baru?1:99;if(baru){sv.c=TUM;sv.rods=[];sv.hooks=[]}save();ui()}
const tuBeli=()=>!sv.rods.length?['rod','[data-sk="rod"][data-i="0"]','pancingan pertama kamu: '+RODS[0].n]:!sv.hooks.length?['hook','[data-sk="hook"][data-i="0"]',HOOKS[0].n]:!(sv.bait[BAITS[0].id]>0)?['bait','[data-ub="0"]','umpan '+BAITS[0].n]:null;
// balikin [elemen yang boleh dipencet, tulisan, langkah, tombol lanjut, tap di mana aja]
function tuArah(){const n=s=>{const e=$(s);return e&&!e.disabled&&e.getClientRects().length?e:null};
 if(sv.tu==1)return[null,'Halo '+(sv.nick||'Pemancing')+'! Ini modal awal kamu: '+rp(TUM)+' koin. Kamu belum punya pancingan, jadi kita beli dulu, terus langsung nyoba mancing.',0,'Ayo mulai'];
 if(sv.tu==2){const q=tuBeli();if(!q){sv.tu=3;save();return tuArah()}
  if(!tab)return[n('#menub'),'Pencet tombol menu.',1];if(tab=='menu')return[n('[data-t="luck"]'),'Buka Shop.',1];
  if(!['luck','mut','bait','hook','rod','boat','wx','vip'].includes(tab)){open('');return[null,'',1]}
  if(tab!=q[0])return[n('[data-nav="'+q[0]+'"]'),{rod:'Pilih Pancingan.',hook:'Sekarang pilih Kail.',bait:'Terakhir, pilih Umpan.'}[q[0]],1];
  return[n(q[1]),'Beli '+q[2]+'.',1]}
 if(sv.tu==3){if(bagN()>0){sv.tu=4;save();return tuArah()}if(tab)return[n('#px'),'Alat kamu lengkap. Tutup dulu tokonya.',2];const s=FS.s;
  if(s=='idle')return[n('#act'),'Pencet pancingan ini buat lempar kail.',2];
  return[null,s=='bite'?'Disambar! Tap layar sekarang!':s=='reel'?'Tap-tap layar terus sampai ikannya naik!':s=='show'?'Dapat! Tap layar buat masukin ke tas.':'Tunggu sampai muncul tanda seru.',2,'',1]}
 if(sv.tu==4){if(!bagN()){sv.tu=5;save();return tuArah()}if(tab=='sell')return[n('[data-s="all"]'),'Pencet Semua buat jual ikannya.',3];
  if(tab=='menu')return[n('[data-t="bag"]'),'Buka Tas.',3];if(tab=='bag')return[n('[data-go]'),'Pencet ini buat jalan ke toko ikan.',3];if(tab){open('');return[null,'',3]}
  if(FS.s!='idle')return[null,'Dapat ikan pertama!',3];if(P.go)return[null,'Kamu lagi jalan ke toko ikan.',3];const j=n('#sellb');return j?[j,'Pencet Jual ikan.',3]:[n('#menub'),'Ikan pertama kamu dapat! Sekarang jual. Pencet menu.',3]}
 return[null,'Mantap, kamu udah bisa mancing, belanja, dan jual ikan! '+(lvB(MINL.auto)?'':'Mancing otomatis kebuka di level '+MINL.auto+'. ')+'Selamat mancing!',0,'Main']}
{const E=document.createElement('div');E.id='tut';E.hidden=true;E.innerHTML='<div class="lb1" hidden></div><svg class="tgn" viewBox="0 0 32 32" aria-hidden="true" hidden><path d="M11 4.500a2.600 2.600 0 0 1 5.200 0V14l8 2.300q3 .9 2.500 4l-1 6q-.5 3.200-3.700 3.200h-6.500q-2.300 0-3.600-1.900L6 20.200q-1.300-2 .4-3.200 1.600-1 3.100.4L11 19z" fill="#fff8e6" stroke="#26385c" stroke-width="2" stroke-linejoin="round"/></svg><div class="tbx" role="status"><small></small><p></p><button hidden></button></div>';$('#app').append(E);TU.el=E;
 E.querySelector('button').onclick=()=>{if(sv.tu==1){sv.tu=2;save();snd('open')}else if(sv.tu==5){sv.tu=99;save();snd('win',2);if(tab)open('');ui()}tuStep()};
 // cuma tombol yang ditunjuk yang bisa dipencet
 const lolos=e=>{if(!tuJalan()||TU.bebas)return true;const t=e.target;if(!t||!t.closest)return true;if(t.closest('#awd,#title,#load,#tut button'))return true;if(TU.ok&&TU.ok.contains(t))return true;return!!TU.tap&&!t.closest('button,#panel,#chat,#pm,#ask')},
 tahan=e=>{if(lolos(e))return;e.stopImmediatePropagation();if(e.cancelable)e.preventDefault();if(e.type=='pointerdown'&&!calm&&E.animate)E.querySelector('.tbx').animate([{scale:'1'},{scale:'1.05'},{scale:'1'}],{duration:220})};
 for(const t of['pointerdown','mousedown','touchstart','click','dblclick','wheel'])addEventListener(t,tahan,{capture:true,passive:false});
 addEventListener('keydown',e=>{if(!tuJalan()||TU.bebas)return;const k=e.key;if(k=='Tab')return;const t=e.target;if((k=='Enter'||k==' ')&&(t.closest&&t.closest('#awd,#tut button')||TU.ok&&TU.ok.contains(t)))return;if(k==' '&&(TU.tap||TU.ok&&TU.ok.id=='act'))return;e.stopImmediatePropagation();e.preventDefault()},true)}
function tuStep(){const E=TU.el,on=tuJalan()&&$('#awd')?.hidden!==false;$('#app').classList.toggle('tut',tuJalan());if(!on){E.hidden=true;return}
 const[el,x,k,b,tp]=tuArah();if(!tuJalan())return;const now=performance.now(),[lb,tg,bx]=E.children;E.hidden=!x;TU.ok=el;TU.tap=!!tp;
 // jaga-jaga: kalau tombol yang ditunjuk nggak ketemu, jangan sampai pemainnya kekunci
 if(el||b||tp||P.go||FS.s!='idle'){TU.t0=now;TU.bebas=0}else if(now-TU.t0>8e3)TU.bebas=1;
 const key=x+'|'+k+'|'+(b||'');if(TU.k!=key){TU.k=key;bx.children[0].textContent=k?'Langkah '+k+' dari 3':'';bx.children[0].hidden=!k;bx.children[1].textContent=x;bx.children[2].hidden=!b;bx.children[2].textContent=b||'';bx.classList.toggle('mid',!!b);if(!calm&&bx.animate)bx.animate([{opacity:0,translate:'0 8px'},{opacity:1,translate:'0 0'}],{duration:200,easing:'ease-out'})}
 E.classList.toggle('glp',!!b);tg.style.display=el?"":"none";lb.hidden=!el;if(!el){TU.r='';bx.style.left='50%';bx.style.top=b?'50%':tp?'16px':vh-bx.offsetHeight-16+'px';bx.style.transform=b?'translate(-50%,-50%)':'translateX(-50%)';return}
 const C=el.closest('.car');if(C&&TU.c!=el){TU.c=el;const s=el.closest('.sk1');if(s)C.scrollLeft=s.offsetLeft-(C.clientWidth-s.offsetWidth)/2}
 const r=el.getBoundingClientRect(),p=pt({clientX:r.left,clientY:r.top}),q=pt({clientX:r.right,clientY:r.bottom}),x0=min(p[0],q[0]),x1=max(p[0],q[0]),y0=min(p[1],q[1]),y1=max(p[1],q[1]),R0=[x0,y0,x1,y1].map(Math.round).join()+key;if(TU.r==R0)return;TU.r=R0;
 lb.style.cssText=`left:${x0-6}px;top:${y0-6}px;width:${x1-x0+12}px;height:${y1-y0+12}px;border-radius:${el.id=='act'||el.id=='px'?'50%':'8px'}`;
 // jari di bawah tombol, atau di atasnya kalau mepet ke bawah
 const cx=(x0+x1)/2,cy=(y0+y1)/2,at=y1+46>vh;tg.style.left=cl(cx-8,4,vw-48)+'px';tg.style.top=(at?y0-44:y1-4)+'px';tg.classList.toggle('blk',at);
 // kotak tulisan ditaruh di sisi yang paling lega
 const w=bx.offsetWidth,h=bx.offsetHeight,g=54,L=[[vh-y1-g-h,cl(cx-w/2,10,vw-w-10),y1+g],[y0-g-h,cl(cx-w/2,10,vw-w-10),y0-g-h],[x0-26-w,x0-26-w,cl(cy-h/2,10,vh-h-10)],[vw-x1-26-w,x1+26,cl(cy-h/2,10,vh-h-10)]].sort((a,b)=>b[0]-a[0])[0];bx.style.transform='none';bx.style.left=max(8,L[1])+'px';bx.style.top=cl(L[2],8,max(8,vh-h-8))+'px'}
