// ===== versi baru: HP yang masih buka versi lama dikasih tahu, biar semua pemain satu versi =====
// Di layar judul atau pas balik dari aplikasi lain langsung dibuka ulang. Lagi main: muncul tombol, dipencet kalau udah siap
{let ada='',cek=0,pergi=0,tb=null;const ulang=async()=>{try{sessionStorage.setItem('kr-v',ada)}catch(e){}save();if(AWN.m.k)await Promise.race([awKirim(),new Promise(r=>setTimeout(r,5000))]);await KRN.tutup();AWN.beku=1;location.reload()},
 // server masih ngasih halaman lama padahal udah dibuka ulang: jangan muter terus
 sudah=()=>{try{return sessionStorage.getItem('kr-v')==ada}catch(e){return true}},sepi=()=>mode=='title'?!MK&&!lgB&&$('#awd').hidden:FS.s=='idle'&&!tab&&!cOpen&&!P.sail&&!sv.gp.f&&!tuJalan(),
 tombol=()=>{if(tb)return;tb=document.createElement('button');tb.id='baru';tb.textContent='Ada versi baru, pencet buat refresh';tb.onclick=()=>{tb.disabled=true;tb.textContent='Nyimpan dulu';ulang()};$('#hud').append(tb)},
 lihat=async balik=>{if(!window.VERSI||AWN.beku||Date.now()-cek<2e4)return;cek=Date.now();try{const r=await fetch('versi.json',{cache:'no-store'});if(!r.ok)return;const v=(await r.json()).v;if(typeof v!='string'||v==VERSI)return;ada=v}catch(e){return}if(sudah())return tombol();if(sepi()&&(balik||mode=='title'))ulang();else tombol()};
 setInterval(()=>{if(!document.hidden)lihat()},12e4);setTimeout(lihat,3e3);document.addEventListener('visibilitychange',()=>{if(document.hidden)pergi=Date.now();else lihat(Date.now()-pergi>3e4)});window.cekVersi=b=>{cek=0;return lihat(b)}}
