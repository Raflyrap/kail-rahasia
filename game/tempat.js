// ===== mulai dari tempat terakhir, sama tanda sinyal =====
// sv.ps = titik darat terakhir: i pulau, x z posisi, f hadap. Lagi di laut nggak dicatat, jadi baliknya ke titik darat sebelum naik perahu
function posCatat(){if(mode!='play'||P.sail||P.np||FM||PLG||sv.isl!=IS||tuJalan())return;const r=v=>Math.round(v*100)/100;sv.ps={i:IS,x:r(P.x),z:r(P.z),f:r(P.f)}}
const bisaDiri=(x,z)=>(shore(x,z)>.3||onPier(x,z))&&!obs.some(o=>hitO(o,x,z));
// pemain baru, pulau beda, atau titiknya sekarang ketutup benda: mulai di dermaga
function posBalik(){const q=sv.ps;if(!q||q.i!==IS||sv.isl!=IS||![q.x,q.z,q.f].every(Number.isFinite)||tuJalan()||!bisaDiri(q.x,q.z))return false;P.x=q.x;P.z=q.z;P.f=P.rf=camY=q.f;oy=0;camGoal(1);return true}
// sinyal: bolak-balik ke server mabar tiap 8 detik. Versi tanpa server cuma nanya ke browser
const SNY={ms:null,k:3};
function sinyalUi(){const e=$('#fps'),ms=SNY.ms,k=!navigator.onLine||ms===-1?0:ms==null?3:ms<130?4:ms<260?3:ms<500?2:1;if(e.dataset.s!=k)e.dataset.s=k;const t=k&&ms>0?Math.min(999,ms)+' ms':k?'':'Putus',m=$('#fpm');if(m.textContent!=t)m.textContent=t;e.setAttribute('aria-label',['Sinyal putus','Sinyal jelek','Sinyal lumayan','Sinyal bagus','Sinyal bagus banget'][k]+(ms>0?', '+ms+' milidetik':'')+', '+$('#fpv').textContent)}
// diambil yang paling kecil dari 3 ukuran terakhir, soalnya HP yang lagi berat bikin angkanya kegedean
{let j=0;const U=[];const cek=async()=>{if(j||document.hidden||mode!='play'||!st.sn||typeof KRN=='undefined'||!KRN.ping)return;j=1;try{const v=await KRN.ping();if(v){U.push(v);if(U.length>3)U.shift();SNY.ms=Math.min(...U)}}catch(e){U.length=0;SNY.ms=-1}j=0};setInterval(cek,8e3);setInterval(()=>{if(SNY.ms==null)cek()},1e3)}
