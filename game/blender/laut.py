# Ikan laut beneran: 136 jenis untuk 4 pulau. Bentuk, corak, dan sirip dibikin per jenis. Data untuk game ikut ditulis dari sini (ikanlaut.js)
import sys;sys.path.insert(0,'/home/user/mancing/blender')
from lib import *
import fish as FI
her=FI.her;_lt=lt
def lt(c,k):return tuple(float(v) for v in _lt(c,k))
V=lambda *a:np.array(a,float)
QL=[(54,34),(62,42),(66,42),(84,46),(130,62)]
class Ikan:
    def __init__(s,i,r,A,B,C):s.i=i;s.r=r;s.A,s.B,s.C=A,B,C;s.o=[];s.rg=random.Random(i*13+5);s.ir='#8a5a18'
    # ---- badan
    def badan(s,T,x0=1.1,x1=-1.05,pola=(),liuk=None,pk=.9,batas=(-.45,.15),em=0,insang=.27,sisik=0,gel=.3,N=None,seg=None,kasar=0,kilap=.35,benjol=None):
        n,m=QL[s.r];N=N or n;seg=seg or m;T=np.array(T,float);s.cen=cen=lambda t:V(x0+(x1-x0)*t,*(liuk(t) if liuk else(0,0)))
        ts=np.unique(np.r_[np.linspace(0,.08,7),np.linspace(.08,1,N-6)]);top,bot,wid=[np.maximum(her(T[:,0],T[:,q],ts),.004) for q in(1,2,3)];an=np.linspace(0,2*PI,seg,endpoint=False);G=[];U=[]
        for t,p,q,w in zip(ts,top,bot,wid):
            e=cen(t);d=cen(min(1,t+.01))-cen(max(0,t-.01));d/=np.linalg.norm(d);z=V(0,0,1)-d*d[2];z/=np.linalg.norm(z);u=np.cross(z,d);u=u if u[1]>0 else -u;R=[]
            for h in an:
                S1,K1=S(h),K(h);R.append(e+u*(p if S1>0 else q)*np.sign(S1)*abs(S1)**pk+z*w*np.sign(K1)*abs(K1)**pk);U.append((t,S1,K1))
            G.append(R)
        t,v,z=np.array(U).T;PP=np.array([p for R in G for p in R]);no=nz(PP,3.2,s.i)
        if benjol:PP=benjol(PP,t,v,z);G=PP.reshape(len(ts),seg,3)
        if kasar:PP=PP*(1+kasar*nz(PP,7,s.i)[:,None]);G=PP.reshape(len(ts),seg,3)
        A,B=hx(s.A),hx(s.B);k=mx_(np.tile(B,(len(t),1)),A,ss(*batas,v+.12*no));k=mx_(k,lt(s.A,-gel),ss(.35,1,v)*.75);k=mx_(k,lt(s.A,.45),np.exp(-((v-.25)/.16)**2)*kilap);k*=(1+.07*no)[:,None]
        if sisik:k=mx_(k,lt(s.A,.3),sisik*(S_(t*78)*S_(v*13+np.floor(t*12.4)*PI)>.3)*ss(insang,insang+.06,t)*ss(-.7,-.1,v));k=mx_(k,lt(s.A,-.3),sisik*.6*(S_(t*78)*S_(v*13+np.floor(t*12.4)*PI)<-.45)*ss(insang,insang+.06,t))
        for f in pola:k=f(s,k,t,v,z,PP,no)
        if insang:k*=(1-.32*np.exp(-((t-insang+.045*(1-v*v))/.011)**2)*(np.abs(v)<.75))[:,None]
        k=np.clip(k,0,1);ee=em
        if callable(em):E=em(t,v,z);ee=lambda P:E
        s.o.append(outward(surf(G,lambda P:k,cv=True,cap=True,closed=False,em=ee)));ff=lambda q,t:float(np.interp(t,ts,q));s.ff=ff;s.top,s.bot,s.wid=top,bot,wid
        s.H=lambda t:cen(t)+V(0,ff(top,t),0);s.U=lambda t:cen(t)-V(0,ff(bot,t),0)
        def on(t,q,g,off=0):
            h=math.asin(max(-1,min(1,q)));return cen(t)+V(0,(ff(top,t) if q>0 else -ff(bot,t))*abs(q)**pk,g*(ff(wid,t)*abs(K(h))**pk+off))
        s.on=on;return s
    # ---- sirip
    def ekor(s,sp=.55,L=.42,f=.45,up=1,dn=1,c=None,e=None,h=None,n=20):
        x,y,z=s.cen(1);h=h or max(s.ff(s.top,1),.03);x+=.04
        s.o.append(fan([(x+.05,y+h,z),(x,y,z),(x+.05,y-h,z)],[(x-L,y+sp*up,z),(x-L*(.86-.1*(f>.6)),y+sp*.6*up,z),(x-L*(1-f),y,z),(x-L*(.86-.1*(f>.6)),y-sp*.6*dn,z),(x-L*dn**.4,y-sp*dn,z)],c or s.C,e,n=n,m=5,wave=.014));return s
    def pg(s,t0,t1,h,lean=.3,pk=.35,c=None,e=None,n=16,bw=0,duri=0,rt=.62,sc=.06):
        Q=s.U if bw else s.H;g=-1 if bw else 1;ts=np.linspace(t0,t1,9);ba=[Q(q)-V(0,g*.03,0) for q in ts];hh=[h*float(ss(0,pk,u)*(1-rt*ss(pk,1,u))+.1) for u in np.linspace(0,1,9)]
        s.o.append(fan(ba,[p+V(-lean*k,g*k,0) for p,k in zip(ba,hh)],c or s.C,e,n=n,m=4,wave=.01,sc=sc))
        for j in range(duri):u=(j+.5)/duri;p=Q(t0+(t1-t0)*u)-V(0,g*.02,0);k=float(np.interp(u,np.linspace(0,1,9),hh))*1.12;s.o.append(tube([p,p+V(-lean*k*.5,g*k*.55,0),p+V(-lean*k,g*k,0)],[.016,.011,.003],lt(c or s.C,.35),seg=5,k=1))
        return s
    def dd(s,t=.31,q=-.25,L=.4,ang=.5,w=.3,up=0,c=None,e=None,n=11):
        for g in(-1,1):
            p=s.on(t,q,g,-.02);d=V(-K(ang),-.34+up,g*S(ang)*1.15);d/=np.linalg.norm(d);s.o.append(fan([p+[w*.32,.05,0],p+[0,0,0],p+[-w*.26,-.07,0]],[p+d*L*.72+[w*.7,.1,0],p+d*L*1.02+[0,.03,0],p+d*L*.8+[-w*.35,-.16,0]],c or s.C,e,n=n,m=4,wave=.01,nrm=(0,.6,g)))
        return s
    def sabit(s,t=.33,q=-.4,L=.85,ang=.75,w=.42,up=.15,back=.6,c=None,e=None,n=13,ben=0):
        # sirip dada kaku melengkung: hiu, tuna, paus
        for g in(-1,1):
            p=s.on(t,q,g,-.03);dr=lambda u:p+V(-back*L*u**1.5,(-.42+up)*L*u,g*S(ang)*L*u);U=np.linspace(0,1,8);wd=lambda u:w*(1-u)**.6*(1-.15*u)
            le=[dr(u)+V(wd(u)*.55+(ben*S(u*22)**2 if ben else 0),0,0) for u in U];tr=[dr(u)-V(wd(u)*.45,.02,0) for u in U];s.o.append(fan(le,tr,c or s.C,e,n=n+5,m=5,wave=.006,sc=.0,nrm=(0,1,0)));s.o.append(tube(le,[.045*w/.42*(1-.75*u) for u in U],c or s.C,seg=6,k=2,flat=.7))
        return s
    def finlet(s,t0=.7,t1=.94,n=6,h=.07,c=None):
        for bw in(0,1):
            for t in np.linspace(t0,t1,n):
                g=-1 if bw else 1;p=(s.U if bw else s.H)(t);s.o.append(fan([p+[.035,-g*.01,0],p+[-.02,-g*.01,0]],[p+[-.05,g*h,0],p+[-.085,g*h*.55,0]],c or s.C,n=3,m=2,wave=0))
        return s
    def fluk(s,sp=1.,L=.55,c=None,e=None,y=.03):
        x=s.cen(1)[0]
        for g in(-1,1):s.o.append(fan([(x+.14,y,g*.03),(x-.03,y+.01,g*.06),(x-.14,y,g*.01)],[(x-L*.42,y+.09,g*sp*.62),(x-L,y+.13,g*sp),(x-L*.66,y+.07,g*sp*.42),(x-L*.36,y+.03,g*.03)],c or s.A,e,n=17,m=6,wave=.012,sc=.015,nrm=(0,1,0)))
        s.o.append(ball((.16,.075,.09),c or s.A,(x+.02,y,0),seg=10));return s
    # ---- muka
    def mata(s,t=.13,q=.3,r=.075,out=.42,ir=None,fw=.25,em=0):
        for g in(-1,1):
            p=s.on(t,q,g,-r*out);s.o.append(eye(r,p,(fw,.08,g),ir or s.ir,seg=14 if s.r<2 else 20));s.o.append(tube([p+V(r*1.02*K(a),r*1.02*S(a),g*r*.2) for a in np.linspace(0,2*PI,11)],r*.12,lt(s.A,-.4),seg=4,k=1,round_=False))
        return s
    def mulut(s,t1=.1,q0=-.5,q1=.1,w=.012,c=None):
        for g in(-1,1):s.o.append(tube([s.on(u*t1+.004,q0+(q1-q0)*u**1.6,g,.003) for u in np.linspace(0,1,6)],[w,w,w,w,w*.8,w*.5],c or lt(s.A,-.75),seg=5,k=2))
        return s
    def gigi(s,t0,t1,q0,q1,n=8,L=.07,r=.018,dir=(.1,-1,0),c='#fffaf0',dalam=0):
        d=V(*dir)
        for g in(-1,1):
            for j in range(n):
                u=(j+.5)/n;p=s.on(t0+(t1-t0)*u,q0+(q1-q0)*u,g,.002-dalam);l=L*(.75+.4*((j*7)%3)/2);s.o.append(tube([p-d*l*.15,p+d*l*.55,p+d*l],[r,r*.65,.002],c,seg=5,k=1))
        return s
    def sungut(s,L,q=-.7,t=.03,n=1,c=None,r=.016,lb=.25,dn=.4):
        for g in(-1,1):
            for j in range(n):p=s.on(t+.02*j,q+.3*j,g);s.o.append(tube([p,p+V(.12*L,-dn*.5*L,g*lb*L),p+V(-.25*L,-dn*L-.1*j,g*lb*1.7*L),p+V(-.8*L,-dn*.9*L-.1*j,g*lb*1.9*L)],[r,r*.8,r*.5,.003],c or lt(s.A,-.2),seg=5,k=2))
        return s
    def moncong(s,L=.9,r=.08,c=None,y=.0,up=.08,bw=0):
        x=s.cen(0)[0];y+=s.cen(0)[1];s.o.append(tube([(x-.1,y,0),(x+L*.3,y+up*.3,0),(x+L*.7,y+up*.75,0),(x+L,y+up,0)],[r,r*.6,r*.3,.005],c or(lambda P:mx(lt(s.A,-.1),lt(s.A,-.45),ss(x,x+L,P[:,0]))),seg=9))
        if bw:s.o.append(tube([(x-.1,y-r*.8,0),(x+L*bw*.5,y-r*.7,0),(x+L*bw,y-r*.5,0)],[r*.6,r*.35,.004],lt(s.A,-.15),seg=7))
        return s
    def lampu(s,t=.12,L=.7,r=.09,c='#9ffcff',maju=.6):
        p=s.H(t);e=p+V(maju*L,L*.55,0);s.o+=[tube([p-V(0,.03,0),p+V(.02,L*.6,0),p+V(maju*L*.55,L*.92,0),e],[.035,.024,.018,.014],lt(s.A,.1),seg=6),ball(r,c,e,seg=12,em=1)]
        for j in range(4):s.o.append(tube([e,e+V(.1*K(j*1.6),-.16,.1*S(j*1.6))],[.012,.003],c,seg=4,k=1,em=.8))
        return s
    def pijar(s,n,q=-.6,t0=.12,t1=.9,r=.02,c='#7ff6ff'):
        for g in(-1,1):
            for j in range(n):s.o.append(ball(r,c,s.on(t0+(t1-t0)*j/(n-1),q,g,.002),seg=6,em=1))
        return s
    def mulutbulat(s,x,y,ry,rz,n=18,L=.17,c='#4a363f',jrg=3):
        s.o.append(ball((.05,ry*.97,rz*.97),'#14090d',(x-.02,y,0),seg=22));s.o.append(tube([(x+.01*K(2*q),y+ry*S(q),rz*K(q)) for q in np.linspace(0,2*PI,25)],.035,c,seg=6,k=1,round_=False))
        for j in range(n):
            q=2*PI*(j+.5)/n;d=-1 if S(q)>0 else 1
            if abs(S(q))<.3:continue
            l=L*(.6+.55*((j*2)%jrg)/(jrg-1));s.o.append(tube([(x+.01,y+ry*S(q)*.98,rz*K(q)*.98),(x+.06,y+ry*S(q)*.98+d*l*.5,rz*K(q)*.93),(x+.05,y+ry*S(q)*.98+d*l,rz*K(q)*.86)],[.022,.015,.002],'#f4f1e2',seg=5,k=2))
        return s
    def fin(s,ao=.5):fin(f'f{s.i}',s.o,ao=ao,dist=.5)
