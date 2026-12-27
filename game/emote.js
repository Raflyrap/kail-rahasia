// ===== emote: gerakan karakter plus emoji di atas kepala. Tiga baris: santai (boleh sambil mancing), dance, reaksi =====
// Posenya dihitung, bukan rekaman. Tiap pose cuma nyebut titik: pinggul geser ke mana, telapak dan tangan di mana; sendinya nyusul sendiri.
// Ukuran: karakter ngadep +z, x positif = kanan badan. Kaki [x,y,z] dari lantai, tangan [keluar,naik,maju] dari bahu.
// Ikonnya digambar sendiri (SVG), bukan emoji bawaan HP, biar sama di semua HP.
// Yang dance pakai jam server, jadi yang joget bareng gerakannya barengan
const _emD=V3(0,-1,0),_em1=V3(),_em2=V3(),_em3=V3(),_em4=V3(),_emq=new T3.Quaternion(),_emr=new T3.Quaternion(),_emh=new T3.Quaternion(),_emw=new T3.Quaternion(),_eme=new T3.Euler(),
emS=(a,b,x)=>{x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x)},emP=PI*2,
emSila=t=>({h:[0,-.80,0],fr:[-.09,.11,.36],fl:[.09,.12,.25],pr:[1,.2,.5],pl:[-1,.2,.5],sp:[.05+S(t*1.4)*.015,0,0],hd:[-.02,S(t*.7)*.25,S(t*1.1)*.04],R:[.20,-.40,.30],L:[.20,-.40,.30]});
// t = detik sejak mulai (dance: jam bareng). Ketukan b: satu putaran sedetik
const EMT=[null,
 {n:'Duduk',g:0,f:emSila},
 {n:'Selonjoran',g:0,f:t=>({h:[0,-.86,0],fr:[.15,.10,.90],fl:[-.15,.10,.90],pr:[.1,1,0],pl:[-.1,1,0],ft:[-1.25+S(t*3)*.14,-1.25-S(t*3)*.14],sp:[-.14,0,0],ch:[-.06,0,0],hd:[.1,S(t*.6)*.3,S(t*1.5)*.06],R:[.17,-.46,-.24],L:[.17,-.46,-.24]})},
 {n:'Jongkok',g:0,f:t=>({h:[0,-.60+S(t*2)*.012,-.10],fr:[.20,.08,.06],fl:[-.20,.08,.06],pr:[.45,.15,1],pl:[-.45,.15,1],sp:[.26,0,0],hd:[-.18,S(t*.8)*.3,0],R:[-.02,-.30,.40],L:[-.02,-.30,.40]})},
 {n:'Ngopi',g:0,cup:1,f:t=>{const c=t%5.2,u=emS(1.6,2.3,c)-emS(3.7,4.4,c),p=emSila(t);p.hd=[-.24*u+.04,S(t*.6)*.12*(1-u),0];p.L=[mix(.02,-.17,u),mix(-.30,.09,u),mix(.38,.31,u)];p.cp=u;return p}},
 {n:'Goyang',g:0,f:t=>{const b=t*emP,s=S(b),d=abs(K(b));return{h:[.075*s,-.045-.035*d,0],hr:[0,.08*s,-.07*s],sp:[.02,0,.09*s],hd:[.09*d,.1*s,.13*s],R:[.14,-.38,.24+.1*s],L:[.14,-.38,.24-.1*s]}}},
 {n:'Ngantuk',g:0,ex:{sq:1,br:-.4},f:t=>{const p=emSila(t),c=t%4.4,u=(c/3.7)**2*(c<3.7?1:0),j=c>=3.7?S((c-3.7)/.7*PI):0;p.hd=[.08+.55*u-.12*j,.1*u,.22*u];p.sp=[.05+.16*u,0,.05*u];return p}},
 {n:'Joget',g:1,f:t=>{const b=t*emP,s=S(b),d=abs(K(b)),u=S(b+.5);return{h:[.15*s,-.05-.05*d,0],hr:[0,.18*s,-.05*s],sp:[.05,-.14*s,.06*s],hd:[.05*d,.12*s,-.08*s],fr:[.17+.05*s,.08+.13*max(0,-s),.03],fl:[-.17+.05*s,.08+.13*max(0,s),.03],R:[.14,-.05+.30*u,.33],L:[.14,-.05-.30*u,.33]}}},
 {n:'Koplo',g:1,f:t=>{const b=t*emP,s=S(b),c=K(b),v=S(b*2);return{h:[.11*s,-.10+.025*v,.05*c],hr:[.05*c,.24*s,-.17*s],sp:[.05,-.16*s,.16*s],hd:[0,.1*s,-.16*s],fr:[.21,.08+.05*max(0,-s),.05],fl:[-.21,.08+.05*max(0,s),.02],R:[.06+.05*s,-.10+.11*v,.36],L:[.06-.05*s,-.10-.11*v,.36]}}},
 {n:'Robot',g:1,ex:{br:-.3,wi:.6},f:t=>{const n=floor(t*2),i=((n%8)+8)%8,A=[.32,.02,.02],U=[.28,.30,.06],F=[.03,-.26,.38],D=[.12,-.55,0],Q=[[U,F],[F,F],[F,U],[A,A],[D,U],[A,F],[U,D],[F,A]][i],y=[.5,0,-.5,0,.45,.45,-.45,0][i],z=S((t*2-n)*PI)*.02;return{h:[[0,.05,0,-.05][i%4],-.05-z,0],hr:[0,y*.35,0],ch:[0,y*.4,0],hd:[0,-y*1.1,[0,.18,0,-.18][i%4]],fr:[.18,.08,.02],fl:[-.18,.08,.02],R:Q[0],L:Q[1]}}},
 {n:'Ombak',g:1,f:t=>{const b=t*emP*.75,s=S(b);return{h:[.08*s,-.06-.03*K(b*2),0],hr:[0,0,.07*s],sp:[0,0,-.13*S(b+.4)],ch:[0,0,-.10*S(b+.8)],hd:[0,-.35*s,.12*s],fr:[.24,.08,.02],fl:[-.24,.08,.02],R:[.50,-.02+.24*S(b+2.2),.10],L:[.50,-.02+.24*S(b),.10]}}},
 {n:'Disko',g:1,f:t=>{const b=t*emP,s=S(b),u=emS(-.55,.55,s),k=floor(t/4)%2,p=[mix(-.20,.32,u),mix(-.36,.44,u),mix(.32,.12,u)],q=[.17,-.40,.04],m=k?-1:1;return{h:[.10*s*m,-.05-.04*abs(K(b)),0],hr:[0,.16*s*m,-.10*s*m],sp:[.03,-.12*s*m,.08*s*m],hd:[-.22*u,.4*s*m,0],fr:[.23,.08+(k?.05*max(0,-s):0),.03],fl:[-.23,.08+(k?0:.05*max(0,-s)),.03],R:k?q:p,L:k?p:q}}},
 {n:'Muter',g:1,f:t=>{const c=((t%4)+4)%4,y=emS(.25,1.75,c),b=t*emP,s=S(b*2),j=c<2?S(cl((c-.25)/1.5,0,1)*PI):0,u=c<2?1:0;return{h:[u?0:.09*S(b),-.05+.10*j-(1-j)*.04*abs(s),0],hr:[0,y*emP,0],sp:[-.05*j,0,0],hd:[-.12*j,0,u?0:.12*S(b)],fr:[.15-.05*j,.08+.15*j,.03],fl:[-.15+.05*j,.08+.09*j,.02],R:u?[.34,.30*j,.06]:[-.10-.06*s,.08,.40],L:u?[.34,.30*j,.06]:[-.10-.06*s,.08,.40]}}},
 {n:'Dadah',g:2,ex:{br:.6,mo:.5},f:t=>({h:[.03,-.02,0],hd:[-.05,.1,.12*S(t*2)],R:[.24+.21*S(t*8.5),.42,.12],L:[.12,-.52,.04],sp:[0,0,-.05]})},
 {n:'Tepuk',g:2,ex:{br:.6,mo:.5,wi:.4},f:t=>{const u=abs(S(t*7.5));return{h:[0,-.03-.02*u,0],hd:[-.05,0,.08*S(t*3)],R:[-.245+.23*u,-.02,.40],L:[-.245+.23*u,-.02,.40]}}},
 {n:'Ketawa',g:2,ex:{mo:1,sq:.9,br:.5},f:t=>{const u=S(t*17)*.5+.5,v=S(t*1.7);return{h:[0,-.06-.03*u,-.02],sp:[.12+.22*v+.05*u,0,0],hd:[-.26-.10*u,0,.12*S(t*2.4)],R:[-.13,-.38+.02*u,.24],L:[-.13,-.38+.02*u,.24]}}},
 {n:'Nangis',g:2,ex:{br:-1,sq:.8,mo:.4},f:t=>{const u=S(t*13)*.03;return{h:[0,-.05,0],sp:[.20+u,0,0],hd:[.26+u,.10*S(t*2.2),0],R:[-.16,.27+u,.27],L:[-.16,.27-u,.27]}}},
 {n:'Makasih',g:2,ex:{br:.4},f:t=>{const u=emS(.35,1.1,t)-emS(2.2,3,t);return{h:[0,0,-.10*u],sp:[.42*u,0,0],ch:[.12*u,0,0],hd:[.30*u,0,0],R:[-.235,-.06,.34],L:[-.235,-.06,.34]}}},
 {n:'Girang',g:2,ex:{br:1,mo:.9,wi:.8},f:t=>{const j=abs(S(t*5.2)),y=.42*j,q=.10*max(0,1-j*4);return{h:[0,y-q-.02,0],hd:[-.15,0,.1*S(t*5.2)],fr:[.16,.08+y*1.12,-.04*j],fl:[-.16,.08+y*1.12,-.12*j],R:[.24,.38+.10*j,.08],L:[.24,.38+.10*j,.08]}}}],
