/* suara layar memuat: dibikin di HP, nggak unduh apa-apa. Jalan sebelum three.js kebaca.
   Browser nahan suara sampai layar disentuh, jadi kalau ketahan munculin ajakan tap */
(()=>{let s={};try{s=JSON.parse(localStorage.getItem('kail-rahasia-1'))||{}}catch(e){}
const v=s.st||{},vol=s.sfx===false||v.mm===0?0:(v.vm??1)*(v.vs??1),C=window.AudioContext||window.webkitAudioContext,tip=document.getElementById('bks');if(!C||!vol)return;
let A,O,L,NB,mati=0,bunyi=0;const R=Math.random;
const siap=()=>{if(A)return;try{A=new C()}catch(e){return}window.BKS.A=A;O=A.createGain();O.gain.value=vol;O.connect(A.destination)};
const isiBising=()=>{NB=A.createBuffer(1,A.sampleRate*2,A.sampleRate);const d=NB.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=R()*2-1};
/* 9 detik suara bawah laut yang nyambung ke awal lagi: gemuruh, gelembung, paus di kejauhan */
const laut=()=>{const r=A.sampleRate,N=9*r|0,X=r>>1,b=A.createBuffer(1,N,r),d=b.getChannelData(0),t=new Float32Array(N+X);let a=0,c=0;for(let i=0;i<N+X;i++){a+=(R()*2-1-a)*.02;c+=(a-c)*.03;t[i]=c*4.2}for(let i=0;i<N;i++)d[i]=i<X?t[i]*(i/X)+t[N+i]*(1-i/X):t[i];
 const taruh=(t0,D,f)=>{for(let i=0,n=D*r|0,k=t0*r|0;i<n;i++)d[(k+i)%N]+=f(i/r,i/n)},gl=(t0,f,D,g)=>{let p=0;taruh(t0,D,(x,u)=>{p+=2*Math.PI*f*(1+u*u*1.1)/r;return Math.sin(p)*g*Math.min(1,u*14)*(1-u)**1.6})};
 for(let k=0;k<9;k++){const t0=.15+k+R()*.5,n=2+(R()*5|0);for(let j=0;j<n;j++)gl(t0+j*(.05+R()*.05),380+R()*620,.07+R()*.08,.05+R()*.07)}
 for(const[t0,f,g]of[[1.4,150,.11],[1.85,150,.045],[5.6,112,.1],[6.05,112,.04]]){let p=0;taruh(t0,2.4,(x,u)=>{p+=2*Math.PI*f*(1+.55*Math.sin(u*Math.PI*.9)-.35*u+.012*Math.sin(x*33))/r;return(Math.sin(p)+.35*Math.sin(p*2))*g*Math.sin(Math.PI*u)**1.5})}
 return b};
const mulai=()=>{if(bunyi||mati||A.state!='running')return;bunyi=1;tip.classList.remove('on');isiBising();L=A.createGain();const n=A.createBufferSource(),t=A.currentTime;n.buffer=laut();n.loop=true;L.gain.setValueAtTime(.0001,t);L.gain.linearRampToValueAtTime(.95,t+.7);n.connect(L).connect(O);n.start();L.src=n};
const buka=()=>{if(!A)siap();if(!A)return;if(A.state=='running')return mulai();const p=A.resume();p&&p.then(mulai,()=>{})},G=['pointerdown','pointerup','touchend','click','keydown'];
const lepas=()=>{for(const g of G)removeEventListener(g,buka,true)};
const nada=(f,t,D,g,w='sine',f2=f)=>{const o=A.createOscillator(),e=A.createGain();o.type=w;o.frequency.setValueAtTime(f,t);o.frequency.exponentialRampToValueAtTime(f2,t+D);e.gain.setValueAtTime(.0001,t);e.gain.linearRampToValueAtTime(g,t+.012);e.gain.exponentialRampToValueAtTime(.0008,t+D);o.connect(e).connect(O);o.start(t);o.stop(t+D+.03)},
desis=(f,f2,t,D,g,q=.8)=>{const n=A.createBufferSource(),b=A.createBiquadFilter(),e=A.createGain();n.buffer=NB;n.loop=true;b.type='bandpass';b.Q.value=q;b.frequency.setValueAtTime(f,t);b.frequency.exponentialRampToValueAtTime(f2,t+D);e.gain.setValueAtTime(.0001,t);e.gain.linearRampToValueAtTime(g,t+Math.min(.05,D*.2));e.gain.exponentialRampToValueAtTime(.0008,t+D);n.connect(b).connect(e).connect(O);n.start(t,R());n.stop(t+D+.03)};
const hidup=()=>A&&A.state=='running',redup=()=>{if(L){const t=A.currentTime;L.gain.cancelScheduledValues(t);L.gain.setTargetAtTime(0,t,.25);L.src.stop(t+1.6);L=null}};
window.BKS={A:null,
/* judul keangkat: gulungan muter, air kebelah, terus nada pembuka. Waktunya ngikut animasi di page.html */
naik(){mati=1;tip.classList.remove('on');redup();lepas();if(!hidup())return;if(!NB)isiBising();const t=A.currentTime+.02;for(let i=0;i<20;i++)desis(3200,2400,t+.38+i*.042,.03,.22,3);desis(260,2600,t+.3,.5,.4);desis(1900,420,t+.6,1.25,.75,.5);nada(170,t+.6,.4,.4,'sine',52);[293.7,440,587.3,740,880].forEach((f,i)=>{nada(f,t+1.02+i*.085,1.5,.13,'triangle');nada(f*2,t+1.02+i*.085,.8,.035)});nada(146.8,t+1.02,1.9,.16);return true},
/* nyebur waktu ditap */
celup(){if(!hidup())return;if(!NB)isiBising();const t=A.currentTime+.01;desis(2400,300,t,.75,.7,.5);nada(210,t,.35,.4,'sine',48);for(let i=0;i<6;i++){const f=420+R()*500;nada(f,t+.2+i*.07,.09,.1,'sine',f*1.9)}},
stop(){mati=1;lepas();redup();tip.classList.remove('on')}};
for(const g of G)addEventListener(g,buka,true);siap();if(A){A.onstatechange=mulai;mulai();const p=A.resume();p&&p.catch(()=>{})}
document.addEventListener('visibilitychange',()=>{if(!mati&&A&&bunyi)document.hidden?A.suspend():A.resume()});
setTimeout(()=>{if(!mati&&!bunyi)tip.classList.add('on')},600)})()
