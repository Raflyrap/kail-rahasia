// ===== perahu dipanggil dulu di dermaga. Tempatnya cuma satu per pulau, jadi gantian. 10 detik nggak dinaikin, ilang lagi =====
const PRH=10e3,BP={u:0,t0:0,i:0,w:0,dm:0,m:null,mk:'',lb:document.createElement('div')};BP.lb.className='prh';BP.lb.hidden=true;BP.lb.append(document.createElement('b'),document.createElement('span'));$('#hud').prepend(BP.lb);
const dockOf=k=>pierPt(5.6,-(1.75+.78+BOATS[k].cap*.055+(k==4?.9:0))),bwOn=o=>o.v.i==IS&&o.v.bw&&Date.now()-o.bwT<12e3,bsOn=o=>o.v.i==IS&&o.v.bs>0&&Date.now()-o.bsT<12e3;
// dicatat tiap data pemain masuk: kapan perahunya dipanggil, kapan terakhir gerak
function prhIn(o,v){const bs=floor(num(v.bs,0,BOATS.length)),bw=v.bw===1&&o.v.b>0?1:0;if(bw&&!o.bw0)o.bwT=Date.now();o.bw0=o.v.bw=bw;o.v.np=typeof v.np=='string'&&!o.v.b?v.np.slice(0,80):'';o.v.ns=floor(num(v.ns,0,10));{const m=!!o.v.np&&o.v.np==sayaP();if(m&&!o.num0&&mode=='play')toast(nmO(o)+' naik ke perahu kamu',2.5);o.num0=m}if(bs&&!o.bs0)o.bsT=Date.now();o.bs0=bs;o.v.bs=o.v.b?0:bs;if(!o.gx||hyp(o.gx[0]-o.v.x,o.gx[1]-o.v.z)>.8||o.gx[2]!=o.v.b){o.gx=[o.v.x,o.v.z,o.v.b];o.gt=Date.now()}}
// siapa yang lagi makai tempatnya. Yang diem lebih dari 14 detik (HP ketutup) nggak dihitung biar nggak macet selamanya
function penuh(){const[x,z]=dockOf(sv.boat),L=bLen(sv.boat);for(const o of PE.values()){const v=o.v;if(v.i!=IS)continue;if(bsOn(o))return o;if(v.b>0&&Date.now()-o.gt<14e3){const M=bLen(v.b-1),d=M*(v.b==6?.6:.42);if(hyp(v.x+S(v.bf)*d-x,v.z+K(v.bf)*d-z)<max(6,L+M+.8))return o}}return null}
const prhIlang=()=>{if(!BP.u)return;BP.u=0;boatM.visible=!!(P.sail&&!P.np);boatM.scale.setScalar(1);puff(BT.x,.8,BT.z,'#ffffff',18,4,1.2,.9)};
function panggil(){if(!lvB(MINL.perahu))return kurang('Naik perahu',MINL.perahu);const o=penuh();if(o){snd('open');return toast((bsOn(o)?'Perahu '+nmO(o)+' lagi nunggu dinaikin':'Perahu '+nmO(o)+' masih di situ')+'. Tunggu jalan dulu ya',3)}moor();BP.u=Date.now()+PRH;BP.t0=performance.now();BP.i=IS;snd('boat');for(let k=0;k<3;k++)ring(BT.x,BT.z,2+k*1.6,'#ffffff',.8,.4);puff(BT.x,.5,BT.z,'#dff6ff',22,5,1.2,1);netK='';netT=0;ui()}
// tujuan dari menu Pulau: begitu nyampe dermaga langsung naik. Kalau penuh, antre
function naikTujuan(){const o=BP.u?null:penuh(),k=navT;if(o){BP.w=1;P.go=0;ui();return toast('Perahu '+nmO(o)+' masih di situ. Kamu antre dulu, nanti naik sendiri',3.5)}BP.w=0;board();navT=k;P.ap=k!=null?1:0;ui()}
function perahuStep(){const n=Date.now(),main=mode=='play';
 if(BP.u&&(!main||BP.i!=IS||P.sail)){BP.u=0;boatM.scale.setScalar(1)}
 if(BP.u&&n>BP.u){prhIlang();toast('Perahunya ilang karena nggak dinaikin. Panggil lagi kalau mau',3)}
 // dua orang manggil barengan: yang kuncinya lebih kecil yang dapet
 if(BP.u&&performance.now()-BP.t0<1500)for(const o of PE.values())if(bsOn(o)&&o.K&&o.K<myK()){prhIlang();toast('Keduluan '+nmO(o)+'. Tunggu perahunya jalan dulu ya',3);break}
 if(BP.w){if(!main||P.sail||P.go)BP.w=0;else if(P.mv||navT==null){BP.w=0;navT=null;toast('Batal antre perahu')}else if(FS.s=='idle'&&!tab&&!penuh())naikTujuan()}
 // udah naik tapi nggak jalan-jalan: 10 detik juga, abis itu turun dan perahunya ilang
 {const d=dockPt(),dm=main&&P.sail&&!P.np&&boleh(IS)&&FS.s=='idle'&&hyp(BT.x-d[0],BT.z-d[1])<5;if(!dm)BP.dm=0;else if(!BP.dm)BP.dm=n;else if(n-BP.dm>PRH){BP.dm=0;dock();if(tab)draw();toast('Perahunya ilang karena nggak jalan-jalan. Panggil lagi kalau mau',3.5)}}
 boatM.visible=mode!='title'&&!!(P.sail&&!P.np||BP.u);if(BP.u){const k=min(1,(performance.now()-BP.t0)/450);boatM.scale.setScalar(calm?1:.25+.75*(1-(1-k)**3))}
 // perahu orang lain yang lagi nunggu dinaikin
 let q=null;if(main&&!BP.u)for(const o of PE.values())if(bsOn(o)||bwOn(o)){q=o;break}
 const Q=BP.u?0:BP.dm?1:q&&bwOn(q)?2:q?3:-1,mk=q&&bsOn(q)?IS+':'+q.v.bs:'';if(mk!=BP.mk){if(BP.m)sc.remove(BP.m);BP.m=mk?boatMesh(q.v.bs-1):null;if(mk){const[x,z]=dockOf(q.v.bs-1);BP.m.position.set(x,.08,z);BP.m.rotation.y=outF;sc.add(BP.m)}BP.mk=mk}if(BP.m)BP.m.position.y=.08+S(T*1.3)*.09;
 let on=Q>=0&&!tab&&!cineOn&&!FM;if(on){const[x,z]=Q<2?[BT.x,BT.z]:Q==2?hostPose(q):dockOf(q.v.bs-1);pv.set(x,Q==1||Q==2?4.9:3.1,z).project(cam);on=pv.z<1&&abs(pv.x)<1&&abs(pv.y)<1.05}BP.lb.hidden=!on;if(!on)return;const s=''+cl(Math.ceil(([BP.u,BP.dm+PRH,q&&q.bwT+PRH,q&&q.bsT+PRH][Q]-n)/1000),0,10),t=Q==0?'Naik sebelum ilang':Q==1?'Jalan sebelum ilang':'Perahu '+nmO(q),[a,b]=BP.lb.children;if(a.textContent!=s)a.textContent=s;if(b.textContent!=t)b.textContent=t;BP.lb.style.transform=`translate(${(pv.x+1)*vw/2}px,${(1-pv.y)*vh/2}px) translate(-50%,-100%)`}