# ---- corak
hc=hx
def bar(c,cs,w=.03,v0=-1.1,v1=1.1,mir=0,gy=0,kuat=.95,tajam=4):
    return lambda s,k,t,v,z,P,no:mx_(k,hc(c),kuat*np.max([np.exp(-np.abs((t-q-mir*v-gy*no)/w)**tajam) for q in cs],0)*ss(v0-.12,v0+.12,v)*ss(v1+.12,v1-.12,v))
def grs(c,vs,w=.07,t0=.1,t1=1,gy=0,mir=0,kuat=.95):
    return lambda s,k,t,v,z,P,no:mx_(k,hc(c),kuat*np.max([np.exp(-((v-q-gy*no-mir*(t-.5))/w)**4) for q in vs],0)*ss(t0-.02,t0+.03,t)*ss(t1+.02,t1-.03,t))
def ttk(c,n=30,r=.05,t0=.1,t1=.95,v0=-.3,v1=1,sd=1,cincin=None,acak=.35,kuat=1):
    def f(s,k,t,v,z,P,no):
        rg=random.Random(sd*31+s.i);M=np.zeros(len(t));R=np.zeros(len(t))
        for j in range(n):
            a=(j*.61803+rg.uniform(-.04,.04))%1;tt=t0+(t1-t0)*(j+.5)/n;vv=v0+(v1-v0)*a;zz=1 if j%2 else -1
            q=P[np.argmin((t-tt)**2+(v-vv)**2*.3+(np.sign(z)!=zz)*9)];d=np.linalg.norm(P-q,axis=1)/(r*rg.uniform(1-acak,1+acak));M=np.maximum(M,ss(1.25,.7,d));R=np.maximum(R,np.exp(-((d-1.45)/.3)**2))
        if cincin:k=mx_(k,hc(cincin),R*(1-M)*.9)
        return mx_(k,hc(c),M*kuat)
    return f
