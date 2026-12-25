# garis rambut: (arah, tinggi dari mata)
GC=[(0,.115),(25,.11),(45,.085),(62,.06),(72,.0),(82,-.03),(95,.012),(115,-.01),(135,-.06),(155,-.1),(180,-.11)]
GM=[(0,.112),(25,.108),(45,.085),(62,.065),(72,.01),(82,-.02),(95,.014),(115,-.005),(135,-.06),(155,-.1),(180,-.105)]
def bawah(s,ph,r,y,z0=.02):a=rad(ph);return np.array([np.sin(a)*r,s.ey+y,z0+.0+np.cos(a)*r])
# poni: dari ubun-ubun turun ke dahi
def poni(s,L,belah=8,ujung=.024,lift=.022,w=.05,sapu=.25,dl=.0,root=62):
    for ph in L:
        sd=1 if ph>=belah else -1;j=s.r.uniform(-1,1);far=abs(ph-belah)/50;e=ujung-.055*far**1.6+j*.007+s.r.choice([0,0,.012,-.01])
        a=s.pt(belah+(ph-belah)*.3,root+14+j*3,lift+.014);b=s.pt(belah+(ph-belah)*.72,47+j*2,lift+.012);ph2=ph+sd*sapu*14*(.4+far)
        q=s.pt(ph2,(e+.03-.03)*0+16,lift);c=bawah(s,ph2,np.linalg.norm((q-s.C)[[0,2]])+.004,e,.075)
        s.kunci([a,b,q,c],w*s.r.uniform(1.05,1.4),n=9,tip=.3,min_=.012+dl,v1=.9)
# kunci jatuh dari ubun-ubun ke bawah, lalu menggantung
def jatuh(s,ph,y,lift,w,r1,crown=80,belah=0,wave=0,wf=3,n=11,lip=0,**k):
    j=s.r.uniform(-1,1);q=s.pt(ph,8,lift+.012);rq=np.linalg.norm((q-s.C)[[0,2]]);a_=abs(ph);sg=np.sign(ph) or 1;pe=ph if y>-.25 else sg*(np.interp(a_,[50,92],[44,72]) if a_<92 else np.interp(a_,[92,180],[114,180]));K=[s.pt(ph*.6+belah,crown+j*2,lift*.7+.018),s.pt(ph*.85,62,lift*.8+.014),s.pt(ph*.97,36,lift+.008),q]
    y0=q[1]-s.ey
    for t in(.35,.7,1.):K.append(bawah(s,ph+(pe-ph)*min(1,t*1.25),rq+(r1-rq)*t-lip*max(0,t-.6)*2.5,y0+(y-y0)*t+ (j*.015 if t==1 else 0),.075-.03*t))
    return s.kunci(K,w,n=n,wave=wave,wf=wf,wp=ph*.09+j*.5,ear=True,min_=.012,**{'v1':.84,**k})
def rata(a,b,n):return np.linspace(a,b,n)
# ---------- cewe
def f0(s):
    s.gl=.023;s.gf=3.3
    s.kulit(GC)
    for ph in rata(62,298,17):p=(ph+180)%360-180;jatuh(s,p,-.5 if abs(p)>95 else -.42,.012,.085,.14)
    for ph in rata(56,304,21):p=(ph+180)%360-180;jatuh(s,p,-.58 if abs(p)>95 else -.47,.028,.08,.165,tip=.34)
    for ph in(76,86,96,106,-76,-86,-96,-106):jatuh(s,ph,-.245,.012,.07,.125,tip=.4)
    for ph in(56,64,73,-56,-64,-73):jatuh(s,ph,-.43,.02,.07,.16,tip=.4)
    for ph in(44,52,-40,-50):jatuh(s,ph,-.16-.12*(abs(ph)>47),.03,.05,.165,crown=66)
    poni(s,rata(-40,44,11),lift=.018);poni(s,rata(-34,38,7),lift=.03,w=.04,dl=.008)