EMN=EMT.length,EMR=[['Santai','bisa sambil mancing'],['Dance','lagi nggak mancing'],['Reaksi','lagi nggak mancing']],EML=4.2;
// ----- ikon: orang kecil sesuai posenya. K = kepala, B = badan, T = tangan, S = kaki; garis tebal biru tua di bawah, warnanya di atas -----
const emSvg=x=>`<svg class="ic" viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke-linecap="round" stroke-linejoin="round">${x}</svg>`,emG='#26385c',emKu='#ffd9b0',
emGr=(d,c,w=4.2)=>`<path d="${d}" stroke="${emG}" stroke-width="${w+3.8}"/><path d="${d}" stroke="${c}" stroke-width="${w}"/>`,emTi=(d,c=emG,w=2.6)=>`<path d="${d}" stroke="${c}" stroke-width="${w}"/>`,emIs=(d,c,w=2.4)=>`<path d="${d}" fill="${c}" stroke="${emG}" stroke-width="${w}"/>`,
// muka kecil + topi caping. m: 0 senyum, 1 merem, 2 mangap seneng
emKp=(x,y,m=0,r=0)=>`<g transform="translate(${x} ${y}) rotate(${r})"><circle r="6.8" fill="${emKu}" stroke="${emG}" stroke-width="2.4"/>${m==1?emTi('M-4 1.600q1.300 1.300 2.600 0M1.400 1.600q1.300 1.300 2.600 0',emG,1.5):`<circle cx="-2.500" cy="1" r="1.150" fill="${emG}"/><circle cx="2.500" cy="1" r="1.150" fill="${emG}"/>`}${m==2?`<path d="M-2 3h4q-.4 2.400-2 2.400t-2-2.400z" fill="#c8402f"/>`:''}${emIs('M-10.500-1.600Q-5-4 0-9.800Q5-4 10.500-1.600Q0 .6-10.500-1.600z','#f2c14e')}</g>`,
emOr=(b,T,S,c,k,x='')=>S.map(d=>emGr(d,'#4f78b8')).join('')+emGr(b,c,6.5)+T.map(d=>emGr(d,emKu,3.2)).join('')+emKp(...k)+x,
emZz=(x,y,s)=>emTi(`M${x} ${y}h${s}l${-s} ${s}h${s}`,emG,2.2),
emMk=(m,x)=>`<circle cx="24" cy="25" r="18" fill="#ffd257" stroke="${emG}" stroke-width="3"/>`+m+x,
EMI=[emMk(emTi('M17 21v2.500M31 21v2.500',emG,4),`<path d="M14.500 28.500h19q-1.500 9-9.500 9t-9.500-9z" fill="#fff" stroke="${emG}" stroke-width="2.600"/>`),
 emOr('M24 23v10',['M20 23l-6 9 5 4','M28 23l6 9-5 4'],['M23 37l-11 1.500 14 3','M25 37l11 1.500-14 3'],'#e2543f',[24,13]),
 emOr('M17 23l-2 13',['M14 25l-8 13'],['M17 38l12-1 13 1'],'#35a6a0',[19,13],`<path d="M42 38v-5" stroke="${emG}" stroke-width="6"/>`+emTi('M39 4v1.500M39 18.500v1.500M46.500 12h-1M34 7l.8.8M44 7l-.8.8M44 17l-.8-.8','#f0a21e',2.6)+`<circle cx="39" cy="12" r="3.400" fill="#ffd257" stroke="${emG}" stroke-width="2"/>`),
 emOr('M22 23l-3 9',['M22 24l10 5'],['M19 34l11-3-1 11h4','M18 35l7 0-4 7h4'],'#7cb342',[24,13]),
 emTi('M17 11q-4-4 0-8M25 11q-4-4 0-8M33 11q-4-4 0-8','#8fa3bd',2.8)+`<path d="M35 21h3.500q6 0 6 6t-6 6H34" stroke="${emG}" stroke-width="7"/><path d="M35 21h3.500q6 0 6 6t-6 6H34" stroke="#fff8e6" stroke-width="2.600"/>`+emIs('M8 16h28v16q0 9-9 9H17q-9 0-9-9z','#fff8e6',3)+emIs('M8 24h28v5H8z','#e2543f',2)+`<path d="M11 17.500h22" stroke="#6b3a1c" stroke-width="3"/>`,
 emOr('M20 23l2 10',['M17 24l-7 5 4 6','M23 24l7 5-3 6'],['M21 36l-5 7','M23 36l5 7'],'#8e6bd0',[18,13,0,-12],emTi('M35 20V7l8-2.500v12')+`<circle cx="32.500" cy="20" r="3.200" fill="#e2543f" stroke="${emG}" stroke-width="2"/><circle cx="40.500" cy="17" r="3.200" fill="#e2543f" stroke="${emG}" stroke-width="2"/>`),
 emOr('M20 26l0 8',['M16 26l-5 7 6 4','M24 26l5 7-6 4'],['M19 38l-10 1 13 3','M21 38l10 1-13 3'],'#4f9bd8',[23,17,1,16],emZz(33,11,6)+emZz(40,3,4.5)),
 emOr('M24 21l-1 11',['M20 21l-9-2 1-9','M28 21l8 5 5-6'],['M22 34l-7 4 1 6','M25 34l7 3 3 6'],'#e2543f',[24,11]),
 emOr('M22 21l3 10',['M18 22l-8 4 5 5','M27 21l7-3-1-8'],['M24 35l-6 8','M27 35l5 8'],'#f08a2c',[21,11,2,-10],emIs('M18 29q8-3 13 0l5 9q-11 4-22 0z','#ec5f8f')),
 emTi('M24 8V3')+`<circle cx="24" cy="3.500" r="2.200" fill="#e2543f" stroke="${emG}" stroke-width="1.800"/>`+emIs('M13 9h22v14H13z','#9fc3dc',2.8)+emIs('M16 26h16v11H16z','#6e9cc0',2.8)+emGr('M12 28H6v-8','#9fc3dc',2.8)+emGr('M36 28h6v8','#9fc3dc',2.8)+emGr('M20 40v4M28 40v4','#9fc3dc',2.8)+`<circle cx="19.500" cy="15" r="2.300" fill="${emG}"/><circle cx="28.500" cy="15" r="2.300" fill="${emG}"/>`+emTi('M20 19.500h8',emG,2),
 emOr('M24 21v11',['M20 22q-5 5-9 0t-7-1','M28 22q5-6 9-1t7 1'],['M22 35l-4 8','M26 35l4 8'],'#2f9fd0',[24,11],emTi('M4 34q3-4 6 0M38 34q3-4 6 0','#2f9fd0',2.8)),
 emOr('M23 22l1 10',['M19 23l-7 5 6 4','M27 21l6-6 6-9'],['M23 35l-7 8','M26 35l3 4 6 4'],'#8e6bd0',[21,12],emTi('M8 8v6M5 11h6','#f0a21e',2.6)+emTi('M41 21v5M38.500 23.500h5','#ec5f8f',2.6)),
 emOr('M24 21v10',['M20 21l-10-4','M28 21l10-4'],['M24 34l-1 9','M25 34l7 1-6 4'],'#35a6a0',[24,11],emTi('M9 30q-6 6 5 9M39 30q6 6-5 9','#f0a21e',3)+emTi('M14 39l-4 2.500M14 39l-2-4M34 39l4 2.500M34 39l2-4','#f0a21e',3)),
 emOr('M22 23v11',['M18 24l-6 7 2 6','M26 23l9-2 2-10'],['M20 37l-1 7','M24 37l1 7'],'#e2543f',[21,12,2],emTi('M42 6q3 3 2.500 7M31 5q-2 2-2 5','#f0a21e',2.6)),
 emOr('M24 23v11',['M20 24l-8 6 11-3','M28 24l8 6-11-3'],['M22 37l-1 7','M26 37l1 7'],'#7cb342',[24,12,2],emTi('M38 14l4-3M40 20h5M10 14l-4-3M8 20H3','#f0a21e',2.6)),
 emMk(emTi('M13 21l5 2.500-5 2M35 21l-5 2.500 5 2',emG,2.8),`<path d="M15 28h18q-1 10-9 10t-9-10z" fill="#c8402f" stroke="${emG}" stroke-width="2.600"/>`+emIs('M7 24q-6 6-2 8.500t5-2.500q0-3-3-6zM41 24q6 6 2 8.500t-5-2.500q0-3 3-6z','#6fc7f2',2.2)),
 emMk(emTi('M14.500 18l5 1.500M33.500 18l-5 1.500M14 23q3 2.500 6 0M28 23q3 2.500 6 0',emG,2.6)+emTi('M19 35q5-5.500 10 0',emG,3),`<path d="M15 26v13q0 3 2.500 3t2.500-3V26M28 26v13q0 3 2.500 3t2.500-3V26" fill="#6fc7f2" stroke="${emG}" stroke-width="2"/>`),
 emOr('M27 23l-7 11',['M27 25l1 8 7-1'],['M20 37l-1 7','M22 37l3 7'],'#f08a2c',[31,17,1,24],emIs('M11 20Q2 13 5.500 8.500T11 9.500q2-5 5.500-1T11 20z','#ec5f8f')),
 emOr('M24 21v9',['M20 21l-7-4-1-8','M28 21l7-4 1-8'],['M22 33l-6 1 0 6','M26 33l6 1 0 6'],'#ec5f8f',[24,12,2],`<path d="M5 20l3 3M43 20l-3 3M6 33l3-1M42 33l-3-1" stroke="#f0a21e" stroke-width="2.800"/><path d="M4 9l2 1M44 9l-2 1" stroke="#35a6a0" stroke-width="3"/>`+emTi('M19 46h10',emG+'66',2.4))].map(emSvg);