def rapi(c,nt=16,nv=7,r=.35,t0=.1,t1=.95,v0=-.35,kuat=.95):
    # totol berjajar rapi, mengikuti badan
    def f(s,k,t,v,z,P,no):
        h=np.arcsin(np.clip(v,-1,1))/PI*2;a=(t-t0)/(t1-t0)*nt;row=np.floor(a);b=(h+1)/2*nv*2+.5*(row%2);d=np.hypot((a-row-.5),(b-np.floor(b)-.5));return mx_(k,hc(c),kuat*ss(r+.12,r-.08,d)*ss(v0-.1,v0+.1,v)*(t>t0)*(t<t1))
    return f
def lor(c,f=4,th=.12,lb=.1,o=0,v0=-1.2,kuat=.9,pj=1):
    return lambda s,k,t,v,z,P,no:mx_(k,hc(c),kuat*ss(th,th+lb,nz(P*V(1/pj,1,1),f,o+s.i*.7))*ss(v0-.1,v0+.15,v))
def jala(c,f=2.6,g=9,w=.35,v0=-1.2,kuat=.85):
    return lambda s,k,t,v,z,P,no:mx_(k,hc(c),kuat*ss(w+.25,w,np.abs(S_(nz(P,f,s.i*.7)*g)))*ss(v0-.1,v0+.15,v))
def blk(c,t0=0,t1=1,v0=-1.2,v1=1.2,h=.04,hv=.12,gy=0,kuat=1,mir=0):
    return lambda s,k,t,v,z,P,no:mx_(k,hc(c),kuat*ss(t0-h,t0+h,t+gy*no+mir*v)*ss(t1+h,t1-h,t+gy*no+mir*v)*ss(v0-hv,v0+hv,v+gy*no)*ss(v1+hv,v1-hv,v+gy*no))