def f1(s):
    s.gl=.012;s.gf=5.
    s.kulit(GC)
    for ph in rata(62,298,15):p=(ph+180)%360-180;jatuh(s,p,-.46,.016,.085,.18,wave=.030,wf=2.6,n=22)
    for ph in rata(54,306,21):p=(ph+180)%360-180;jatuh(s,p,-.53+.05*np.cos(ph*.3),.036,.075,.215,wave=.046,wf=2.6,n=25,tip=.36)
    for ph in(76,86,96,106,-76,-86,-96,-106):jatuh(s,ph,-.245,.014,.07,.13,wave=.012,tip=.4)
    for ph in(40,50,-40,-50):jatuh(s,ph,-.22,.036,.05,.2,crown=64,wave=.024,wf=1.6,n=13)
    poni(s,rata(-42,42,11),belah=2,ujung=.03,lift=.022,sapu=.9);poni(s,rata(-38,38,6),belah=2,ujung=.045,lift=.034,w=.036,sapu=1.1,dl=.008)
def f2(s):
    s.gl=.016;s.gf=3.8
    s.kulit(GC)
    for ph in rata(62,298,17):p=(ph+180)%360-180;jatuh(s,p,-.165,.02,.085,.15,n=9,lip=.03,tip=.45)
    for ph in rata(50,310,23):p=(ph+180)%360-180;jatuh(s,p,-.185,.04,.072,.185,n=10,lip=.05,tip=.4)
    for ph in(42,-42):jatuh(s,ph,-.12,.032,.045,.165,crown=66,n=9)
    poni(s,rata(-40,42,12),belah=6,lift=.02);poni(s,rata(-34,36,7),belah=6,lift=.032,w=.04,dl=.008)
def kuncir(s,tie,out,y,n,w,spread,wave,side=0,wf=1.6):
    out=nm(np.array(out,float));u=nm(np.cross(out,[0.,1,0]));vv=np.cross(u,out)
    for i in range(n):
        a=i*2.4;rr=spread*np.sqrt((i+.5)/n);o=u*np.cos(a)*rr+vv*np.sin(a)*rr;b=tie+out*.055+o*.7+[0,.018,0];c=tie+out*(.085+rr*.4)+o*1.25+[0,-.07,0]
        d=tie+out*(.075+rr*.3)+o*1.15+[0,(y-tie[1])*.62,0];e=tie+out*(.05+rr*.2)+o*.55+[0,(y-tie[1])*(1-.12*s.r.rand()),0]
        s.kunci([tie+o*.25,b,c,d,e],w*s.r.uniform(.85,1.15),n=22,free=True,axis=tie+out*.06+[0,-.2,0],wave=wave,wf=wf,wp=i*.35,tip=.22,w0=.4,b=.3,v1=.88)
def ikat(s,c,ax,r,h,col=.35):
    ax=nm(np.array(ax,float));u=nm(np.cross(ax,[.1,1,.2]));v=np.cross(ax,u);m=12;P=[];N=[]
    for j,(rr,hh) in enumerate([(r*.8,-h),(r*1.1,-h*.5),(r*1.1,h*.5),(r*.8,h)]):
        for i in range(m+1):a=i/m*6.2832;d=u*np.cos(a)+v*np.sin(a);P.append(c+d*rr+ax*hh);N.append(nm(d+ax*(-.5,-.2,.2,.5)[j]))
    F=np.array([[a*(m+1)+i,a*(m+1)+i+1,(a+1)*(m+1)+i+1,(a+1)*(m+1)+i] for a in range(3) for i in range(m)]);s.add(np.array(P),np.array(N),np.tile([.9,.6],(len(P),1)),F,col)
def sanggul(s,tie,L,lift=.012,w=.062,side=None):
    for ph,el in L:
        a=s.pt(ph,el,.004);dt=nm(tie-s.C);da=nm(a-s.C);K=[a]
        for t in(.33,.66):d=nm(da*(1-t)+dt*t);K.append(s.C+d*(s.R(d)+lift+.006*np.sin(t*3.1)))
        K.append(s.C+dt*(s.R(dt)+.02));s.kunci(K,w,n=8,tip=.45,min_=.009,b=.16,v0=.02,v1=.6,w0=.45,gl=0)
