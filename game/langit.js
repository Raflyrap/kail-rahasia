// ===== langit dan awan jadi satu. Bentuk awan dari panorama yang dihitung volumetrik (langit/awan.py), warnanya dari warna langit yang lagi aktif =====
// isi gambar: R cahaya matahari, G terang langit, B kejernihan jarak, A tebal awan
const AWD=__AWAN__,AWK=['cerah','kabut','senja','malam'];
Object.assign(skyU,{P0:{value:null},P1:{value:null},px:{value:0},ada:{value:0},rt:{value:0},cs:{value:new T3.Color()},ka:{value:new T3.Vector2(.42,.62)},cv:{value:1},fl:{value:0},fd:{value:0},rn:{value:0},dk:{value:0}});
sky.material=new T3.ShaderMaterial({side:T3.BackSide,depthWrite:false,uniforms:skyU,vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`precision highp float;uniform vec3 a,b,L,cs;uniform vec2 ka;uniform float n,au,t,sg,px,ada,rt,cv,fl,fd,rn,dk;uniform sampler2D P0,P1;varying vec3 d;
float h(vec3 p){return fract(sin(dot(p,vec3(12.9,78.2,37.7)))*43758.5);}
void main(){vec3 D=normalize(d);float y=D.y,az=atan(D.x,D.z);vec3 c=mix(b,a,smoothstep(0.,.55,y));c=mix(c,vec3(1.),.22*exp(-max(y,0.)*14.)*sg);
vec3 sl=normalize(vec3(L.x,.42,L.z));float sd=max(dot(D,sl),0.);c+=vec3(1.,.9,.7)*sg*(pow(sd,900.)*1.2+pow(sd,24.)*.22+pow(sd,6.)*.08);
if(n>.01){vec3 g=D*95.,i=floor(g);float r=h(i),k=h(i+7.);c+=n*step(.982,r)*smoothstep(.17+.2*k*k,.02,length(fract(g)-.5))*(.35+.65*k)*(.8+.2*sin(t*(1.+k*3.)+k*40.))*smoothstep(.02,.16,y);}
if(au>.01){for(int i=0;i<2;i++){float k=float(i),b0=.05+k*.13+.035*sin(az*3.+t*.22+k*2.)+.02*sin(az*8.-t*.35),q=y-b0,v=smoothstep(-.015,.02,q)*exp(-max(q,0.)*6.5)*(.62+.38*sin(az*46.+sin(az*9.+t*.6)*4.));c+=au*v*.75*mix(vec3(.15,1.,.65),vec3(.65,.3,1.),clamp(q*4.5,0.,1.));}}
if(ada>.5&&y>0.){float v=pow(asin(clamp(y,0.,1.))/1.5708,.588),u=az/6.28318+rt;
 // pinggiran awan bergerak pelan
 vec2 w=vec2(sin(v*61.+t*.11+u*94.)*.00045+sin(u*207.+t*.17)*.0003,sin(u*151.-t*.13+v*33.)*.0016)*smoothstep(0.,.2,v),q=vec2(u,clamp(v,.002,.998))+w;
 vec4 s=texture2D(P0,q);if(px>0.){vec4 e=texture2D(P1,q);float A=mix(s.a,e.a,px);s=vec4(mix(s.rgb*s.a,e.rgb*e.a,px)/max(A,.004),A);}
 vec3 am=mix(a,b,.52)*(ka.x+ka.y*s.g)+au*vec3(.05,.34,.26)*s.g,o=am+cs*s.r;
 o+=cs*(pow(sd,7.)*1.1+pow(sd,40.)*.7)*(1.-s.a)*2.2; // tepi awan nyala di dekat matahari
 float f=cos(az-fd);o+=fl*vec3(.86,.88,1.)*(.12+.75*smoothstep(.55,1.,f)*exp(-y*2.6))*(.3+.9*s.g);
 o=o/(1.+max(o-.82,vec3(0.))*.9);
 // tirai hujan di bawah awan
 float r=.5+.5*sin(u*44.+sin(u*19.)*2.4);r*=.55+.45*sin(u*113.+y*30.);o*=1.-rn*(.10+.30*r)*smoothstep(.20,.03,y);
 float k=mix(1.,s.b,.84);o=mix(b,o,k);
 c=mix(c,o,s.a*cv*smoothstep(.002,.028,y));}
gl_FragColor=vec4(c,1.);}`});
// panorama dimuat pas dibutuhin, gantinya nyatu pelan-pelan, yang lama dibuang dari memori
const AW={k:'',nk:'',m:0,rt:.13};
const awanPas=()=>{const w=wxK();return w=='hujan'||w=='badai'?w:w=='aurora'?'malam':AWK[IS]};
function awanMuat(k,cb){const im=new Image();im.onload=()=>{const go=()=>{const x=new T3.Texture(im);x.wrapS=T3.RepeatWrapping;x.minFilter=x.magFilter=T3.LinearFilter;x.generateMipmaps=false;x.premultiplyAlpha=false;x.needsUpdate=true;cb(x)};im.decode?im.decode().then(go,go):go()};im.onerror=()=>setTimeout(()=>{AW.m=0},4e3);im.src=AWD[k]}
function awanStep(dt){const k=awanPas(),U=skyU,w=wxK();
 if(k!=AW.nk&&!AW.m&&U.px.value==0){AW.m=1;awanMuat(k,x=>{AW.m=0;if(!U.P0.value){U.P0.value=U.P1.value=x;U.ada.value=1;AW.k=AW.nk=k;return}U.P1.value=x;AW.nk=k;U.px.value=.0001})}
 if(U.px.value>0){U.px.value=min(1,U.px.value+dt/2.6);if(U.px.value>=1){const o=U.P0.value;U.P0.value=U.P1.value;U.px.value=0;AW.k=AW.nk;if(o!=U.P0.value)o.dispose()}}
 const e=min(1,dt*1.6),g=skyU,wd=w=='badai'?.0034:w=='hujan'?.0022:.0011;AW.wd=mix(AW.wd??wd,wd,e);AW.rt=(AW.rt+AW.wd*dt/6.283*3)%1;g.rt.value=AW.rt;
 g.cs.value.copy(sun.color).multiplyScalar(.64*Math.sqrt(EN.s)*(1-.35*EN.rn));const ov=w=='hujan'||w=='badai'||w=='aurora',ka=ov?.42:[.70,.62,.44,.42][IS],kb_=ov?.62:[.38,.44,.60,.62][IS];g.ka.value.x=mix(g.ka.value.x,ka,e);g.ka.value.y=mix(g.ka.value.y,kb_,e);
 g.cv.value=mix(g.cv.value,cineOn?0:1,min(1,dt*3));g.fl.value=flashV;g.rn.value=EN.rn}