// ----- rangka: dua ruas (paha-betis atau lengan) diarahin ke titik v dari pangkalnya, sikunya ke arah po. q0 = putaran induknya -----
function emRuas(A,B,v,po,a,b,k,q0){const L=cl(v.length(),abs(a-b)+.02,a+b-.004);v.normalize();const c=cl((a*a+L*L-b*b)/(2*a*L),-1,1);_em3.copy(po).addScaledVector(v,-po.dot(v)).normalize().multiplyScalar(a*sqrt(1-c*c)).addScaledVector(v,a*c);_em4.copy(v).multiplyScalar(L).sub(_em3).normalize();_em3.normalize();if(q0){_emq.copy(q0).invert();_em3.applyQuaternion(_emq);_em4.applyQuaternion(_emq)}
 _emq.setFromUnitVectors(_emD,_em3);_emr.copy(_emq).invert().multiply(_emw.setFromUnitVectors(_emD,_em4));A.quaternion.slerp(_emq,k);B.quaternion.slerp(_emr,k)}
const emPut=(rig,n,a,k)=>rig[n].quaternion.slerp(_emq.setFromEuler(_eme.set(a[0],a[1],a[2])),k),emNol=[0,0,0];
const cupG=()=>EMT.cup||(EMT.cup=merge([[Y(.062,.05,.12,12),'#fff3dc',0,0,0],[Y(.054,.054,.012,12),'#5a3018',0,.056,0],[TO(.034,.011),'#fff3dc',-.072,0,0],[Y(.0635,.0625,.022,12),'#e2543f',0,.022,0]]));
// dipanggil sesudah klip, sebelum luwes(). i = emote, F = tangannya lagi megang pancingan. Balikin seberapa kuat posenya
function emJalan(rig,i,t,F,on,dt){const q=rig.eq||(rig.eq={w:0,i:0,t:0,c:0});if(on&&i){if(q.i!=i)q.w*=.35;q.i=i;q.t=t}else q.t+=dt;q.w=on&&i?min(1,q.w+dt/.32):max(0,q.w-dt/.28);const D=EMT[q.i],w=q.w*q.w*(3-2*q.w);q.c=0;if(q.cm)q.cm.visible=false;if(!w||!D)return 0;
 const p=D.f(q.t),H=rig.b[0],B=MD.a['b'+rig.sx],h=p.h||emNol,hr=p.hr||emNol;H.position.lerp(_em1.set(rig.h0.x+h[0],rig.h0.y+h[1],rig.h0.z+h[2]),w);_emh.setFromEuler(_eme.set(hr[0],hr[1],hr[2]));H.quaternion.slerp(_emh,w);
 const a1=F?w*.55:w;emPut(rig,'spine',p.sp||emNol,a1);emPut(rig,'chest',p.ch||emNol,a1);emPut(rig,'head',p.hd||emNol,F?w*.8:w);
 // kaki: telapaknya nempel di titiknya walau pinggulnya goyang
 for(const g of['R','L']){const m=g=='R'?1:-1,T1=B[g=='R'?10:13],S2=B[g=='R'?11:14],A1=B[g=='R'?12:15],f=p[g=='R'?'fr':'fl']||[A1[2],A1[3],A1[4]],a=hyp(hyp(T1[2]-S2[2],T1[3]-S2[3]),T1[4]-S2[4]),b=hyp(hyp(S2[2]-A1[2],S2[3]-A1[3]),S2[4]-A1[4]);
  _em2.set(T1[2]-B[0][2],T1[3]-B[0][3],T1[4]-B[0][4]).applyQuaternion(_emh);_em1.set(f[0],f[1],f[2]);if(D.n=='Muter')_em1.applyQuaternion(_emh);_em1.x-=rig.h0.x+h[0]+_em2.x;_em1.y-=rig.h0.y+h[1]+_em2.y;_em1.z-=rig.h0.z+h[2]+_em2.z;const po=p[g=='R'?'pr':'pl'];_em2.set(...po||[.12*m,0,1]);if(!po)_em2.applyQuaternion(_emh);emRuas(rig['th'+g],rig['sh'+g],_em1,_em2,a,b,w,_emh);
  // telapak rata sama lantai
  _emq.setFromUnitVectors(_emD,_em4);const x=p.ft?p.ft[m>0?0:1]:0;_emr.setFromEuler(_eme.set(x,0,0));rig['ft'+g].quaternion.slerp(_emq.invert().multiply(_emr),w)}
 for(const g of['R','L']){const v=p[g];if(!v||F&&(g=='R'||!D.cup||F>1))continue;const m=g=='R'?1:-1,U=B[g=='R'?4:7],E=B[g=='R'?5:8],A1=B[g=='R'?6:9];_em1.set(v[0]*m,v[1],v[2]);_em2.set(.75*m,-.8,-.45);if(v[1]>.2)_em2.set(m,-.35,-.1);emRuas(rig['ua'+g],rig['fa'+g],_em1,_em2,hyp(hyp(U[2]-E[2],U[3]-E[3]),U[4]-E[4]),hyp(hyp(E[2]-A1[2],E[3]-A1[3]),E[4]-A1[4]),w);rig['ha'+g].quaternion.slerp(_emq.identity(),w)}
 if(D.cup&&(F||0)<2){q.c=w;q.cp=p.cp||0}if(D.ex)rig.ex=D.ex;return w}
