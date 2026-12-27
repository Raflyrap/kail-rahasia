// ===== level dan XP. VIP: duit dan XP dua kali, bebas iklan =====
const LVX=[12,40,130,600,4000],LMAX=100,butuh=n=>Math.round(12*n**1.55)*5,kaliV=()=>sv.vip?2:1,mkOn=()=>sv.vip&&sv.mk;
// gerbang iklan: game ini belum punya iklan. Nanti cek ini dulu sebelum nampilin apa pun
const bolehIklan=()=>!sv.vip;
// batas level: mancing otomatis 5, naik perahu 20, main di pulau lain 25. Owner bebas
const MINL={auto:5,perahu:20,pulau:25},lvB=n=>AD.own||myLv()>=n,kurang=(a,n)=>{snd('open');toast(a+' minimal level '+n+'. Kamu baru level '+myLv(),3.5)};let PLG=0;
function pulang(){setAuto(false);if(PLG)return;PLG=1;toast('Belum bisa mancing di '+ISL[sv.isl].n+', harus level '+MINL.pulau+'. Kamu dibalikin ke Pulau Kelapa buat farming dulu',4.5);setTimeout(()=>{PLG=0;if(mode=='play'&&sv.isl&&!P.sail&&!lvB(MINL.pulau)){if(tab)open('');warp(0)}},2000)}
const lvOf=x=>{let n=1;while(n<LMAX&&x>=butuh(n)){x-=butuh(n);n++}return[n,x,butuh(n)]},xpIkan=({f,w})=>Math.round(LVX[f.r]*(1+f.i*.3)*(.8+.5*cl((w-f.lo)/(f.hi-f.lo||1)))),myLv=()=>lvOf(sv.xp)[0];
// simpanan lama belum punya XP: dihitung dari ikan yang pernah ketangkap
function xpAwal(){if(sv.xp>=0&&isFinite(sv.xp))return;let x=0;for(const k in sv.alb)if(byId[k])x+=LVX[byId[k].r]*(1+byId[k].i*.3)*(sv.alb[k].n||0);sv.xp=Math.round(x)}
let lvT=0;function dapatXp(n){n=Math.round(n)*kaliV();if(AD.own){sv.xp+=n;save();return n}const a=myLv();sv.xp+=n;const b=myLv(),e=$('#lvx');e.textContent='+'+rpS(n)+' XP';e.classList.remove('on');void e.offsetWidth;e.classList.add('on');FS.xpb=1;if(b>a){let h=0;for(let i=a+1;i<=b;i++)h+=i*500;h*=kaliV();sv.c+=h;clearTimeout(lvT);const kabar=()=>{if(mode!='play')return;if($('#app').classList.contains('narik')){lvT=setTimeout(kabar,300);return}banner('Kamu naik level: '+b,'#ffd257');toast('Kamu dapat: '+rp(h)+' koin'+(a<MINL.auto&&b>=MINL.auto?'. Mancing otomatis kebuka!':''),4);snd('win',2);puff(P.x,2.6,P.z,'#ffd257',26,6,.8,1.2,4)};lvT=setTimeout(kabar,300)}save();hudLv();return n}
function hudLv(){$('#lvl').hidden=AD.own;const[n,x,b]=lvOf(sv.xp),m=n>=LMAX,k=n+':'+x;if(FS.lvk==k)return;FS.lvk=k;$('#lvn').textContent='Lv '+n;$('#lvb').style.width=(m?100:100*x/b)+'%';$('#lvl').setAttribute('aria-label','Level '+n+(m?', mentok':', '+rp(x)+' dari '+rp(b)+' XP'))}
$('#lvl').onclick=()=>{const[n,x,b]=lvOf(sv.xp);toast(n>=LMAX?'Level '+n+', udah mentok':`Level ${n}, ${rp(x)} dari ${rp(b)} XP. ${sv.vip?'VIP: XP x2':'VIP dapat XP x2'}`,3)};
const sw=(k,n,v)=>`<button class="tg" role="switch" aria-checked="${!!v}" ${k in sv?'data-k':'data-tg'}="${k}" aria-label="${n}"><i></i></button>`;
// ===== nama di atas kepala sendiri =====
const NSE=document.createElement('div');NSE.className='nt aku';NSE.ql=[];NSE.hidden=true;$('#hud').prepend(NSE);
function namaStep(){const s=FS.s,bc=balonStep(papan(NSE)),nd=!nmSembunyi()&&!!sv.nick;let on=(nd||bc)&&mode=='play'&&!tab&&!cineOn&&!FM&&s!='show'&&s!='land'&&s!='stow'&&(bc||$('#hint').hidden);if(on){HR.head.getWorldPosition(pv);pv.x=mix(pv.x,P.x,.6);pv.z=mix(pv.z,P.z,.6);pv.y+=HD.big&&HD.m?HD.m.position.y+HD.m.h*.5+.2-pv.y:crY(myLk(),sv.ch)+.22+(mkOn()?.42:0);pv.project(cam);on=pv.z<1&&abs(pv.x)<1.02&&abs(pv.y)<1.02}NSE.hidden=!on;if(!on)return;NSE.style.transform=`translate(${(pv.x+1)*vw/2}px,${(1-pv.y)*vh/2}px) translate(-50%,-100%)`;NSE.classList.toggle('bcx',!nd);papanIsi(NSE,sv.nick,rolAku(),AD.own?0:myLv(),gelAku())}
