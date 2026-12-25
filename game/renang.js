const T3=THREE;
// ===== kelenturan semua ikan: tulang punggung melengkung sungguhan, sirip dan tentakel beriak, badan ketinggalan waktu belok / lompat =====
// uG = (cara gerak, besar ayunan, jumlah gelombang, ayunan kepala)  uB = (lengkung samping, lengkung atas-bawah, puntir, hitungan ayunan)
// uD = (lunglai, sirip, setengah lebar, kencang)  uE = (ujung kepala, panjang, tengah y, tengah z).  gy = (sirip ke samping, sirip ke atas, tentakel, acak)
const LENT=`uniform vec4 uG,uB,uD,uE;
void tek(inout vec2 p,inout vec2 n,float pv,float L,float k,float f,float df){float d=p.x-pv,c=min(d,.17*L),e=d-c;k=abs(k)<.01?.01:k;float a=k*c/L,h=a+atan(df),R_=L/k;vec2 T=vec2(cos(a),sin(a)),N=vec2(-T.y,T.x),H=vec2(cos(h),sin(h));p=vec2(pv,0.)+R_*vec2(T.y,1.-T.x)+e*T+N*f+vec2(-H.y,H.x)*p.y;n=vec2(H.x*n.x-H.y*n.y,H.y*n.x+H.x*n.y);}
void ayun(float s,float a,float K,float e,float L,out float f,out float df){float u=max(s,0.),A=a*L*(e+(1.-e)*u*u),w=uB.w-K*s;f=A*sin(w);df=-(a*(1.-e)*2.*u*sin(w)-a*(e+(1.-e)*u*u)*K*cos(w));}
void lenturi(inout vec3 p,inout vec3 n,vec4 g){float m=uG.x,L=uE.y,ph=uB.w,f=0.,df=0.;if(L<.01)return;
if(m>4.5){float b=smoothstep(-.35,.45,p.y),t=clamp((.25-p.y)/1.8,0.,1.2),r=1.+uG.y*(.35+.65*smoothstep(.75,.05,p.y))*sin(ph+p.y*1.7)*max(b,.25);p.xz=(p.xz-uE.wz*0.)*r;p.y+=uG.y*.5*b*sin(ph+.9);float id=atan(p.z,p.x+.001)*2.;p.x+=t*(.20*sin(ph*.62-t*4.2+id)+.05*sin(ph*1.3-t*8.+id*2.))*uD.w+t*t*uB.y*.9;p.z+=t*(.17*cos(ph*.55-t*3.8+id*1.3))*uD.w+t*t*uB.x*.9;return;}
if(g.z>0.){float w=g.z*3.,id=g.w*6.283,q=min(w,1.6);p.y+=q*(.17*sin(ph*.8-w*3.1+id)+.05*sin(ph*1.7-w*6.+id*2.))*uD.y;p.z+=q*(.17*cos(ph*.7-w*2.8+id*1.7)+.05*sin(ph*1.9-w*5.+id))*uD.y;}
else{float w=min((g.x+g.y)*3.,1.1),v=sin(ph*.85-p.x*2.6-w*2.6);p.z+=min(g.x*3.,1.1)*.26*v*uD.y;p.y+=min(g.y*3.,1.1)*.24*sin(ph*.5-w*1.7-p.x)*uD.y;n.x+=w*.35*v*uD.y;}
if(m>3.5){tek(p.yx,n.yx,uE.z,L,uB.y*.9-uD.x*.3,0.,0.);}
float s=(uE.x-p.x)/L;vec2 c=uE.zw;
if(m>2.5&&m<3.5){float r=1.+uG.y*sin(ph)*smoothstep(.0,.3,s)*(1.-g.z);p.yz=c+(p.yz-c)*r;}
float tw=uB.z*(s-.35),cs=cos(tw),sn=sin(tw);p.yz-=c;p.yz=mat2(cs,sn,-sn,cs)*p.yz;n.yz=mat2(cs,sn,-sn,cs)*n.yz;
if(m>1.5&&m<2.5){float a=abs(p.z)/uD.z,k=ph-a*1.5-s*2.4,h=uG.y*a*a*uD.z;p.y+=h*sin(k)+a*a*uD.z*(uB.y*.25-uD.x*.5);n.z-=sign(p.z)*uG.y*(2.*a*sin(k)-1.5*a*a*cos(k));p.z*=1.-.12*a*abs(sin(k))*uG.y*3.;float t=max(0.,s-.45);f=t*t*L*.42*sin(ph*.8-s*6.);df=-(.84*t*sin(ph*.8-s*6.)-2.52*t*t*cos(ph*.8-s*6.));}
else if(m<.5||m>2.5)ayun(s,m>2.5?.02:uG.y,uG.z,uG.w,L,f,df);
float pv=uE.x-.36*L;vec2 a=p.xz,b=n.xz;tek(a,b,pv,L,uB.x,f,df);p.xz=a;n.xz=b;
f=0.;df=0.;if(m>.5&&m<1.5)ayun(s,uG.y,uG.z,uG.w,L,f,df);
a=p.xy;b=n.xy;tek(a,b,pv,L,(m>1.5&&m<2.5?.5:1.)*(uB.y-uD.x),f,df);p.xy=a;n.xy=b;p.yz+=c;}
`.replace('tek(p.yx,n.yx,uE.z,L,uB.y*.9-uD.x*.3,0.,0.);','vec2 a=p.yx,b=n.yx;float q=(uE.x-p.y)/L;ayun(q,uG.y,uG.z,uG.w,L,f,df);tek(a,b,uE.x-.3*L,L,uB.y*.9,f,df);p.yx=a;n.yx=b;a=p.yz;b=n.yz;tek(a,b,uE.x-.3*L,L,uB.x*.7,0.,0.);p.yz=a;n.yz=b;return;');
const LUb=()=>({uG:{value:new T3.Vector4()},uB:{value:new T3.Vector4()},uD:{value:new T3.Vector4(0,0,1,1)},uE:{value:new T3.Vector4(1,0,0,0)}}),LU0=LUb(),LUK=['uG','uB','uD','uE'];