def f3(s):
    s.gl=.011;s.gf=5.
    s.kulit(GC,fade=.03);tie=s.pt(180,38,.03);out=[0,.35,-1]
    sanggul(s,tie,[(p,e) for p,e in [(20,44),(-20,44),(38,38),(-38,38),(52,27),(-52,27),(63,16),(-63,16),(74,4),(-74,4),(100,8),(-100,8),(116,-4),(-116,-4),(132,-18),(-132,-18),(148,-28),(-148,-28),(163,-33),(-163,-33),(180,-34),(0,52)]])
    sanggul(s,tie,[(p*q,e) for p,e in [(30,50),(57,36),(70,24),(90,18),(120,12),(145,-6),(170,-14)] for q in(1,-1)],lift=.02,w=.05)
    ikat(s,tie+nm(np.array(out))*.02,out,.034,.016);kuncir(s,tie+nm(np.array(out))*.02,out,s.ey-.36,20,.075,.06,.034,wf=2.)
    for ph in(58,-58):jatuh(s,ph,-.13,.014,.026,.142,crown=55,n=9)
    poni(s,rata(-42,44,11),belah=6,lift=.018);poni(s,rata(-34,36,6),belah=6,lift=.028,w=.036,dl=.008)
def f4(s):
    s.gl=.011;s.gf=5.
    s.kulit(GC,fade=.03)
    for q in(1,-1):
        tie=s.pt(118*q,33,.028);out=[q*.95,.3,-.32]
        sanggul(s,tie,[(p*q,e) for p,e in [(6,66),(12,52),(28,44),(44,36),(56,26),(66,14),(76,3),(100,4),(118,-6),(134,-18),(150,-28),(168,-33),(178,-14),(177,10),(176,34),(172,58)]],w=.06)
        c=tie+nm(np.array(out))*.022;ikat(s,c,out,.028,.013);kuncir(s,c,out,s.ey-.42,15,.066,.046,.034,wf=2.2)
        # pita
        u=nm(np.cross(out,[0,0,1.]));f=np.array([0,0,1.])
        for z in(1,-1):s.kunci([c+[0,.022,0],c+f*z*.03+np.array([q*.014,.05,0]),c+f*z*.066+[q*.02,.048,0],c+f*z*.068+[q*.012,.018,0],c+f*z*.02+[0,.016,0]],.05,free=True,n=9,m=3,tip=.7,w0=.6,col=.35,v0=.55,v1=.6,push=False,axis=c-[0,.1,0])
    for ph in(56,-56):jatuh(s,ph,-.15,.016,.03,.148,crown=60,n=9)
    poni(s,rata(-42,44,11),belah=5,lift=.018);poni(s,rata(-34,36,6),belah=5,lift=.028,w=.036,dl=.008)
# ---------- cowo
def pendek(s,ph,y,lift,w,n=7,flick=0,crown=78,jit=1,ear=False,**k):
    j,j2=s.r.uniform(-1,1,2)*jit;p2=ph+j2*7;el=np.degrees(np.arctan2(y-.03,.16));K=[s.pt(ph*.7,crown+j*4,lift+.008),s.pt(ph+j2*3,(crown+el)*.55+4,lift+.012+j*.004),s.pt(p2,el+17,lift+.006),s.pt(p2+j*5,el+j*3,(lift*.55 if y>-.02 else lift*.25)+flick)]
    s.kunci(K,w,n=n,min_=.01,ear=ear,**k)
def sisi(s,lift=.012,w=.052):
    for ph,y in [(66,.0),(76,-.02),(90,.012),(104,.005),(118,-.015),(132,-.045),(146,-.08),(160,-.1),(174,-.11)]:
        for q in(1,-1):pendek(s,ph*q,y,lift,w,crown=60,b=.18)
