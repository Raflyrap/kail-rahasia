# Putri duyung versi Nusantara: rancangan sendiri. Badan tegak menghadap +x, ekor turun lalu mengayun ke samping belakang.
import sys;sys.path.insert(0,'/home/user/mancing/blender')
from lib import *
SK='#e3a87c';H0='#1c2a5e';H1='#1f86a8';H2='#8df2dc';EM='#f4c659';T0='#ffb765';T1='#f2587a';T2='#8b45b0';FN='#ffb3d1'
def putri(i,name=None):
    o=[];V=lambda *p:np.array(p,float);RM=lambda k:(lambda P:1.26+.24*np.clip(k(P),0,1))
    def sisik(k,t,q,f=34,m=18):
        r=t*f;c=q/(2*PI)*m+.5*(np.floor(r)%2);fr=r%1;fc=c%1-.5;e=np.abs(fr-(1-1.7*fc*fc)*.95);k=k*(1-.26*np.exp(-(e/.16)**2))[:,None];return mx_(k,hx('#fff1cf'),np.exp(-((fr-.35)**2+fc**2*2)/.05)*.30)
    # ---- ekor: satu kulit mulus dari pinggang sampai pangkal sirip
    sp=cat([(.355,.60,0),(.365,.40,0),(.375,.14,.01),(.36,-.22,.05),(.28,-.60,.12),(.10,-.96,.13),(-.16,-1.22,-.02),(-.40,-1.30,-.30),(-.52,-1.18,-.58)],9);n=len(sp);tt=np.linspace(0,1,n);xs=[0,.10,.20,.32,.46,.62,.78,.92,1]
    rd=np.interp(tt,xs,[.150,.205,.232,.222,.180,.130,.084,.052,.046]);rw=np.interp(tt,xs,[.178,.262,.292,.268,.212,.150,.095,.058,.050])
    ker=np.ones(5)/5;sm=lambda a:np.r_[a[:2],np.convolve(a,ker,'valid'),a[-2:]];rd,rw=sm(rd),sm(rw)
    TG=np.gradient(sp,axis=0);TG/=np.linalg.norm(TG,axis=1)[:,None];seg=36;G=[];U=[];fr_=V(1,0,0)
    for j in range(n):
        d=TG[j];fr_=fr_-d*(fr_@d);fr_/=np.linalg.norm(fr_);sd=np.cross(d,fr_);R_=[]
        for q in np.linspace(0,2*PI,seg,endpoint=False):R_.append(sp[j]+fr_*rd[j]*K(q)+sd*rw[j]*S(q));U.append((tt[j],q))
        G.append(R_)
    U=np.array(U)
    def ce(P):
        t,q=U.T;k=mx_(np.tile(hx(T1),(len(t),1)),hx(T0),ss(.26,.02,t));k=mx_(k,hx(T2),ss(.34,.95,t));k=mx_(k,hx('#58d8d0'),(.5+.5*S_(q*2+t*9))**3*ss(.15,.5,t)*.34);k=mx_(k,hx('#ffe3c2'),ss(.55,1,np.cos(q))*.30);return np.clip(sisik(k,t,q),0,1)
    o.append(outward(surf(G,ce,cv=True,cap=True,closed=False)))
    # ---- sirip ekor panjang seperti selendang, melebar ke dua sisi
    b=sp[-1];d=TG[-1];a_=np.cross(d,V(0,1,0));a_/=np.linalg.norm(a_);u_=np.cross(a_,d);W=lambda f,s,u:b+d*f+a_*s+u_*u
    for g in(-1,1):
        o.append(fan([W(-.06,g*.030,-.02),W(-.01,g*.034,.0),W(.04,g*.01,.02)],[W(.02,g*.60,-.16),W(.30,g*.86,-.02),W(.62,g*.88,.12),W(.80,g*.66,.18),W(.72,g*.34,.14),W(.50,g*.04,.06)],T2,FN,n=36,m=9,wave=.040,sc=.012,nrm=u_,em=.06))
        o.append(fan([W(-.10,g*.036,.02),W(-.02,g*.03,.04)],[W(.10,g*.44,.20),W(.36,g*.50,.30),W(.52,g*.26,.28),W(.40,g*.04,.16)],T1,'#ffe0ea',n=24,m=8,wave=.028,sc=.012,nrm=u_,em=.06))
        h=int(n*.20);c=sp[h];o.append(fan([c+V(.02,.09,g*.25),c+V(-.03,-.02,g*.27),c+V(-.05,-.13,g*.26)],[c+V(-.14,-.02,g*.56),c+V(-.22,-.24,g*.60),c+V(-.20,-.44,g*.46)],T1,FN,n=20,m=7,wave=.018,nrm=(0,.3,g),em=.05))
    # ---- badan atas: pinggang, dada, bahu, leher, lengan dilebur jadi satu kulit tanpa sambungan
    CX=lambda y:.355+.030*float(ss(.6,.95,y))-.030*float(ss(.98,1.16,y))+.045*float(ss(1.15,1.36,y))
    YY=[.50,.58,.66,.76,.86,.94,1.00,1.05,1.09,1.13,1.18,1.26,1.36];RX=[.172,.150,.143,.155,.168,.160,.142,.120,.095,.074,.063,.059,.062];RZ=[.215,.182,.170,.186,.206,.216,.222,.206,.160,.104,.072,.063,.066]
    G=[]
    for y in np.linspace(.50,1.36,40):rx,rz=np.interp(y,YY,RX),np.interp(y,YY,RZ);G.append([V(CX(y)+rx*K(q),y,rz*S(q)) for q in np.linspace(0,2*PI,32,endpoint=False)])
    kul=[outward(surf(G,SK,cv=True,cap=True,closed=False))]
    ARM={1:[V(.345,1.018,.205),V(.355,.945,.300),V(.385,.800,.425),V(.420,.945,.500),V(.470,1.130,.575)],-1:[V(.345,1.018,-.205),V(.340,.930,-.295),V(.330,.735,-.390),V(.400,.590,-.440),V(.500,.470,-.500)]}
    for g in(-1,1):A=ARM[g];kul.append(tube(A,[.066,.056,.046,.042,.031],SK,seg=14,k=7))
    kb=join(kul);mod(kb,'REMESH',mode='VOXEL',voxel_size=.0125);mod(kb,'SMOOTH',factor=.6,iterations=7);mod(kb,'DECIMATE',ratio=.36)
    for p in kb.data.polygons:p.use_smooth=True
    P=co(kb);el=ARM[1][2];ha=ARM[1][4];L=np.linalg.norm(ha-el);ax=(ha-el)/L;pr=(P-el)@ax;ds=np.linalg.norm(P-el-np.clip(pr,0,L)[:,None]*ax,axis=1);am=(P[:,2]>.27)&(ds<.09)
    ner=lambda q:.905+.040*np.cos(q)+.022*np.cos(2*q)   # garis kerah: menutup dada, lurus melingkar ke punggung
    lng=(np.abs(P[:,2])>.232)
    def kc(P):
        q=np.arctan2(P[:,2]/.2,(P[:,0]-.37)/.16);y=P[:,1];k=np.tile(hx(SK),(len(P),1));k=mx_(k,lt(SK,.22),ss(1.0,1.12,y)*.35);k=mx_(k,hx('#ef8f78'),.16*ss(.9,1.02,y)*ss(.16,.26,np.abs(P[:,2])))
        t=(1.0-y)*.62;bj=mx(T0,T1,ss(.66,.92,y));bj=mx_(bj,hx('#58d8d0'),(.5+.5*S_(q*3+y*14))**4*.22);bj=sisik(bj,t,q,34,16);w=ss(.004,-.004,y-ner(q))*(~lng);return np.clip(mx_(k,bj,w),0,1)
    paint(kb,kc,sway=1.25);sw=np.full(len(P),1.25,np.float32);sw[am]=1.55+.225*ss(-.03,.09,pr[am]);kb.data.attributes['sw'].data.foreach_set('value',sw);o.append(kb)
    rg=lambda y,q,x=0:V(CX(y)+(np.interp(y,YY,RX)+x)*K(q),y,(np.interp(y,YY,RZ)+x)*S(q))
    o.append(tube([rg(float(ner(math.atan2(S(q),K(q)))),q,.004) for q in np.linspace(0,2*PI,49)],.0105,EM,seg=7,k=1,round_=False,em=.1))
    for j in range(26):q=j/26*2*PI;o.append(ball(.0135,'#fff3fa',rg(float(ner(q))-.022,q,.006),seg=8,em=.35)) if abs(S(q))<.97 else 0
    # kalung mutiara + liontin kerang
    for j in range(21):q=(j/20-.5)*2.5;y=1.075-.060*K(q*.62)**2+.02;o.append(ball(.0115 if j!=10 else .016,'#fff3fa',rg(y,q,.007),seg=8,em=.4))
    c=rg(1.012,0,.012);o.append(fan([c+V(.006,.018,-.006),c+V(.006,.018,.006)],[c+V(.006,.010,-.038),c+V(.012,-.022,-.026),c+V(.014,-.032,0),c+V(.012,-.022,.026),c+V(.006,.010,.038)],'#ff8fb0','#fff0f4',n=15,m=5,wave=.004,sc=.1,nrm=(1,0,0),em=.15))
    # sabuk pinggang + kain tipis di dua sisi
    o.append(tube([V(.360+.198*K(q),.500+.018*K(q)-.022*K(q)**2,.243*S(q)) for q in np.linspace(0,2*PI,41)],.0135,EM,seg=7,k=1,round_=False,em=.12))
    for j in range(17):q=(j/16-.5)*2.6;o.append(ball(.017 if j%4 else .027,'#fff3fa' if j%4 else '#4fe3d6',V(.360+.206*K(q),.476-.030*K(q)**2-(.012 if j%4==0 else 0),.250*S(q)),seg=10,em=.4))
    for g in(-1,1):
        A=[V(.36,.50,g*.245),V(.24,.42,g*.33),V(.10,.20,g*.42),V(.0,-.10,g*.44),V(-.12,-.36,g*.52)];o.append(fan(A,[p+V(-.10-.05*k,-.02-.02*k,g*(.05+.035*k)) for k,p in enumerate(A)],'#35c9c2','#d2fff2',n=34,m=6,wave=.016,sc=.0,nrm=(1,.2,g),sway=RM(lambda P:ss(.5,-.3,P[:,1])*.8)))
    # ---- tangan
    def tangan(ha,up,si,no,l1,sway,buka):
        L_=[];pc=ha+up*.044;q=ball((.019,.050,.038),SK,seg=14);P=co(q);setco(q,P[:,:1]*no+P[:,1:2]*up+P[:,2:3]*si+pc);L_.append(q)
        for f,(l,a) in enumerate(((.082,-.26),(.100,-.08),(.096,.09),(.076,.27))):
            e=pc+up*.030+si*(-.027+f*.018);d_=up*K(a*buka)+si*S(a*buka);L_.append(tube([e,e+d_*l*.55+no*l1*.3,e+d_*l+no*l1],[.0122,.0108,.0068],SK,seg=8,k=3))
        e=pc-up*.012-si*.030;L_.append(tube([e,e+up*.030-si*.030,e+up*.066-si*.038+no*l1*.5],[.014,.012,.007],SK,seg=8,k=3))
        for q in L_:paint(q,SK,sway=sway);o.append(q)
    up=ax*.8+V(0,.45,-.05);up/=np.linalg.norm(up);si=np.cross([1,0,0],up);si/=np.linalg.norm(si);tangan(ha,up,si,np.cross(up,si),-.004,2.0,1.15)
    A=ARM[-1];u2=(A[4]-A[3]);u2/=np.linalg.norm(u2);u2=u2*.7+V(.25,-.05,-.65)*.6;u2/=np.linalg.norm(u2);n2=V(.35,-.85,.2);n2-=u2*(n2@u2);n2/=np.linalg.norm(n2);tangan(A[4],u2,np.cross(n2,u2),n2,-.020,1.25,.75)
    for g in(-1,1):
        A=ARM[g];d_=A[4]-A[3];d_/=np.linalg.norm(d_);u=np.cross(d_,[1,0,.2]);u/=np.linalg.norm(u);w=np.cross(d_,u)
        for c_ in(.62,.74,.84):p=A[3]*(1-c_)+A[4]*c_;o.append(tube([p+(u*K(q)+w*S(q))*(.043-.008*c_) for q in np.linspace(0,2*PI,17)],.0062,EM if c_!=.74 else '#fff3fa',seg=6,k=1,round_=False,sway=1.775 if g>0 else 1.25,em=.12))
        d_=A[2]-A[1];d_/=np.linalg.norm(d_);u=np.cross(d_,[1,0,.2]);u/=np.linalg.norm(u);w=np.cross(d_,u);p=A[1]*.55+A[2]*.45;o.append(tube([p+(u*K(q)+w*S(q))*.056 for q in np.linspace(0,2*PI,19)],.008,EM,seg=6,k=1,round_=False,em=.12))
    # ---- kepala (dipahat besar, lalu dikecilin biar seimbang sama badan)
    kp=len(o);H=V(0,0,0);R=V(.330,.352,.330)
    jw=lambda y:1-.34*np.asarray(ss(-.02,-1.02,y))**1.1
    def hd(P):
        d=P/R;f=ss(.30,.9,d[:,0]);k=np.tile(hx(SK),(len(P),1));k=mx_(k,lt(SK,.24),f*.6);k=mx_(k,lt(SK,.42),np.exp(-((d[:,2]/.10)**2+((d[:,1]+.14)/.22)**2))*f*.35)
        for g in(-1,1):k=mx_(k,hx('#f7857c'),np.exp(-(((d[:,2]-g*.58)/.20)**2+((d[:,1]+.40)/.12)**2))*f*.55)
        return k
    h=ball(R,hd,seg=56);P=co(h);y=P[:,1]/R[1];P[:,2]*=jw(y);P[:,0]*=1-.13*ss(-.25,-1,y);setco(h,P);o.append(h)
    def face(y,z,off=0):
        s=float(jw(y/R[1]));xx=R[0]*(1-.13*float(ss(-.25,-1,y/R[1])))*math.sqrt(max(.01,1-(y/R[1])**2-(z/s/R[2])**2));return V(xx+off,y,z)
    ED=1.21;cy,cz=-.068,.146;WZ=.086;tl=lambda q:.014*q             # q -1 dalam .. 1 luar, sudut luar naik dikit
    ua=lambda q:.070*max(0,1-abs(q+.08)**2.3)**.62+tl(q);da=lambda q:-.050*max(0,1-abs(q-.08)**2.2)**.75+tl(q)
    for g in(-1,1):
        def isi(F_up,F_dn,q0,q1,off,col,nq=22,nr=7,**kw):
            Vv=[];Fc=[]
            for a in range(nq+1):
                q=q0+(q1-q0)*a/nq;hi,lo=F_up(q),F_dn(q);lo=min(lo,hi)
                for r_ in range(nr+1):Vv.append(face(cy+lo+(hi-lo)*r_/nr,g*(cz+WZ*q),off))
            for a in range(nq):
                for r_ in range(nr):k=a*(nr+1)+r_;Fc.append((k,k+nr+1,k+nr+2,k+1))
            m=mk(Vv,Fc,col,closed=False,sway=ED,**kw)
            if sum(p.normal.x for p in m.data.polygons)<0:m.data.flip_normals()
            o.append(m)
        isi(ua,da,-1,1,.004,lambda P:mx('#b9c6dc','#fbfdff',ss(cy+.066,cy+.010,P[:,1])))
        def bulat(r0,qc,yc,off,col,ky=1.0,**kw):   # lingkaran dipotong kelopak
            rq=r0/WZ;top=lambda q:min(yc+ky*math.sqrt(max(0,r0*r0-((q-qc)*WZ)**2)),ua(q)-.001);bot=lambda q:max(yc-ky*math.sqrt(max(0,r0*r0-((q-qc)*WZ)**2)),da(q)+.002);isi(top,bot,qc-rq,qc+rq,off,col,**kw)
        yc=.012;qc=-.03
        def iris(P):
            r_=np.hypot(P[:,1]-cy-yc,P[:,2]-g*(cz+WZ*qc))/.060;k=mx('#3fe0c8','#123f8c',ss(cy-.045,cy+.045,P[:,1]));k=mx_(k,hx('#c4fff2'),np.exp(-((P[:,1]-cy+.026)/.016)**2)*.55);return mx_(k,hx('#0a1c44'),ss(.76,1.0,r_)*.9)
        bulat(.060,qc,yc,.008,iris,1.04,em=.12);bulat(.030,qc,yc+.002,.011,'#060d1e',1.08)
        for zq,yy,rr,e in((.20,.036,.0165,1),(-.30,-.014,.0085,.8)):
            m=ball((.003,rr*1.1,rr),'#ffffff',face(cy+yy,g*(cz+WZ*zq),.014),seg=12,em=e,sway=ED);o.append(m)
        Q=np.linspace(-1.0,1.0,15);o.append(tube([face(cy+ua(q)+.002,g*(cz+WZ*q),.010) for q in Q]+[face(cy+tl(1)+.020,g*(cz+WZ*1.20),.006)],[.002,.005,.007,.0085,.010,.011,.012,.0125,.013,.0135,.0135,.013,.012,.011,.009,.001],'#131a33',seg=7,k=2,sway=ED))
        for q,l in((.55,.020),(.78,.028),(.95,.030)):p=face(cy+ua(q)+.004,g*(cz+WZ*q),.012);o.append(tube([p,p+V(.006,l*.6,g*l*.45),p+V(.002,l*1.25,g*l*.95)],[.007,.005,.001],'#131a33',seg=5,k=2,sway=ED))
        o.append(tube([face(cy+da(q)-.001,g*(cz+WZ*q),.007) for q in np.linspace(-.55,1,9)],[.0008,.002,.0026,.003,.0034,.004,.0046,.005,.005],'#5a3a4a',seg=5,k=2,sway=ED))
        o.append(tube([face(cy+ua(q*.95)+.026-.006*abs(q),g*(cz+WZ*q),.003) for q in np.linspace(-.8,1.0,9)],[.0008,.0022,.003,.0032,.0032,.0032,.003,.002,.0008],lt(SK,-.36),seg=5,k=2))
        o.append(tube([face(.060+.026*K((q+.35)*1.2)-.006*q,g*(cz+.004+.092*q),.005) for q in np.linspace(-1,1,9)],[.004,.0075,.0085,.0085,.008,.007,.0055,.004,.0012],'#23386e',seg=6,k=2))
        for a,b_,r_ in((-.150,.222,.0065),(-.170,.200,.0045),(-.138,.246,.0045)):o.append(ball((.003,r_,r_),'#b8fff0',face(a,g*b_,.002),seg=8,em=.5))
        e=V(-.02,-.03,g*.305);o.append(fan([e+V(.05,.07,0),e+V(.02,0,g*.02),e+V(.03,-.06,-g*.01)],[e+V(-.10,.20,g*.15),e+V(-.10,.05,g*.21),e+V(-.05,-.08,g*.11)],T1,FN,n=17,m=7,wave=.008,nrm=(1,0,0),sc=.05,em=.06));o.append(ball(.020,'#fff4fb',e+V(.05,-.115,0),seg=12,em=.5));o.append(ball((.011,.030,.011),'#4fe3d6',e+V(.05,-.165,0),seg=10,em=.5))
    LX=np.linspace(-1,1,17);mz=.070;tg=lambda a:-.203+.026*abs(a)**1.8
    for tp_ in(1,0):
        A=[face(tg(a),mz*a,.005) for a in LX];h_=[(.0150*(1-abs(a)**2.0)*(1-.32*math.exp(-(a/.15)**2)) if tp_ else -.0210*(1-abs(a)**2.2)) for a in LX];G=[A,[face(tg(a)+k*.55,mz*a,.012) for a,k in zip(LX,h_)],[face(tg(a)+k,mz*a,.002) for a,k in zip(LX,h_)]]
        q=surf(G,(lambda P:np.tile(hx('#d2505f'),(len(P),1))) if tp_ else (lambda P:mx_(np.tile(hx('#ee7381'),(len(P),1)),hx('#ffe0e2'),np.exp(-((P[:,1]+.215)/.0045)**2-((P[:,2])/.022)**2)*.8)),cv=False,closed=False)
        if sum(p.normal.x for p in q.data.polygons)<0:q.data.flip_normals()
        o.append(q)
    o.append(tube([face(tg(a),mz*1.08*a,.008) for a in np.linspace(-1,1,11)],[.001,.0025,.003,.003,.003,.003,.003,.003,.003,.0025,.001],'#8a2c3c',seg=5,k=2));o.append(ball((.011,.010,.014),lt(SK,.22),face(-.122,0,.0),seg=10))
    # ---- rambut: tebal, belah samping, jatuh bergelombang ke bahu dan punggung
    def rc(P):
        y=P[:,1];a=np.arctan2(P[:,2],P[:,0]+.1);k=mx(H0,H1,ss(.30,-.75,y));k=mx_(k,hx(H2),ss(-.75,-2.0,y)*.95);k=mx_(k,hx('#7cc9ff'),np.exp(-((y-.235-.02*S_(a*9))/.035)**2)*.30);return np.clip(k*(.93+.09*S_(a*46+y*2)+.05*S_(a*97+y*4))[:,None],0,1)
    cp=ball(R*V(1.10,1.10,1.13),'#ffffff',seg=44);P=co(cp);d=P/(R*1.12);u=ss(.30,.02,d[:,0]-.75*np.clip(d[:,1],0,1)+.05);P*=(.80+.20*u)[:,None];setco(cp,P);tf(cp,(-.035,.03,0));o.append(paint(cp,rc,sway=1.25))
    r=random.Random(11);pb=-.075
    for j in range(22):   # poni panjang disapu dari belahan ke pelipis, dahi kebuka
        g=1 if j<13 else -1;q=(j/12) if g>0 else (j-13)/8;z0=pb+g*(.008+.10*q);z1=g*(.215+.105*q) if g>0 else -(.205+.115*q);ym=.300-.03*q;yb=.075-.20*q if g>0 else .060-.20*q
        A=[V(.10-.07*q,.362,z0),V(.262-.09*q,ym,z0*.55+z1*.45),face(yb+.10,z1*.86,.026-.006*q) if abs(z1*.86)<.3 else V(.12,yb+.1,z1),V(.215-.10*q,yb-.02,g*(.292+.028*q)),V(.13-.07*q,yb-.17,g*(.325+.03*q))];o.append(tube(A,[.030,.046,.044,.036,.004],rc,seg=7,k=4,flat=.42,up=(0,0,1),sway=RM(lambda P:ss(.1,-.15,P[:,1])*.10)))
    def ikal(c0,L,zs,back,w,wv,am,maju=0):
        pt=[c0]
        for u in np.linspace(.10,1,11):pt.append(V(c0[0]-back*S(min(1,u*1.3)*PI/2)+maju*S(u*PI)+.055*S(u*9+wv)*am*u,c0[1]-L*u,c0[2]+zs*(S(min(1,u*1.5)*PI/2)*.75+.25*u)+.075*K(u*8.5+wv)*am*min(1,u*1.8)))
        o.append(tube(pt,[x*w for x in(.055,.080,.088,.090,.090,.086,.080,.070,.058,.042,.024,.002)],rc,seg=7,k=2,flat=.92,sway=RM(lambda P,y0=c0[1],L=L:np.clip((y0-.15-P[:,1])/L,0,1)**1.4)))
    for g in(-1,1):       # jatuh di depan bahu, membingkai muka
        for k_ in range(7):q=k_/6;ikal(V(.13-.20*q,.10+.10*q,g*(.315+.010*q)),1.35+.45*r.random()-.25*(k_==0),g*(.05+.13*q),.02+.08*q,.62+.25*r.random(),r.random()*6,.85,.10*(1-q))
    for j in range(44):   # punggung
        q=((j*.618034)%1)*2-1;ly=j%3;ikal(V(-.20+.05*ly-.06*(1-q*q),.20*(1-q*q)+.05,.315*q),1.85+.55*r.random()-.12*ly,q*(.34+.10*r.random()),.30+.22*r.random()-.10*ly,.85+.35*r.random(),r.random()*6,1.1)
    # ---- mahkota tipis: karang ramping, mutiara, permata
    N=11
    for j in range(N):
        a=(j/(N-1)-.5)*2.35;hh=.150*K(a*.80)**1.8+.030*(j%2==1)+.030;p=V(.215*K(a)-.03,.352-.10*(1-K(a)),.325*S(a));u=V(.12,1,.40*S(a));u/=np.linalg.norm(u);cc=lambda P,p=p,hh=hh:mx(EM,'#ffd9e6',ss(p[1],p[1]+hh,P[:,1]))
        o.append(tube([p-u*.02,p+u*hh*.5+V(0,0,.008*(-1)**j),p+u*hh],[.014,.011,.004],cc,seg=7,k=4,em=.10))
        if j%2==1:
            for s_ in(-1,1):q=p+u*hh*.42;o.append(tube([q,q+u*hh*.16+V(0,0,s_*.030),q+u*hh*.38+V(0,0,s_*.040)],[.009,.007,.003],cc,seg=6,k=3,em=.10))
        o.append(ball(.0165+.009*(j==5),'#fff6fc',p+u*(hh+.012),seg=12,em=.6))
    o.append(tube([V(.232*K(a)-.03,.342-.10*(1-K(a)),.340*S(a)) for a in np.linspace(-1.45,1.45,25)],.0145,lt(EM,.1),seg=8,k=1,em=.1));o.append(ball((.018,.034,.026),'#35e0d6',V(.226,.352,0),seg=14,em=.7))
    HN=V(CX(1.36)+.035,1.500,0);SC=.76
    for q in o[kp:]:tf(q,HN,(0,0,0),SC)
    for q in o:
        A=q.data.attributes['sw'];v=np.empty(len(q.data.vertices),np.float32);A.data.foreach_get('value',v);v[v<1.2]=1.25;A.data.foreach_set('value',v)
    fin(name or f'f{i}',o,ao=.40,dist=.30,sharp=60)
