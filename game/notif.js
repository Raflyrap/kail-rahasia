// ===== notifikasi: satu baris tulisan di tengah atas, "label: isi", isinya berwarna. Bunyinya lonceng "teng teng" racikan sendiri =====
const NFB={};let nfT=0,toT=0,baT=0;
// dua pukulan lonceng logam. k = kelangkaan: makin langka makin terang, Mitos dan Secret dapat pukulan ketiga
function nfRacik(k){const R=32000,hit=k>2?[0,.17,.34]:[0,.17],D=1.35+.17*(hit.length-1),o=new Float32Array(floor(D*R)),f0=[1046.5,1046.5,1174.7,1174.7,1318.5][k];
 hit.forEach((t,h)=>{const f=k>2&&h==2?f0*1.5:f0,s=floor(t*R),amp=[.8,1,1][h];for(const[m,a,d]of[[.5,.16,.75],[1,1,.62],[1.003,.45,.7],[2.0,.38,.36],[2.74,.42+.05*k,.24],[4.07,.24+.05*k,.13],[5.43,.15+.04*k,.08],[8.2,.08,.04]]){const w=2*PI*f*m/R;for(let i=0;s+i<o.length;i++){const e=Math.exp(-i/(d*.62*R));if(e<.0008)break;o[s+i]+=S(w*i)*a*amp*e*min(1,i/28)}}
  for(let i=0;i<R*.012;i++)o[s+i]+=(rand()*2-1)*.35*Math.exp(-i/(R*.0025))});
 let p=0;for(const v of o)p=max(p,abs(v));const F=floor(.08*R);for(let i=0;i<o.length;i++)o[i]*=.8/p*min(1,(o.length-i)/F);return o}
function teng(k=1){if(!AC||!sv.sfx||AC.state!='running')return;const n=AC.currentTime;if(n-nfT<.45)return;nfT=n;k=cl(floor(k),0,4);if(!NFB[k]){const a=nfRacik(k);NFB[k]=AC.createBuffer(1,a.length,32000);NFB[k].getChannelData(0).set(a)}const s=AC.createBufferSource(),g=AC.createGain();s.buffer=NFB[k];g.gain.value=.42;s.connect(g).connect(SG);s.start()}
function nfIsi(e,s,c,img){const i=c===null?-1:s.indexOf(': '),v=document.createElement('b');e.replaceChildren();if(i>0){e.append(s.slice(0,i+2));v.textContent=s.slice(i+2)}else v.textContent=s;v.style.color=i>0?c||'#ffd257':c||'';e.append(v);if(img){const m=new Image();m.src=img;m.alt='';e.append(m)}}
const nfOn=(e,l)=>{e.style.setProperty('--l',l+'s');e.classList.remove('on','rgb');void e.offsetWidth;e.classList.add('on')};
function toast(s,l=1.8,c,img){const b=$('#toast');l=max(l,2);nfIsi(b,s,c,img);nfOn(b,l);clearTimeout(toT);toT=setTimeout(()=>b.classList.remove('on'),l*1000+300);teng(1)}
function banner(s,c){const b=$('#ban');nfIsi(b,s,c);nfOn(b,2.6);clearTimeout(baT);baT=setTimeout(()=>b.classList.remove('on','rgb'),2900);teng(2)}