GS=[(0,.112),(25,.108),(45,.085),(60,.055),(72,-.01),(82,-.05),(95,.0),(115,-.02),(135,-.075),(155,-.11),(180,-.115)]
def m0(s):
    # mohawk: samping cepak, jambul lancip dari dahi sampai tengkuk
    s.kulit(GS,fade=.10,lift=.004,col=1.1)
    k0=len(s.P)
    for i,a in enumerate(np.linspace(26,196,17)):
        p=np.interp(a,[26,60,95,140,196],[.095,.145,.150,.115,.06])
        for q in(-1,1,0):
            d=nm(np.array([q*.17,np.sin(rad(a)),np.cos(rad(a))]));b=s.C+d*(s.R(d)-.006);o=nm(np.array([0,np.sin(rad(a)),np.cos(rad(a))])*1.+np.array([0,.32 if a>120 else .05,-.42 if a<150 else -.1]));L=p*s.r.uniform(.88,1.14)*(1.1 if q==0 else .82);x=np.array([-q*.10*L,0,0])
            s.kunci([b,b+o*L*.4+x*.3,b+o*L*.78+x*.8+[0,0,-.10*L],b+o*L*1.05+x+[0,.02*L,-.26*L]],.070 if q else .06,n=8,free=True,axis=b-[(q or (1 if i%2 else -1))*.3,.02,0],b=.34,push=False,w0=.8,tip=.3,ay=.6)
        # lapisan melintang, biar jambulnya tetap tebal dari depan dan belakang
        if i%2==0:
            for q in(-1.2,-.4,.4,1.2):
                d=nm(np.array([q*.13,np.sin(rad(a)),np.cos(rad(a))]));b=s.C+d*(s.R(d)-.006);o=nm(np.array([q*.10,np.sin(rad(a))+(.32 if a>120 else .05),np.cos(rad(a))-(.42 if a<150 else .1)]));L=p*s.r.uniform(.9,1.12)*(1-.12*abs(q));sd=np.array([-q*.05*L,0,0])
                s.kunci([b,b+o*L*.4,b+o*L*.78+sd+[0,0,-.08*L],b+o*L*1.03+sd*2+[0,.02*L,-.22*L]],.062,n=8,free=True,axis=b-o*0-[0,.0,.3 if a<110 else -.3],b=.3,push=False,w0=.85,tip=.3,ay=.6)
    # arah cahaya diratakan sepanjang jambul: kartu yang kelihatan dari samping nggak mantul jadi garis
    for k in range(k0,len(s.P)):
        q=s.P[k]-s.C;r=nm(q*[0,1,1]);x=s.N[k][:,:1];sx=np.where(np.abs(q[:,:1])>.012,np.sign(q[:,:1]),np.sign(x+1e-6));s.N[k]=nm(r*.62+np.c_[sx*.62,sx*0,sx*0]+s.N[k]*.45)
    for ph in(-9,3,13):s.kunci([s.pt(ph,40,.03),s.pt(ph*1.3,33,.06),s.pt(ph*1.9,24,.055),s.pt(ph*2.4,17,.028)],.034,n=8,min_=.012)
def m1(s):
    s.gl=.016;s.gf=5.5
    s.kulit(GM);sisi(s,.02)
    for ph in rata(52,308,21):p=(ph+180)%360-180;pendek(s,p,-.015 if abs(p)<120 else -.075,.036,.078,flick=.030,jit=1.6,n=9)
    for ph in rata(40,320,20):p=(ph+180)%360-180;pendek(s,p,.055,.056,.07,crown=80,flick=.034,jit=2,n=9)
    poni(s,rata(-50,52,13),belah=-6,ujung=.024,lift=.032,w=.056,sapu=.3);poni(s,rata(-44,46,10),belah=-6,ujung=.045,lift=.048,w=.05,sapu=.9,dl=.014)
    c=s.pt(170,82,.045);s.kunci([c+[0,-.02,0],c+[.004,.035,-.012],c+[.02,.075,.0],c+[.03,.075,.045],c+[.02,.045,.07]],.026,n=11,free=True,axis=c-[0,.05,0],push=False)