def oval(c,tc,vc,rt,rv,kuat=1,mir=0,h=.25):
    return lambda s,k,t,v,z,P,no:mx_(k,hc(c),kuat*ss(1+h,1-h,np.hypot((t-tc-mir*(v-vc))/rt,(v-vc)/rv)))
def alur(k0=.25,n=34,v0=-.3,t1=.6):
    return lambda s,k,t,v,z,P,no:k*(1-k0*(S_(np.arctan2(v,np.abs(z))*n)>.2)*ss(v0,v0-.2,v)*ss(t1+.05,t1-.08,t))[:,None]
def insangh(ts=(.24,.262,.284,.306,.328),q=.0,h=.45):
    return lambda s,k,t,v,z,P,no:k*np.prod([1-.55*np.exp(-((t-g-.02*v)/.0045)**2)*ss(q-h-.1,q-h+.1,v)*ss(q+h+.1,q+h-.1,v) for g in ts],0)[:,None]
# ---- badan dasar: x 0 kepala .. 1 pangkal ekor
def pf(H,W=.6,b=1.,kep=.3,ek=.22,pu=.36,mon=.05):
    # H tinggi separuh, W lebar/tinggi, b perut/punggung, kep kebulatan kepala, ek pangkal ekor, pu letak puncak
    a=lambda q:H*q;return[(0,a(mon),a(mon)*b,a(mon)*W),(.04,a(.2+kep*.45),a(.18+kep*.4)*b,a(.2+kep*.4)*W),(.14,a(.52+kep*.5),a(.48+kep*.45)*b,a(.58+kep*.4)*W),(pu,a(1),a(1)*b,a(1)*W),(.6,a(.84),a(.84)*b,a(.8)*W),(.82,a(.42+ek*.35),a(.42+ek*.35)*b,a(.36+ek*.2)*W),(.94,a(ek),a(ek),a(ek*.75)*W),(1,a(ek*1.02),a(ek*1.02),a(ek*.45)*W)]
def hiu(H=.36,W=.85,mon=.12,kep=.35,pip=.75):
    return[(0,H*.05,H*.04,H*.06),(.006,H*mon*.62,H*mon*.45,H*mon*.8),(.014,H*mon*.95,H*mon*.68,H*mon*1.22),(.034,H*(mon+.16),H*(mon*.6+.08),H*(mon+.28)*pip),(.1,H*.62,H*.42,H*.72),(.2,H*.86,H*.74,H*W),(.38,H*1.05,H*.92,H*W*1.05),(.55,H*.86,H*.76,H*W*.86),(.74,H*.46,H*.42,H*W*.44),(.9,H*.22,H*.22,H*W*.24),(1,H*.2,H*.18,H*W*.11)]
def hiuL(i,r,A,B,H=.36,x0=1.35,x1=-1.3,pola=(),W=.95,C=None,pd=.6,pl=.62,ps=.85,ek=(1.25,.7,.62),mt=.055,mw=1,mon=.12,kep=.35,batas=(-.3,.02),dor2=.16,ins=1,gg=1,te=None,ei='#17181c',kasar=0,dt=(.38,.56),pip=.75,mu=(.075,.165),T=None,benjol=None):
    s=Ikan(i,r,A,B,C or lt(A,-.12));m0,m1=mu
    mul=lambda s,k,t,v,z,P,no:mx_(k,hc('#3a1218'),.92*ss(m0-.008,m0+.006,t)*ss(m1+.012,m1-.004,t+.05*np.abs(z)**2)*ss(-.42,-.55,v)*(mw>0))
    s.badan(T or hiu(H,W,mon,kep,pip),x0,x1,[*pola,*([insangh()] if ins else []),mul],batas=batas,insang=0,gel=.25,kilap=.22,kasar=kasar)
    up,L,f=ek;s.ekor(up,L,f,up=1,dn=.62,e=te);s.pg(*dt,pd,.55,.42,n=14,e=te,sc=.02);s.pg(.76,.84,dor2,.6,.35,n=7,sc=.02);s.pg(.77,.85,dor2*.9,.6,.35,bw=1,n=7,sc=.02);s.pg(.64,.7,.14,.7,.4,bw=1,n=7);s.sabit(.36,-.5,ps,.85,.42,.12,.55,e=te);s.mata(.115,.12,mt,.45,ei)
    if gg:
        s.gigi(m0+.004,m1-.01,-.93,-.5,9 if r<4 else 13,.05*(H/.36)*(gg),.014*gg,(.12,-1,0));s.gigi(m0+.02,m1-.004,-.98,-.55,8 if r<4 else 11,.045*(H/.36)*gg,.012*gg,(-.05,.75,0),dalam=-.005)
    for g in(-1,1):s.o.append(ball(.016,'#20242a',s.on(.035,-.55,g,.0),seg=6))
    return s
def kakap(i,r,A,B,C,pola=(),H=.46,W=.55,**q):
    k=dict(sisik=.3,ek=(.5,.4,.32),pn=.2,mata=.085,kep=.3,b=.9,x=(1.05,-.95),duri=0,dd=.42);k.update(q);s=Ikan(i,r,A,B,C);s.badan(pf(H,W,k['b'],k['kep'],k.get('pe',.24),k.get('pu',.34)),*k['x'],pola,sisik=k['sisik'],kasar=k.get('kasar',0),em=k.get('em',0),liuk=k.get('liuk'),pk=k.get('pk',.9),batas=k.get('batas',(-.45,.15)))
    s.ekor(*k['ek'],e=k.get('te'),c=k.get('ec'));s.pg(*k.get('pgr',(.24,.8)),k['pn'],.35,k.get('ppk',.3),duri=k['duri'],e=k.get('pe_'),rt=k.get('rt',.4),n=20,c=k.get('pc'));s.pg(*k.get('dpr',(.62,.82)),k['pn']*k.get('dpk',.9),.35,.35,bw=1,e=k.get('pe_'),c=k.get('pc'));s.dd(.31,-.2,k['dd'],c=k.get('dc'));s.dd(.36,-.88,k['dd']*.7,.2,c=k.get('dc'));s.mata(.135 if H>.3 else .1,.3,k['mata'],ir=k.get('ir'));s.mulut(k.get('mt',.09),-.5,.1);return s