// sesudah rangka dihitung: gelasnya ditegakin di tangan kiri
function emGelas(rig,yaw){const q=rig.eq;if(!q||!q.c)return;if(!q.cm){q.cm=new T3.Mesh(cupG(),VM);rig.haL.add(q.cm)}const m=q.cm;m.visible=q.c>.4;_emq.setFromEuler(_eme.set(-.75*q.cp,yaw,0,'YXZ'));_eme.order='XYZ';rig.haL.getWorldQuaternion(_emr).invert();m.quaternion.copy(_emr).multiply(_emq);m.position.set(0,-.12,.03)}
const emTangan=rig=>1-(rig.eq&&rig.eq.c||0);
// ----- karakter sendiri -----
const EM={i:0,t:0,n:0,x:0},emAda=()=>EM.i>0&&FS.s=='idle';
const emJam=()=>jamSv()%72e5/1000,emKe=(i,t0)=>EMT[i].g==1?emJam():jamS()-t0;
const emStop=()=>{if(EM.i){EM.i=0;emTanda()}},emBoleh=i=>EMT[i].g==0||FS.s=='idle'&&!sv.auto;
function emMulai(i){if(!EMT[i]||mode!='play'||FM)return;emBuka(0);if(EM.i==i&&EMT[i].g<2)return emStop();if(nyAktif()||P.np)return toast('Nggak bisa sambil di perahu yang lagi jalan');if(!emBoleh(i))return toast('Selesaiin mancingnya dulu');if(HD.id)unhold(1);P.go=0;P.mv=0;EM.i=i;EM.n=(EM.n+1)%30;EM.t=jamS();if(FS.s=='idle'&&!P.sail)P.f=camY+PI;snd('pop');emTanda();if(i==17||i==18)snd('win',1)}
// dipanggil dari animHero
function emAku(dt,GY){const i=EM.i,s=FS.s;if(i){const D=EMT[i];if(P.mv||P.go||mode!='play'||FM||HD.id||P.np||nyAktif()||D.g&&s!='idle'||D.g==2&&jamS()-EM.t>EML)emStop()}
 const on=EM.i>0&&!GY&&!['cine','show','land'].includes(s),F=['cast','bite','reel'].includes(s)?2:s=='idle'?0:1;emJalan(HR,EM.i,EM.i?emKe(EM.i,EM.t):0,F,on,dt);if(EM.i==16&&on)emAir(P.x,hero.position.y,P.z,P.rf)}