def m2(s):
    s.gl=.018;s.gf=3.8
    # mullet: depan pendek bertekstur, belakang panjang
    s.kulit(GM);sisi(s,.016,.06)
    for ph in rata(116,244,11):p=(ph+180)%360-180;jatuh(s,p,-.27-.05*np.cos(rad(ph-180))+s.r.uniform(-.02,.02),.018,.075,.125,crown=62,n=12,lip=-.03,tip=.3)
    for ph in rata(104,256,12):p=(ph+180)%360-180;jatuh(s,p,-.21-.05*np.cos(rad(ph-180))+s.r.uniform(-.03,.02),.034,.062,.155,crown=70,n=12,lip=-.05,tip=.3)
    for ph in rata(58,302,15):p=(ph+180)%360-180;pendek(s,p,.055 if abs(p)<120 else .02,.034,.068,crown=80,flick=.02,jit=1.4,n=8)
    for ph in rata(40,320,13):p=(ph+180)%360-180;pendek(s,p,.105,.054,.06,crown=84,flick=.03,jit=1.8,n=8)
    poni(s,rata(-46,48,9),belah=14,ujung=.058,lift=.032,w=.052,sapu=.7);poni(s,rata(-38,40,6),belah=14,ujung=.078,lift=.05,w=.046,sapu=1.1,dl=.012)
def m3(s):
    s.gl=.012;s.gf=5.
    # undercut: samping cepak rapi, atas panjang disapu miring ke satu sisi
    s.kulit(GS,fade=.12,lift=.004,col=1.1)
    for e0,h,w,n in((78,.030,.085,9),(62,.044,.082,11),(46,.058,.078,12),(33,.070,.072,12),(25,.078,.062,10)):
        for i,x in enumerate(rata(-1,1,n)):
            j,j2=s.r.uniform(-1,1,2);ph=x*(50 if e0<50 else 62 if e0<70 else 150);sw=46+14*j-18*x;up=min(80,e0+17)
            a=s.pt(ph,e0-7*abs(x)*(e0<50),.002);K=[a,s.pt(ph+sw*.10,e0+8,h*.75),s.pt(ph+sw*.35,up,h*1.25),s.pt(ph+sw*.75+12,e0*.86+10,h*1.05),s.pt(ph+sw+26,e0*.62+4+j2*4,h*.62+.010)]
            s.kunci(K,w,n=12,min_=.010,w0=.42,tip=.2,ay=.5)
    for ph,e in((26,.03),(36,.055),(16,.062)):s.kunci([s.pt(ph-16,40,.08),s.pt(ph-6,33,.10),s.pt(ph+2,22,.075),bawah(s,ph+8,.170,e,.075)],.034,n=9,min_=.018)
def m4(s):
    # gimbal: tali-tali tebal jatuh ke samping dan belakang
    s.kulit(GM,fade=.02)
    for r_,(el,n,y,lift) in enumerate([(24,26,-.17,.014),(42,26,-.14,.026),(60,21,-.10,.038),(78,12,-.05,.058)]):
        for i in range(n):
            ph=(i+.5*(r_%2))/n*360-180+s.r.uniform(-3,3);a_=abs(ph);sg=np.sign(ph) or 1
            pe=ph if a_>70 else sg*(64+a_*.32);yy=y-.06*ss(90,170,a_)+s.r.uniform(-.025,.025);f=1-a_/70 if a_<70 else 0
            q=s.pt(pe,8,lift);r1=np.linalg.norm((q-s.C)[[0,2]]);K=[s.pt(ph,min(86,el+8),.002),s.pt(ph+(pe-ph)*.35,el*.95+10*f,lift*.9),s.pt(ph+(pe-ph)*.8,mix_(el*.72,46,f*.8),lift),s.pt(pe,24,lift),q,bawah(s,pe,r1+.006,yy*.45,.07),bawah(s,pe+s.r.uniform(-4,4),r1-.004,yy,.06)]
            s.kunci(K,.036,n=15,m=5,b=.6,min_=.012,ear=True,w0=.9,tip=.6,tumpul=True,v0=.1,v1=.74,wave=.003,wf=5,wp=i,ay=.8,col=1.05)
def mix_(a,b,t):return a+(b-a)*t
for i,f in enumerate([m0,m1,m2,m3,m4]):s=Rb('m',20+i);f(s);s.simpan(f'rb{i}m')
for i,f in enumerate([f0,f1,f2,f3,f4]):s=Rb('f',40+i);f(s);s.simpan(f'rb{i}f')