def pelagis(i,r,A,B,C,pola=(),H=.3,W=.7,x=(1.15,-1.1),ek=(.62,.36,.72),pn=.3,sab=.6,fl=1,mt=.07,batas=(-.2,.2),pgr=(.28,.42),**q):
    s=Ikan(i,r,A,B,C);s.badan(pf(H,W,.95,q.get('kep',.25),q.get('pe',.1),.36,.04),*x,pola,batas=batas,sisik=q.get('sisik',0),gel=.45,kilap=.5)
    s.ekor(*ek,c=q.get('ec') or lt(A,-.2));s.pg(*pgr,pn,.5,.25,rt=.8,n=14,c=q.get('pc'));s.pg(.56,.64,q.get('p2',pn*.9),1.1,.6,n=9,rt=.3,c=q.get('p2c'));s.pg(.6,.68,q.get('p2',pn*.9),1.1,.6,bw=1,n=9,rt=.3,c=q.get('p2c'))
    if fl:s.finlet(c=q.get('fc'))
    s.sabit(.29,-.05,sab,.35,.18,.28,.9,c=lt(A,-.15),n=8);s.mata(.09,.22,mt);s.mulut(q.get('mt',.1),-.45,-.02);return s
def paruh(i,r,A,B,C,pola=(),H=.3,L=.95,layar=0,x=(1.05,-1.2),W=.72,pd=.55):
    s=Ikan(i,r,A,B,C);s.badan(pf(H,W,.95,.3,.13,.3),*x,pola,batas=(-.2,.15),gel=.45,kilap=.45);s.ekor(.78,.5,.74,c=lt(A,-.25))
    if layar:s.pg(.17,.74,layar,.18,.5,n=34,rt=.35,duri=0,c=C,e=lt(C,.2),sc=.09)
    else:s.pg(.18,.62,pd,.5,.12,n=24,rt=.82,c=C)
    s.pg(.64,.76,.24,.5,.4,bw=1,n=9);s.sabit(.29,-.45,.6,.5,.2,.05,.7,c=lt(A,-.1),n=9);s.mata(.12,.2,.07);s.mulut(.13,-.5,-.1);s.moncong(L,.075,up=.06,bw=.35);return s
def belut(i,r,A,B,C,pola=(),H=.2,W=.75,x=(1.35,-1.75),am=.22,fr=7.,pn=.12,pg=(.16,.985),mata=.045,kep=.5,ek=.07,**q):
    s=Ikan(i,r,A,B,C);T=q.get('T') or[(0,H*.3,H*.28,H*.3*W),(.03,H*.72,H*.62,H*.7*W),(.09,H*1.02,H*.95,H*.95*W),(.2,H*1.05,H*1.1,H*W),(.55,H*.9,H*.95,H*.85*W),(.85,H*.5,H*.5,H*.4*W),(1,H*ek*2,H*ek*2,H*ek*W)]
    a,b,c=QL[r][0],QL[r][1],0;s.badan(T,*x,pola,liuk=lambda t:(am*.35*S(t*fr*1.3+.5)*min(1,t*4),am*S(t*fr+.2)*min(1,t*5)),insang=q.get('insang',0),N=int(a*1.6),seg=b,em=q.get('em',0),kilap=.25,batas=q.get('batas',(-.6,0)),kasar=q.get('kasar',0))
    if pn:s.pg(*pg,pn,.3,.2,n=46,rt=q.get('rt',.5),e=q.get('pe_'));
    if q.get('dp',1) and pn:s.pg(.45,.985,pn*.7,.3,.2,bw=1,n=30,rt=.5,e=q.get('pe_'))
    s.mata(q.get('mt',.055),.45,mata,ir=q.get('ir'));s.mulut(q.get('ml',.11),-.35,-.05,.012);return s
