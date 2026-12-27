// ===== grafis otomatis: HP mulai dari yang enteng, bukan yang paling berat. Turun cepat kalau berat, naik pelan kalau longgar =====
// Bayangan nggak pernah nyala sendiri di HP: nyalain atau matiinnya maksa HP ngerakit ulang semua bahan gambar, dan itu yang bikin tersendat lama
// low: 0 tinggi, 1 sedang, 2 rendah. MTU.r = paling irit, di bawah rendah
const mtSimpan=()=>{if(coarse)try{localStorage.setItem(MTK(),low+MTU.r)}catch(e){}};
// ----- rem keramaian: kalau berat waktu ada pemain lain, yang diirit duluan aura dan jumlah orang yang digambar, bukan grafisnya -----
// n: 0 biasa, 1 aura orang lain cuma yang terdekat, 2 tanpa aura orang lain dan satu orang lebih sedikit, 3 dua orang terdekat aja
const RMI={n:0,b:0,g:0,t:8},rmOrang=()=>{const m=low>1?3-MTU.r:low?4:6;return RMI.n>2?min(m,2):max(1,m-(RMI.n>1?1:0))},
 rmAura=(o,k)=>{const m=low>1?1:low?2:6,r=o.rk||0;return RMI.n>1?0:r<(RMI.n?1:k?low?1:4:m)?1:0};
function rmStep(f){let n=0;for(const o of PE.values())if(o.g)n++;if(!n){RMI.b=RMI.g=0;if(RMI.n&&PE.size<2){RMI.n=0;RMI.t=8}return}
 if(f<40){RMI.g=0;if(RMI.n<3&&++RMI.b>=2){RMI.b=0;RMI.n++;RMI.t=min(60,RMI.t*1.5)}}else{RMI.b=0;if(f>54&&RMI.n){if(++RMI.g>=RMI.t){RMI.g=0;RMI.n--}}else RMI.g=0}}
// dipanggil tiap frame, dinilai tiap sedetik. raw di atas 1 detik = habis pindah aplikasi, nggak dihitung
function mutuStep(raw){if(raw>1||CKF.on){MTU.n=MTU.s=0;return}MTU.n++;MTU.s+=raw;if(MTU.s<1)return;const f=MTU.f=MTU.n/MTU.s;MTU.n=MTU.s=0;if(mode=='play'&&!(st.fps>1))rmStep(f);if(st.q!='auto'||AMAN||mode!='play'||st.fps>1)return;if(++MTU.w<4)return;
 const lv=+low+MTU.r;if(f<28&&lv<3){MTU.g=0;MTU.b+=f<15?2:1;if(MTU.b>=4){MTU.b=0;MTU.w=0;if(MTU.naik)MTU.naik=2;if(lv>1)MTU.r=low=1;low=lv<1?1:2;resize();mtSimpan()}}
 else{MTU.b=max(0,MTU.b-1);const m=coarse?1:0;if(f>50&&lv>m&&MTU.naik<2){if(++MTU.g>=20){MTU.g=0;MTU.w=0;MTU.naik=1;if(MTU.r)MTU.r=0;else low=lv-1;resize();mtSimpan()}}else MTU.g=0}}
// badan sendiri ikut versi irit kalau grafisnya rendah, sama kayak pemain lain
{const m=HR.m;m.onBeforeRender=()=>{const g=m.geometry;if(g.lod&&(low>1||low&&hyp(cam.position.x-P.x,cam.position.z-P.z)>4))g.setDrawRange(g.lod[0],g.lod[1])};m.onAfterRender=()=>{const g=m.geometry;if(g.lod)g.setDrawRange(0,g.lod[0])}}
// ===== Tes FPS: bagian gambar dimatiin satu-satu, jadi ketahuan mana yang bikin berat di HP itu =====
const gpuN=()=>{try{const g=R.getContext(),x=g.getExtension('WEBGL_debug_renderer_info');return clean(String(g.getParameter(x?x.UNMASKED_RENDERER_WEBGL:g.RENDERER)),70)}catch(e){return'?'}},
 hpN=()=>(Math.round(MTU.f)+' FPS, grafis '+st.q+' '+low+MTU.r+', layar '+innerWidth+'x'+innerHeight+'x'+Math.round(devicePixelRatio*10)/10+', '+gpuN()+', '+(window.VERSI||'')+' '+navigator.userAgent).slice(0,330);
async function cekFps(){if(CKF.on||mode!='play')return;if(FS.s!='idle')return toast('Selesaiin mancingnya dulu');open('');CKF.on=1;const hs=[],w=t=>new Promise(r=>setTimeout(r,t)),sem=f=>{const L=[];sc.traverse(m=>{if((m.isMesh||m.isPoints)&&f(m)){L.push([m,m.layers.mask]);m.layers.mask=0}});return()=>{for(const[m,k]of L)m.layers.mask=k}},px=p=>{const a=R.getPixelRatio();R.setPixelRatio(p);return()=>R.setPixelRatio(a)};
 const uk=async(n,f)=>{const b=f?f():0;try{await w(350);let k=0,j=1;const t=performance.now(),h=()=>{k++;if(j)requestAnimationFrame(h)};requestAnimationFrame(h);await w(1300);j=0;hs.push(n+' '+Math.round(k*1000/(performance.now()-t)))}finally{if(b)b()}};
 try{toast('Tes FPS jalan, tunggu 15 detik dan jangan disentuh',5);await uk('biasa');await uk('tanpa 3D',()=>{CKF.no=1;return()=>{CKF.no=0}});await uk('kosong',()=>sem(()=>1));await uk('buram',()=>px(.4));await uk('tanpa orang',()=>sem(m=>m.isSkinnedMesh));await uk('tanpa kembaran',()=>sem(m=>m.isInstancedMesh));await uk('tanpa tembus',()=>sem(m=>[].concat(m.material)[0].transparent));await uk('tanpa bahan khusus',()=>sem(m=>[].concat(m.material)[0].isShaderMaterial));await uk('biasa lagi')}finally{CKF.on=0;CKF.no=0}
 CKF.h=hs;const i=snSlot(),x='TES FPS\n'+hs.join('\n');if(!SRN.ok||i===undefined)return toast(hs[0]+' FPS. Belum bisa dikirim, coba lagi nanti',5);
 try{await SRN.db.saranKirim(i,{n:myNick(),x,j:2,k:myK(),d:hpN()});toast('Hasil tes terkirim, makasih!',4)}catch(e){toast('Gagal kirim, cek internet kamu',3)}}
