// ===== setelan: nilai awal, grafis, volume =====
const ST0={q:'auto',dt:2,px:2,sh:1,gr:2,fx:1,fps:0,sn:1,shk:1,vm:1,vb:.8,vs:1,va:.8,vu:.8,vv:1,mg:1,ma:1,mm:1,cs:1,iy:0,hb:1,jf:1,bz:1,tk:1,hn:0,ht:0,hl:0},st={...ST0},STR={dt:2,px:3,sh:2,gr:3,fx:1,fps:2,bz:2},GPR={rendah:{dt:0,px:0,sh:0,gr:1,fx:0},sedang:{dt:1,px:1,sh:0,gr:1,fx:1},tinggi:{dt:2,px:2,sh:1,gr:2,fx:1},ultra:{dt:2,px:3,sh:2,gr:3,fx:1}};
function stFix(o){Object.assign(st,ST0);if(o&&typeof o=='object'){if(o.nm===0&&o.hn==null)st.hn=st.ht=st.hl=1;for(const k in ST0){const v=o[k];if(k=='q'){if(v=='auto'||v=='kustom'||GPR[v])st.q=v}else if(typeof v=='number'&&isFinite(v))st[k]=k in STR?cl(Math.round(v),0,STR[k]):cl(v,0,k=='cs'||k=='mg'?2:1)}}}
const nmSembunyi=()=>!!(st.hn&&st.ht&&st.hl);
// keadaan grafis otomatis (jalannya di lancar.js). HP mulai dari sedang, terus inget level terakhir
const CKF={on:0,no:0,h:[]},MTU={r:0,n:0,s:0,f:0,b:0,g:0,naik:0,t0:0,no:0,w:0},MTK=()=>KEY+'-mutu',mtAwal=()=>{MTU.r=0;MTU.b=MTU.g=0;if(!coarse)return 0;let v=1;try{v=+localStorage.getItem(MTK())||1}catch(e){}if(v>2){MTU.r=1;v=2}return cl(v,1,2)};
// mutu yang lagi dipakai: px = ketajaman, sh = bayangan, gr = rumput
const GQ=()=>AMAN?{px:.8,sh:0,gr:0}:st.q=='auto'?{px:MTU.r?.6:[1.7,1.25,.8][+low],sh:low||coarse?0:1,gr:2-low}:{px:[.8,1.25,1.7,2.4][st.px],sh:st.sh,gr:st.gr};
function gfxApply(){if(AMAN)low=2;else if(st.q!='auto'){low=2-st.dt;MTU.r=0}resize();$('#app').dataset.bz=st.bz;for(const k of['hn','ht','hl'])$('#app').classList.toggle(k.replace('h','hd'),!!st[k]);$('#fps').hidden=!st.sn}
const bgm=()=>sv.mus?1.1*st.vb:0,still=()=>calm||!st.shk;