def pari(i,r,A,B,C,jenis='biasa',pola=None,ek=1.6,duri=0,em=0):
    s=Ikan(i,r,A,B,C);W={'biasa':1.35,'manta':1.75,'elang':1.6,'bulat':1.0,'sebelah':.62}[jenis];nq,nu=(67,29) if r<3 else(81,37);T={'manta':.2,'elang':.24,'sebelah':.12}.get(jenis,.2)
    if jenis=='sebelah':l0=lambda q:1.05*(1-abs(q)**2.2)**.5;l1=lambda q:-.95*(1-abs(q)**1.7)**.62
    elif jenis=='manta':l0=lambda q:.62-.72*abs(q)**2.1+.1*abs(q)**.8;l1=lambda q:-.52-.0*abs(q)+.12*S(abs(q)*PI)-.28*abs(q)**3.4+.02
    elif jenis=='elang':l0=lambda q:.55-.62*abs(q)**1.7;l1=lambda q:-.6+.35*S(min(1,abs(q)*1.1)*PI)*.9-.0+.02*abs(q)-.12*abs(q)**4
    elif jenis=='bulat':l0=lambda q:.95*(1-abs(q)**2.3)**.5;l1=lambda q:-.85*(1-abs(q)**2.3)**.5
    else:l0=lambda q:.95-1.02*abs(q)**1.5;l1=lambda q:-.72+.5*abs(q)**.8
    for sd in(1,-1):
        G=[];U=[]
        for q in np.linspace(-1,1,nq):
            a,b=l0(q),min(l1(q),l0(q)-.02);R=[]
            for u in np.linspace(0,1,nu):
                th=max(0,1-abs(q)**1.2)**1.25*max(0,S(PI*min(1,u**.62)))**.75*T*(1 if sd>0 else .6);R.append((a+(b-a)*u,sd*th+(.3 if jenis in('manta','elang') else .1)*abs(q)**2.2*(W/1.4),q*W));U.append((u,q))
            G.append(R)
        u,q=np.array(U).T
        def cc(P):
            e=np.abs(q);n_=nz(P,2.2,i)
            if sd<0:return np.clip(mx(B,lt(B,-.15),e),0,1)
            k=mx(A,lt(A,-.3),np.clip(e*.8+.35*n_,0,1))
            for f in(pola or []):k=f(s,k,u,q,P,n_)
            return np.clip(k,0,1)
        m=surf(G,cc,em=em if sd>0 else 0)
        if sum(p.normal.y*p.area for p in m.data.polygons)*sd<0:m.data.flip_normals()
        s.o.append(m)
    s.H=lambda t:V(.95-1.67*t,T,0)
    if jenis!='sebelah':
        x=l1(0)+.08;s.o.append(tube([(x,.02,0),(x-ek*.3,.05,0),(x-ek*.65,.14,0),(x-ek,.08,0)],[.06,.034,.02,.005],lambda P:mx(A,C,ss(x-.2,x-ek,P[:,0])),seg=8));s.o.append(fan([(x+.02,.08,0),(x-.2,.07,0)],[(x-.2,.28,0),(x-.38,.22,0)],C,n=8,m=3))
    ir='#1a1a1e' if jenis in('manta','elang') else '#c9a04a'
    if jenis=='manta':
        for g in(-1,1):s.o+=[eye(.06,(.5,.06,g*.4),(.3,.1,g),ir),fan([(.6,.05,g*.36),(.55,-.03,g*.24)],[(1.02,-.02,g*.34),(1.0,-.12,g*.22)],A,C,n=8,m=4,wave=.01,sc=.0,nrm=(0,.3,1))]
        s.o.append(tube([(.6,-.02,z) for z in np.linspace(-.26,.26,7)],.035,lt(A,-.5),seg=6,k=1))
    elif jenis=='elang':
        s.o.append(ball((.3,.15,.2),lambda P:mx(B,A,ss(-.05,.05,P[:,1])),(.62,.07,0),seg=16));s.o.append(ball((.16,.05,.15),lt(A,.15),(.88,.03,0),seg=12))
        for g in(-1,1):s.o.append(eye(.055,(.66,.12,g*.165),(.2,.15,g),ir))
    elif jenis=='sebelah':
        s.o.append(fan([(-.92,.0,-.1),(-.96,0,0),(-.92,0,.1)],[(-1.35,.02,-.26),(-1.42,.02,0),(-1.35,.02,.26)],C,n=12,m=4,nrm=(0,1,0)))
        for g in(-1,1):s.o.append(fan([(l0(q)*.98*K(0)+(l1(q)*.98-l0(q)*.98)*u,.02,g*W*.97*q) for q,u in((.45,0),(.8,.15),(.97,.5),(.8,.88),(.4,1))],[((l0(q)+(l1(q)-l0(q))*u)*1.04,.03,g*(W*q+.17)) for q,u in((.45,0),(.8,.15),(.97,.5),(.8,.88),(.4,1))],C,n=40,m=3,nrm=(0,1,0),wave=.012,sc=.12))
        for z in(.02,.22):s.o+=[ball((.09,.07,.075),A,(.66,.1,z),seg=10),eye(.06,(.68,.15,z),(.2,1,.15),'#c9a04a')]
        s.o.append(tube([(1.02,.03,-.13),(.92,.09,-.2),(.8,.08,-.27)],[.014,.014,.005],lt(A,-.7),seg=5))
        s.o.append(fan([(.36,.1,-.1),(.26,.1,-.14)],[(.05,.17,-.2),(.12,.12,-.28)],C,n=7,m=3,nrm=(0,1,0)))
    else:
        for g in(-1,1):s.o+=[ball((.12,.085,.09),A,(.5,.15,g*.18),seg=10),eye(.055,(.53,.2,g*.2),(.35,.4,g),ir)]
    for j in range(duri):s.o.append(tube([(.1-j*.12,T*.95-.02*j,0),(.06-j*.12,T+.07-.02*j,0)],[.022,.003],lt(C,.3),seg=5,k=1))
    return s
# corak pari: f(s,k,u,q,P,n)
def ptk(c,n=30,r=.05,cincin=None,sp=.92,u0=.1,u1=.95,sd=1):
    def f(s,k,u,q,P,no):
        rg=random.Random(sd+s.i);M=np.zeros(len(u));R=np.zeros(len(u))
        for j in range(n):
            a=((j*.61803+rg.random()*.05)%1*2-1)*sp;b=u0+(u1-u0)*(j+.5)/n;p=P[np.argmin((u-b)**2+(q-a)**2)];d=np.linalg.norm(P-p,axis=1)/(r*rg.uniform(.7,1.3));M=np.maximum(M,ss(1.25,.7,d));R=np.maximum(R,np.exp(-((d-1.5)/.3)**2))
        if cincin:k=mx_(k,hc(cincin),R*(1-M)*.9)
        return mx_(k,hc(c),M)
    return f
