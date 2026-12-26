// ===== setelan: nilai awal, grafis, volume =====
const ST0={q:'auto',dt:2,px:2,sh:1,gr:2,fx:1,fps:0,sn:1,shk:1,vm:1,vb:.8,vs:1,va:.8,vu:.8,vv:1,mg:1,ma:1,mm:1,cs:1,iy:0,hb:1,jf:1,bz:1,nm:1,tk:1},st={...ST0},STR={dt:2,px:3,sh:2,gr:3,fx:1,fps:2,bz:2},GPR={rendah:{dt:0,px:0,sh:0,gr:1,fx:0},sedang:{dt:1,px:1,sh:0,gr:1,fx:1},tinggi:{dt:2,px:2,sh:1,gr:2,fx:1},ultra:{dt:2,px:3,sh:2,gr:3,fx:1}};
function stFix(o){Object.assign(st,ST0);if(o&&typeof o=='object')for(const k in ST0){const v=o[k];if(k=='q'){if(v=='auto'||v=='kustom'||GPR[v])st.q=v}else if(typeof v=='number'&&isFinite(v))st[k]=k in STR?cl(Math.round(v),0,STR[k]):cl(v,0,k=='cs'||k=='mg'?2:1)}}
// mutu yang lagi dipakai: px = ketajaman, sh = bayangan, gr = rumput
const GQ=()=>AMAN?{px:.8,sh:0,gr:0}:st.q=='auto'?{px:[1.7,1.25,.8][+low],sh:low?0:1,gr:2-low}:{px:[.8,1.25,1.7,2.4][st.px],sh:st.sh,gr:st.gr};
function gfxApply(){if(AMAN)low=2;else if(st.q!='auto')low=2-st.dt;resize();$('#app').dataset.bz=st.bz;$('#fps').hidden=!st.sn}
const bgm=()=>sv.mus?1.1*st.vb:0,still=()=>calm||!st.shk;