// ===== numpang perahu teman. Kursinya sesuai "Muat" di toko, yang manggil perahu yang nyetir =====
const KUR=[[],[[0,0]],[[0,1.7],[-.5,.75],[.5,.75]],[[0,2],[-.55,1.2],[.55,1.2],[-.55,-.5],[.55,-.5]],[[0,2.7],[-.5,1.6],[.5,1.6],[-.5,.2],[.5,.2],[-.55,-.8],[.55,-.8]],[[0,3.3],[-.6,2.8],[.6,2.8],[0,2],[-.7,.85],[.7,.85],[0,.2],[0,-.8],[-.8,-1.7],[.8,-1.7],[0,-1.7]]];
const NPY=()=>.215+S(T*1.3)*.09,sayaP=()=>{const p=srv&&srv.peers().find(q=>q.sameTab);return p?p.peer:''},boleh=i=>sv.isls.includes(i)||BP.tamu===i;
// posisi perahu seorang pemain: [x,z,arah,nomor perahu]
function hostPose(o){const v=o.v;if(v.b){const k=v.b-1,f=o.bf??v.bf,d=bLen(k)*(k==5?.6:.42);return[(o.x??v.x)+S(f)*d,(o.z??v.z)+K(f)*d,f,k]}if(v.bs)return[...dockOf(v.bs-1),outF,v.bs-1];return null}
const kursi=(p,n)=>{const q=KUR[p[3]][n];return q?[p[0]+K(p[2])*q[0]+S(p[2])*q[1],p[1]-S(p[2])*q[0]+K(p[2])*q[1]]:null};
function numPose(o){let p=null;if(o.v.np==sayaP())p=P.sail&&!P.np||BP.u?[BT.x,BT.z,BT.f,sv.boat]:null;else{const h=PE.get(o.v.np);p=h&&h.v.i==IS?hostPose(h):null}return p&&kursi(p,o.v.ns)}
const dudukL=id=>[...PE.values()].filter(q=>q.v.np==id);
// perahu di dermaga yang bisa ditumpangin: yang muat 2 orang atau lebih
function tumpang(){const o=penuh();if(!o)return null;const k=(o.v.b||o.v.bs)-1;return k>=0&&KUR[k].length?{o,k,n:1+dudukL(o.id).length,cap:KUR[k].length+1}:null}
const NMB=$('#numb');function numbHud(on){const q=on?tumpang():null;NMB.hidden=!q;if(!q)return;const t=q.n>=q.cap?'Penuh':'Naik '+q.n+'/'+q.cap;if(NMB.tx!=t){NMB.tx=t;NMB.innerHTML=ic('users')+'<small>'+t+'</small>';NMB.disabled=q.n>=q.cap}NMB.setAttribute('aria-label',t=='Penuh'?'Perahu teman penuh':'Numpang perahu '+nmO(q.o))}
NMB.onclick=()=>{audio();const q=tumpang();if(q)ikut(q)};
const bebas=(id,k)=>{const u=new Set(dudukL(id).map(q=>q.v.ns));return KUR[k].findIndex((_,i)=>!u.has(i))};
function ikut({o,k}){if(P.sail||FS.s!='idle'&&!sv.auto)return;if(!lvB(MINL.perahu))return kurang('Numpang perahu',MINL.perahu);const n=bebas(o.id,k);if(n<0)return toast('Perahunya penuh');berhenti();unhold(1);BP.u=BP.w=0;boatM.scale.setScalar(1);P.np=o.id;P.nk=k;P.ns=n;P.sail=1;P.go=P.ap=0;navT=null;joy=null;P.lk=0;oy=0;camY=outF;P.nv=0;netT=0;numpangStep(.016);P.rf=P.f=BT.f;snd('boat');ui();toast('Kamu numpang perahu '+nmO(o)+'. Dia yang nyetir',3)}
// turun: di dermaga ya ke dermaga situ (pulau yang belum kebuka: jadi tamu), di tengah laut balik ke pulau asal
function turun(t){const d=dockPt(),dkt=hyp(BT.x-d[0],BT.z-d[1])<14;if(FS.s!='idle'){setAuto(false);clearFish();setS('idle')}P.sail=0;P.np=0;P.ap=0;P.lk=0;oy=0;navT=null;if(dkt){if(!sv.isls.includes(IS))BP.tamu=IS;sv.isl=IS}else if(IS!=sv.isl)buildIsland(sv.isl);moor();[P.x,P.z]=pierPt(5.6,(P.ns%3-1)*.55);P.f=P.rf=camY=outF;if(!dkt){camGoal(1);const f=$('#flash');f.classList.remove('on');void f.offsetWidth;f.classList.add('on')}snd('boat');save();netT=0;ui();if(tab)draw();toast(t||(dkt?IS&&!lvB(MINL.pulau)?'Kamu turun di '+ISL[IS].n+'. Mancing di sini harus level '+MINL.pulau:sv.isls.includes(IS)?'Kamu turun di '+ISL[IS].n:'Kamu jadi tamu di '+ISL[IS].n+'. Bisa mancing di sini, tapi pulaunya belum kebuka':'Kamu turun dan balik ke '+ISL[IS].n),3.5)}
function numpangStep(dt){if(mode!='play'||!P.sail){P.np=0;return}const o=PE.get(P.np);if(!o)return turun('Temen kamu keluar, kamu balik ke dermaga');const v=o.v;if(!v.b&&!v.bs)return turun();
 if(v.i!=IS){const[x,z]=relI(v.i);if(o.x!=null){o.x-=x;o.z-=z}BT.x-=x;BT.z-=z;cp.x-=x;cp.z-=z;cl2.x-=x;cl2.z-=z;for(const q of ps){q.x-=x;q.z-=z}for(const m of rings){m.position.x-=x;m.position.z-=z}buildIsland(v.i);ui()}
 const e=1-Math.exp(-dt*8);if(o.x==null||hyp(o.x-v.x,o.z-v.z)>9){o.x=v.x;o.z=v.z}else{o.x=mix(o.x,v.x,e);o.z=mix(o.z,v.z,e)}o.bf=v.b?(o.bf??v.bf)+atan2(S(v.bf-(o.bf??v.bf)),K(v.bf-(o.bf??v.bf)))*e:outF;
 const p=hostPose(o),x0=BT.x,z0=BT.z;BT.x=p[0];BT.z=p[1];BT.f=p[2];P.nk=p[3];const g=hyp(BT.x-x0,BT.z-z0);BT.v=mix(P.nv||0,g>9?0:g/(dt||.016),min(1,dt*5));P.nv=BT.v;BT.tn=0;
 for(const q of dudukL(P.np))if(q.v.ns==P.ns&&q.K&&q.K<myK()){P.ns=bebas(P.np,P.nk);netT=0;break}
 const s=kursi(p,P.ns);if(!s)return turun('Perahunya penuh, kamu turun lagi');P.x=s[0];P.z=s[1];
 if(FS.s!='idle'&&!cineOn&&BT.v>3){setAuto(false);clearFish();setS('idle');toast('Perahunya jalan, pancingan digulung')}
 if(FS.s=='idle'&&!(BT.v<.8&&dyIn())){P.f=BT.f;if(P.lk&&BT.v>1&&(P.lt-=dt)<-3)P.lk=0;if(!P.lk)camY+=atan2(S(BT.f-camY),K(BT.f-camY))*min(1,dt*1.7)}
 if(paused){const dx=BT.x-x0,dz=BT.z-z0;if(hyp(dx,dz)<60){cp.x+=dx;cp.z+=dz;cl2.x+=dx;cl2.z+=dz}hero.position.set(P.x,heroY(),P.z)}}
