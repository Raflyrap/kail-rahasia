// ===== pembukaan: di bawah laut selama memuat, judul keangkat kail, terus "tap di mana aja" =====
// kelas di #buka: (kosong) = di bawah air, naik = judul keluar dari laut, selam = nyebur lagi waktu ditap, keluar = airnya turun dan hilang
var BKA={on:0};
{const o=$('#buka'),el=(c,s,x='')=>{const e=document.createElement('i');e.className=c;e.style.cssText=s;e.textContent=x;return e};
 const selesai=()=>{BKA.on=0;$('#app').classList.remove('opn');o.className='keluar';setTimeout(()=>{o.hidden=true;o.replaceChildren()},calm?250:900)};
 // percikan waktu judulnya nembus permukaan
 const ciprat=()=>{const f=document.createDocumentFragment();for(let i=0;i<22;i++){const a=(i/21-.5)*2,z=5+rand()*13;f.append(el('tts',`left:${50+a*21}%;width:${z}px;height:${z}px;--x:${(a*170+(rand()-.5)*60).toFixed()}px;--y:${(-90-rand()*170*(1.15-abs(a))).toFixed()}px;animation-delay:${(.62+rand()*.16).toFixed(2)}s`))}for(let i=0;i<9;i++)f.append(el('nts',`left:${31+i*4.8}%;animation-delay:${(1.25+rand()*1.9).toFixed(2)}s`));o.append(f)};
 const mulai=()=>{if(window.E&&!/buka/.test(location.hash)){o.hidden=true;$('#app').classList.remove('opn');if(window.BKS&&BKS.stop)BKS.stop();return}
  BKA.on=1;camGoal(1);if(window.BKS&&BKS.naik())setTimeout(audio,1500);if(!calm)ciprat();o.classList.add('naik');o.setAttribute('aria-label','Tap di mana aja buat masuk');o.focus({preventScroll:true})};
 // HP yang udah pernah masuk langsung main; yang belum dikasih pilihan masuk
 const bisa=()=>sv.acc&&sv.nick&&!$('#go').hidden,masuk=()=>{let n=0;const cek=()=>{const g=bisa(),d=$('#awd');if(g&&$('#go').disabled&&(!d||d.hidden)&&n++<80){$('#bkt').textContent='Ngecek progres';o.classList.add('nunggu');return setTimeout(cek,100)}
   if(g&&!$('#go').disabled)start();BKA.on=0;camGoal(1);selesai()};cek()};
 const tap=()=>{if(!BKA.on||BKA.j)return;BKA.j=1;audio();if(window.BKS)BKS.celup();else snd('cast');o.classList.add('selam');setTimeout(masuk,calm?120:520)};
 o.addEventListener('click',tap);o.addEventListener('keydown',e=>{if(e.key=='Enter'||e.key==' '){e.preventDefault();tap()}});
 // kamera: rendah di atas air, menghadap dermaga, pelan-pelan naik dan geser
 BKA.kam=y=>{const k=calm?1:1-Math.exp(-max(0,T-(BKA.t0??=T))*1.1),a=P.f+.42+S(T*.13)*.09,D=10.5-k*1.2;GP.set(P.x+S(a)*D,y+.5+k*1.5,P.z+K(a)*D);const j=vw/vh>1.5?4.7:3;GL.set(P.x-K(a)*j,y+2.9-k*.2,P.z+S(a)*j)};
 // layar masuk: lebih dekat, karakternya di kanan menghadap pemain, pulau di belakangnya. Sesekali dadah
 BKA.dekat=y=>{const w=calm?0:1,a=P.f-.42+S(T*.21)*.07*w,D=5.9+S(T*.16)*.2*w,j=vw/vh>1.9?2.5:vw/vh>1.5?2:1.3;GP.set(P.x+S(a)*D,y+1.75+S(T*.27)*.14*w,P.z+K(a)*D);GL.set(P.x-K(a)*j,y+2.12,P.z+S(a)*j)};
 if(!calm)setInterval(()=>{if(mode=='title'&&!MK&&!BKA.on&&!document.hidden)HR.play('greet',.2,2)},7500);
 BKA.mulai=mulai}