def pbh(c):return lambda s,k,u,q,P,no:mx_(k,hc(c),.92*ss(.18,.1,np.abs(u-.2-.35*np.abs(q)**1.1))*ss(.12,.3,np.abs(q))*ss(.85,.6,np.abs(q)))
def plr(c,f=4,th=.1):return lambda s,k,u,q,P,no:mx_(k,hc(c),.8*ss(th,th+.12,nz(P,f,s.i)))
def cumi(i,r,A,B,C,L=1.,sir=.5,tn=1.3,em=0,titik=0,rad=.32):
    s=Ikan(i,r,A,B,C);x1=-.15;W=rad;n=24 if r<3 else 36;N=6 if r<3 else 10;tot=lambda P:lt(A,-.35) if 0 else None
    def c(P):k=mx(B,A,ss(-.5*W,.35*W,P[:,1]));n_=nz(P,9,i);return np.clip(mx_(k,lt(A,-.45),ss(.12,.25,n_)*.75),0,1)
    s.o.append(tf(lathe([(.015,1.25*L),(.25*W,1.12*L),(.72*W,.75*L),(W,.3*L),(W*1.03,.0),(W*.86,x1)],lambda P:c(P[:,[1,0,2]]),seg=n,k=N//2),rot=(0,0,-PI/2)))
    for g in(-1,1):s.o.append(fan([(1.2*L,0,g*.02),(.85*L,0,g*.12),(.5*L,0,g*W*.75)],[(1.12*L,.02,g*sir*.6),(.8*L,.04,g*(sir+.12)),(.4*L,.0,g*sir*.75)],A,C,n=14,m=5,nrm=(0,1,0)))
    s.o.append(ball((.26,W*.78,W*.85),c,(x1-.12,0,0),seg=16))
    for g in(-1,1):s.o.append(eye(.12*W/.32,(x1-.12,.03,g*W*.72),(.1,.05,g),'#d8c27a'))
    for j in range(8):
        q=j/8*2*PI+.2;l=.75*tn*(.85+.2*(j%2));p=[V(x1-.28-l*u,S(q)*(.6*W+.12*u)+.06*S(u*6+j),K(q)*(.6*W+.12*u)+.05*K(u*5+j)) for u in np.linspace(0,1,7)];s.o.append(tube(p,[.07,.062,.052,.042,.03,.018,.004],lambda P:mx(A,B,ss(-.4,-1.4,P[:,0])*.4),seg=7,k=2))
    for g in(-1,1):
        p=[V(x1-.3-1.35*tn*u,-.05+.1*S(u*5),g*(.1+.16*S(u*4))) for u in np.linspace(0,1,8)];s.o.append(tube(p,[.03,.026,.024,.022,.022,.05,.055,.006],lt(A,.15),seg=6,k=2))
        if r>1:
            for m in range(8):s.o.append(ball(.016,lt(B,.3),p[5]+(p[7]-p[5])*m/8+V(0,-.045,0),seg=6))
    for j in range(titik):a=j*2.4;y=.1+1.0*((j*.618)%1)*L;w=W*np.interp(y,[0,.3,.75,1.12],[1.03,1,.72,.25]);s.o.append(ball(.02,'#7fe9ff',(y,w*S(a),w*K(a)),seg=6,em=1))
    s.H=lambda t:V(1-t,W,0);return s
def gurita(i,r,A,B,C,pola=(),telinga=0,selaput=0,L=1.15,cincin=None,em=0):
    s=Ikan(i,r,A,B,C)
    def c(P):
        k=mx(B,A,ss(-.35,.2,P[:,1]));n_=nz(P,5,i);k=mx_(k,lt(A,-.35),ss(.05,.25,n_)*.7);k=mx_(k,lt(A,.3),ss(.15,.35,-n_)*.5)
        if cincin:
            for j in range(26):
                y=1-2*(j+.5)/26;q=j*2.4;d=np.linalg.norm(P/np.linalg.norm(P,axis=1)[:,None]-V(math.sqrt(1-y*y)*K(q),y,math.sqrt(1-y*y)*S(q)),axis=1);k=mx_(k,hx(cincin),np.exp(-((d-.17)/.06)**2)*.95);k=mx_(k,hx('#171326'),ss(.11,.05,d)*.6)
        return np.clip(k,0,1)
    o=ball((.52,.4,.42),c,(.55,.12,0),seg=64 if cincin else 34);s.o+=[o,ball((.32,.27,.3),c,(.03,.03,0),seg=20)]
    for g in(-1,1):s.o+=[ball((.12,.12,.09),A,(.08,.2,g*.2),seg=10),eye(.075,(.08,.24,g*.245),(.1,.25,g),'#e0b53a')]
    if telinga:
        for g in(-1,1):s.o.append(fan([(.75,.3,g*.3),(.5,.36,g*.33)],[(.85,.62,g*.75),(.42,.7,g*.82),(.3,.5,g*.6)],A,C,n=12,m=5,nrm=(.3,.6,g),wave=.03))
    ar=[]
    for j in range(8):
        q=j/8*2*PI+.39;l=L*(.9+.18*(j%3));p=[V(-.1-l*u*(1-.25*u),S(q)*(.18+.42*S(u*2.2))+.1*S(u*8+j*2)*u,K(q)*(.18+.5*S(u*2.2))+.1*K(u*8+j*2)*u) for u in np.linspace(0,1,9)];ar.append(p);dk=hx(cincin) if cincin else None
        s.o.append(tube(p,[.1,.092,.08,.068,.055,.042,.03,.018,.005],(lambda P,l=l:mx_(mx(A,B,ss(0,-1.2,P[:,0])*.3),dk,.9*(S_(P[:,0]*24)>.62))) if cincin else(lambda P:mx(A,B,ss(0,-1.3,P[:,0])*.35)),seg=8,k=2))
        for m in range(9):u=.12+.08*m;z=p[0]*0;x=[np.interp(u,np.linspace(0,1,9),[w[k] for w in p]) for k in range(3)];s.o.append(ball(.026*(1-u*.7),lt(B,.35),V(*x)-V(0,S(q),K(q))*(.075*(1-u*.6)),seg=5))
    if selaput:
        for j in range(8):a,b=ar[j],ar[(j+1)%8];m=5;G=[[a[k]*(1-w)+b[k]*w-V(0,(a[k][1]+b[k][1])*.5,(a[k][2]+b[k][2])*.5)*.35*S(w*PI)*(k/5) for w in np.linspace(0,1,5)] for k in range(m+1)];s.o.append(surf(G,lambda P:mx(lt(A,-.1),C,ss(-.1,-.8,P[:,0])),closed=False))
    s.H=lambda t:V(.5,.5,0);return s
def kudalaut(i,r,A,B,C,duri=0):
    s=Ikan(i,r,A,B,C);P0=[(.3,1.12),(.12,1.2),(-.02,1.08),(-.06,.86),(.04,.6),(.12,.32),(.08,.02),(-.06,-.26),(-.16,-.52),(-.14,-.8),(.0,-1.),(.2,-1.02),(.28,-.88),(.2,-.76),(.1,-.82)];R0=[.1,.15,.15,.12,.17,.24,.25,.18,.11,.085,.07,.058,.046,.034,.012]
    A_=cat(np.c_[np.array(P0),np.zeros(15),np.array(R0)],5);r_=A_[:,3]*(1+.09*np.array([1 if j%2 else -1 for j in range(len(A_))]));s.o.append(tube(A_[:,:3],r_,lambda P:np.clip(mx_(mx(A,B,ss(.02,.3,P[:,0]-.0)*ss(-.5,-.1,P[:,1])),lt(A,-.4),.6*ss(.1,.25,nz(P,6,i))),0,1),seg=16,k=1))
    s.o.append(tube([(.25,1.13,0),(.45,1.07,0),(.68,1.0,0),(.74,.985,0)],[.095,.055,.048,.06],A,seg=10,k=3))
    for g in(-1,1):s.o+=[eye(.055,(.2,1.18,g*.1),(.2,.1,g),'#d9a33a'),fan([(.02,1.02,g*.13),(.0,.9,g*.11)],[(-.16,1.1,g*.22),(-.2,.92,g*.24)],C,n=8,m=3,nrm=(0,0,1))]
    s.o.append(fan([(-.12,.42,0),(-.14,.2,0),(-.16,.0,0)],[(-.42,.5,0),(-.48,.22,0),(-.38,-.02,0)],C,lt(C,.4),n=18,m=4))
    for j in range(5):a=j*1.257;s.o.append(tube([(.1,1.3,0),(.1+.09*K(a),1.45,.09*S(a))],[.035,.006],C,seg=6,k=1))
    for j in range(3,len(A_)-14,5):
        p=A_[j,:3];d=A_[j+1,:3]-A_[j-1,:3];d/=np.linalg.norm(d);n=V(-d[1],d[0],0);n=n if n[0]<0 else -n;R=A_[j,3]
        for w in((n,0),(-n,0),(n*.4,1),(n*.4,-1)):u=w[0]+V(0,0,w[1]);u/=np.linalg.norm(u);h=.05+.11*duri;s.o.append(tube([p+u*R*.9,p+u*(R+h)],[.03,.004],lt(C,.2),seg=5,k=1))
    s.H=lambda t:V(.1,1.3,0);return s
def nautilus(i,r,A,B,C):
    s=Ikan(i,r,A,B,C);n=46;q=np.linspace(0,2*PI*1.72,n);R=.075*np.exp(.17*q*1.0);w=R*.62;P=np.c_[R*np.cos(q+.9)*1.0,R*np.sin(q+.9)*1.0,np.zeros(n)]
    sc=.95/np.abs(P).max();P*=sc;w=w*sc
    def c(X):an=np.arctan2(X[:,1],X[:,0]);d=np.linalg.norm(X[:,:2],axis=1);k=mx(B,lt(B,.3),ss(-.3,.6,X[:,1]));return mx_(k,hx(A),.95*ss(.1,.45,S_(an*11+d*7)+.5*nz(X,5,i))*ss(-.35,.1,X[:,1]+.3*nz(X,2,i)))
    s.o.append(tube(P,w*1.05,c,seg=26,k=2,flat=1,up=(0,0,1)));e=P[-1];d=P[-1]-P[-3];d/=np.linalg.norm(d);R1=w[-1]
    s.o.append(ball((R1*.8,R1*.8,R1*.8),C,e+d*.03,seg=14))
    for g in(-1,1):s.o.append(eye(.085,e+d*.05+V(0,.02,g*R1*.72),(.2,0,g),'#c9a04a'))
    for j in range(22):a=j*2.4;v=R1*.62*math.sqrt((j+.5)/22);n1=V(-d[1],d[0],0);b=e+d*R1*.6+n1*v*S(a)+V(0,0,v*K(a));l=.3+.12*(j%4);s.o.append(tube([b,b+d*l*.5+n1*.05*S(a),b+d*l+n1*.16*S(a)+V(0,0,.12*K(a))],[.032,.024,.005],lt(C,.15*(j%2)),seg=5,k=2))
    s.H=lambda t:V(0,.9,0);return s
def paus(i,r,A,B,T,x=(1.45,-1.45),pola=(),fl=(1.05,.55),dor=(.62,.72,.18),sir=(.32,-.5,.6,.24),mata=(.17,-.12,.05),C=None,mul=(.2,-.3,-.2),ben=0,batas=(-.35,-.05),liuk=None,pk=.92,**q):
    s=Ikan(i,r,A,B,C or A);s.badan(T,*x,pola,batas=batas,insang=0,gel=.2,kilap=.22,liuk=liuk,pk=pk,benjol=q.get('benjol'));s.fluk(*fl,c=q.get('fc') or lt(A,-.08),e=q.get('fe'));
    if dor:s.pg(*dor[:3],.7 if len(dor)<4 else dor[3],.5,n=12,c=lt(A,-.08),sc=0)
    t,v,L,w=sir;s.sabit(t,v,L,.95,w,.1,q.get('back',.55),c=q.get('sc_') or lt(A,-.05),e=q.get('se'),ben=ben,n=18);s.mata(*mata,.4,'#241a14')
    if mul:s.mulut(*mul,.016)
    return s
