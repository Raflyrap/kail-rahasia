// ===== pemanas: efek mutasi dan Joran Rahasia disiapin duluan di belakang layar =====
// Dulu bahan gambarnya baru dirakit pas pertama kelihatan, jadi satu server macet bareng tiap ada yang dapat ikan mutasi.
// HP yang nggak bisa begitu nyiapinnya pelan-pelan di layar judul aja.
// Caranya: suruh kartu grafis merakit, terus JANGAN ditungguin. Tiap 130 milidetik ditengok, kalau udah jadi baru lanjut ke berikutnya
const PNS={L:[],i:0,k:'',s:null,j:0};
{const gl=R.getContext(),X=gl.getExtension('KHR_parallel_shader_compile'),NANTI={};
 const F=Object.values(byId).find(f=>f.k<50&&f.r==4&&f.sh!='duyung'&&f.sh!='jelly'),J=Object.values(byId).find(f=>f.sh=='jelly');
 const BK=[()=>J&&holdMesh(J,J.lo,0),...MUT.map((m,u)=>()=>m&&holdMesh(F,F.lo,u)),()=>krBuat(8,'#1668ff','#6fd4ff',{h:3.4,r:.86,z:1.12}),()=>laBuat(1.75,4.9,1,.13),()=>ptBuat(1),()=>slBuat(3,.17,.17,2),()=>kcBuat()];
 const satu=m=>{const s=PNS.s;s.fog=sc.fog;s.environment=sc.environment;PNS.sun.castShadow=sun.castShadow;s.add(m);const g0=gl.getProgramParameter,c0=R.debug.checkShaderErrors;R.debug.checkShaderErrors=false;
  // 35718 = pertanyaan pertama yang bikin nunggu, 37297 = "udah jadi belum" yang nggak nunggu
  if(X)gl.getProgramParameter=function(p,q){if(q==35718&&!g0.call(gl,p,37297))throw NANTI;return g0.call(gl,p,q)};
  try{R.compile(s,cam);return 1}catch(e){if(e!==NANTI)throw e;return 0}finally{delete gl.getProgramParameter;R.debug.checkShaderErrors=c0;s.remove(m)}};
 const jalan=()=>{if(document.hidden||AMAN||PNS.mati||mode=='play'&&(MTU.f<40||performance.now()<PNS.w)||CKF.on||!X&&mode!='title')return;if(!PNS.s){PNS.s=new T3.Scene();PNS.sun=new T3.DirectionalLight();PNS.s.add(new T3.HemisphereLight(),PNS.sun)}
  const k=''+sun.castShadow;if(k!=PNS.k){PNS.k=k;PNS.i=0}if(PNS.i>=BK.length)return;
  try{const m=PNS.L[PNS.i]||(PNS.L[PNS.i]=BK[PNS.i]()||new T3.Group());if(satu(m)||++PNS.j>150){PNS.i++;PNS.j=0;PNS.w=performance.now()+1500}}catch(e){PNS.er=String(e&&e.message);PNS.i++}};
 setTimeout(()=>setInterval(jalan,X?130:700),X?1500:4000)}
