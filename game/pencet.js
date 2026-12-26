// ===== semua tombol: mengecil halus waktu ditekan, tetap kecil selama ditahan, membal pelan waktu dilepas =====
// Banyak layar digambar ulang waktu tombolnya diklik, jadi tombol lama keganti di tengah animasi. Animasi dan warnanya diterusin ke tombol penggantinya
const PCT={b:null,t:0,s:1,g:null},skalaB=b=>{const v=parseFloat(getComputedStyle(b).scale);return isFinite(v)?v:1};
const kunciB=b=>b.id?'#'+CSS.escape(b.id):b.tagName.toLowerCase()+[...b.attributes].filter(a=>a.name.startsWith('data-')).map(a=>`[${a.name}="${CSS.escape(a.value)}"]`).join('');
const warnaB=e=>{const c=getComputedStyle(e);return[c.backgroundColor,c.color]};
function animB(b,F,o){for(const a of b.getAnimations())if(a.id=='pct')a.cancel();const a=b.animate(F,{fill:'forwards',...o});a.id='pct';return a}
function tekan(b,e){if(calm||!b.animate)return;if(PCT.b)lepasB();const L=b.getBoundingClientRect().width/sca,s=L>240?.965:L>120?.94:.88;PCT.b=b;PCT.id=e&&e.pointerId;PCT.t=performance.now();PCT.s=s;
 // tombol sejenis di sebelahnya ikut dicatat, soalnya pilihan yang lama juga ganti warna
 const G=b.parentElement?[...b.parentElement.children].filter(x=>x.tagName=='BUTTON').slice(0,24):[b],k=kunciB(b);PCT.g={k,i:[...document.querySelectorAll(k)].indexOf(b),b,s,w:G.map(x=>[kunciB(x),x,...warnaB(x)])};
 animB(b,[{scale:String(skalaB(b))},{scale:String(s)}],{duration:130,easing:'cubic-bezier(.35,.2,.3,1)'})}
function balikB(b,dari,tunda=0){if(!b.isConnected)return;const a=animB(b,[{scale:String(dari),easing:'cubic-bezier(.3,0,.25,1)'},{scale:String(1+(1-PCT.s)*.38),offset:.5,easing:'cubic-bezier(.4,0,.4,1)'},{scale:'1'}],{duration:340,delay:tunda});a.onfinish=()=>a.cancel()}
function lepasB(){const b=PCT.b;if(!b)return;PCT.b=null;const sisa=max(0,130-(performance.now()-PCT.t));balikB(b,sisa>20?PCT.s:skalaB(b),sisa)}
for(const t of['pointerup','pointercancel'])addEventListener(t,e=>{if(PCT.b&&(PCT.id==null||e.pointerId==PCT.id))lepasB()},true);addEventListener('blur',lepasB);
document.addEventListener('click',()=>{const g=PCT.g;PCT.g=null;if(!g||calm)return;setTimeout(()=>{let n=g.b;if(!n.isConnected){n=document.querySelectorAll(g.k)[g.i]||null;if(n&&n.getClientRects().length)balikB(n,g.s)}
 if(!n||!n.parentElement)return;const S=[...n.parentElement.children];for(const[k,x,bg,c]of g.w){const y=x.isConnected?null:S.find(q=>q.matches(k));if(!y)continue;const[b2,c2]=warnaB(y);if(b2!=bg||c2!=c)y.animate([{backgroundColor:bg,color:c},{backgroundColor:b2,color:c2}],{duration:200,easing:'ease-out'})}},0)},true);