function emAir(x,y,z,f){if(rand()<.35){const s=rand()<.5?1:-1;puff(x+K(f)*.12*s+S(f)*.3,y+1.75,z-S(f)*.12*s+K(f)*.3,'#7fd0ff',1,1.6,.35,.5)}}
// ----- pemain lain: v.em = nomor emote + 32 x hitungan, biar reaksi yang sama bisa diulang -----
const emKirim=()=>EM.i?{em:EM.i+32*EM.n}:{};
function emTeman(o,dt,diam,F,GY){const n=o.v.em,i=n%32;if(o.en0!==n){o.en0=n;o.et=jamS()}const D=EMT[i],on=!!D&&diam&&!GY&&!(D.g&&F)&&!(D.g==2&&jamS()-o.et>EML);emJalan(o.rig,D?i:0,D?emKe(i,o.et):0,F,on,dt);if(i==16&&on)emAir(o.x,o.g.position.y,o.z,o.f);emoIsi(papan(o.el),on?i:0,o.et)}
// ----- emoji di atas kepala: dance terus, santai cuma sebentar pas mulai -----
const emoAda=E=>!!E.mi;
function emoIsi(E,i,t0){const D=EMT[i];if(D&&D.g==0&&jamS()-t0>5)i=0;if(E.mi==i&&(!i||E.mt==t0))return;E.mi=i;E.mt=t0;E.m.className='emo'+(i?' g'+D.g:'');E.m.innerHTML=i?EMI[i]:'';if(i&&!calm&&E.m.animate)E.m.animate([{scale:0},{scale:1.25},{scale:1}],{duration:320,easing:'cubic-bezier(.2,1.3,.4,1)'})}
// ----- panel pilihan -----
function emBuka(v){EM.x=v?1:0;const e=$('#emp');e.hidden=!v;$('#emb').setAttribute('aria-expanded',!!v);if(!v)return;openChat(false);pmTutup();emTanda();snd('open');if(!calm&&e.animate)e.animate([{translate:'0 -12px',opacity:0},{translate:'0 0',opacity:1}],{duration:160,easing:'ease-out'})}
function emTanda(){$('#emb').setAttribute('aria-pressed',EM.i>0);if(!EM.x)return;document.querySelectorAll('[data-em]').forEach(b=>{const i=+b.dataset.em;b.setAttribute('aria-pressed',EM.i==i);b.disabled=!emBoleh(i)})}
$('#emp').innerHTML=EMR.map(([n,x],g)=>`<h3>${n}<i>${x}</i></h3><div>${EMT.map((D,i)=>D&&D.g==g?`<button data-em="${i}" aria-pressed="false">${EMI[i]}${D.n}</button>`:'').join('')}</div>`).join('');
$('#emb').innerHTML=EMI[0];$('#emb').onclick=()=>{if(FS.s=='reel'||FS.s=='bite')return toast('Tarik dulu ikannya');emBuka(!EM.x)};$('#emp').onclick=e=>{const b=e.target.closest('[data-em]');if(b&&!b.disabled)emMulai(+b.dataset.em)};
// pencet di luar panel = nutup
document.addEventListener('pointerdown',e=>{if(EM.x&&!e.target.closest('#emp,#emb'))emBuka(0)},true);
let emK='';function emStep(){if(EM.x&&(mode!='play'||tab||cineOn||FM||cOpen||['bite','reel'].includes(FS.s)))emBuka(0);const k=FS.s=='idle'&&!sv.auto?1:0;if(k!==emK){emK=k;emTanda()}emoIsi(papan(NSE),EM.i,EM.t)}
