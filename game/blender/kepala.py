# kepala anime: dibentuk dari garis profil sendiri, mata / alis / mulut digambar dan ditempel mengikuti lengkung muka
import numpy as np
from scipy.interpolate import CubicSpline,PchipInterpolator,LinearNDInterpolator
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,float)-a)/(b-a),0,1));nm=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9)
# (jari-jari, tinggi dari mata) dari ubun-ubun sampai bawah dagu
PF={0:[(0,.222),(.085,.206),(.143,.150),(.164,.070),(.166,.0),(.165,-.048),(.160,-.088),(.137,-.126),(.095,-.142),(.040,-.135)],
 30:[(0,.222),(.085,.207),(.142,.152),(.163,.070),(.165,.0),(.164,-.048),(.152,-.088),(.119,-.122),(.082,-.137),(.036,-.133)],
 60:[(0,.222),(.082,.208),(.137,.155),(.158,.070),(.162,.0),(.160,-.050),(.141,-.090),(.102,-.120),(.070,-.135),(.036,-.133)],
 90:[(0,.222),(.080,.208),(.135,.155),(.157,.070),(.160,.0),(.154,-.052),(.130,-.092),(.092,-.121),(.066,-.137),(.036,-.137)],
 135:[(0,.222),(.085,.207),(.145,.150),(.168,.065),(.168,-.01),(.153,-.064),(.120,-.106),(.088,-.137),(.068,-.160),(.040,-.175)],
 180:[(0,.222),(.088,.206),(.152,.146),(.176,.060),(.175,-.016),(.157,-.074),(.120,-.120),(.088,-.155),(.070,-.182),(.045,-.195)]}
NA,NS=60,42
class Kepala:
    def __init__(s,g,o,z=1.):
        s.g=g;s.o=np.array(o,float);s.z=z;u=np.linspace(0,2*np.pi,NA,endpoint=False);s.a=u-.52*np.sin(u);s.t=np.linspace(0,1,NS)
        s.F=np.array([[j*NA+i,j*NA+(i+1)%NA,(j+1)*NA+(i+1)%NA,(j+1)*NA+i] for j in range(NS-1) for i in range(NA)])[:,::-1]
    # wj: 0 oval 1 bulat 2 kotak 3 lancip 4 panjang
    def muka(s,wj=0):
        m=s.g=='m';A=[0,30,60,90,135,180];Q=np.array([PF[k] for k in A]);R,Y=Q[...,0].copy(),Q[...,1].copy()
        if m:R[1:4,6:8]*=[1.02,1.04];R[:,2:4]*=1.01
        if wj==1:R[1:4,4:9]*=[1.02,1.07,1.1,1.08,1.04];Y[:4,6:9]*=.95
        if wj==2:R[1:4,5:9]*=[1.02,1.1,1.2,1.1];Y[1:4,6:8]*=1.03
        if wj==3:R[1:4,5:8]*=[.95,.88,.84];Y[0,7:9]*=1.04
        if wj==4:Y[:,5:9]*=[1.06,1.09,1.12,1.11];R[1:4,3:6]*=.975
        A2=np.radians([-180,-135,-90,-60,-30,0,30,60,90,135,180]);ix=[5,4,3,2,1,0,1,2,3,4,5];a=(s.a+np.pi)%(2*np.pi)-np.pi
        tk=np.linspace(0,1,10);r=PchipInterpolator(tk,R,axis=1)(s.t)*.6+CubicSpline(tk,R,axis=1)(s.t)*.4;y=PchipInterpolator(tk,Y,axis=1)(s.t)*.6+CubicSpline(tk,Y,axis=1)(s.t)*.4
        r=CubicSpline(A2,r[ix],axis=0,bc_type='periodic')(a);y=CubicSpline(A2,y[ix],axis=0,bc_type='periodic')(a);r[:,0]=0
        P=np.stack([np.sin(s.a)[:,None]*r,y,np.cos(s.a)[:,None]*r],-1).transpose(1,0,2).reshape(-1,3);f=P[:,2]>.05
        # hidung mungil, bibir, lekuk mata
        yn=-.050;dx,dy=P[:,0],P[:,1]-yn;P[:,2]+=f*(.0085*np.exp(-(dx/.0105)**2-(np.where(dy>0,dy/.018,dy/.009))**2)+.002*np.exp(-(dx/.022)**2-((P[:,1]+.085)/.013)**2)-.0055*np.exp(-((np.abs(dx)-.066)/.040)**2-((P[:,1]-.002)/.034)**2))
        s.f=f;s.wj=wj;s.L=P;s.S=LinearNDInterpolator(P[f][:,:2],P[f][:,2]);return P
    def dunia(s,P):return P*s.z+s.o
    # tempelan: kisi (n x m) di sekitar pusat, u,v -1..1
    def tempel(s,cx,cy,w,h,n=9,m=7,off=.004,fn=None,mir=1):
        u,v=np.meshgrid(np.linspace(-1,1,n),np.linspace(1,-1,m));x=u*w/2;y=v*h/2
        if fn:x,y=fn(x*mir,y);x=x*mir
        X=cx+x;Y=cy+y;Z=s.S(X,Y);bad=np.isnan(Z);Z[bad]=.05;return np.stack([X,Y,Z+off],-1).reshape(-1,3)
    @staticmethod
    def kisi(n=9,m=7):return np.array([[j*n+i,(j+1)*n+i,(j+1)*n+i+1,j*n+i+1] for j in range(m-1) for i in range(n-1)])
    def telinga(s):
        V=[];F=[];n=14
        for q in(1,-1):
            b=len(V);c=np.array([q*.150,-.024,-.004]);out=nm(np.array([q*.82,0,-.42]));fw=nm(np.array([q*.42,.06,.82]));up=np.cross(fw,out)*q;up=np.array([0,1,-.12])
            for r,d in((.0,.009),(.42,.009),(.66,.010),(.82,.0145),(.95,.012),(1.02,.004),(.85,-.012)):
                for i in range(n):a=i/n*2*np.pi;sh=1-.22*(np.sin(a)<0)*abs(np.sin(a));V.append(c+fw*np.cos(a)*.021*r*sh+up*np.sin(a)*.040*r+out*(d+.012*(1-np.cos(a))*.5*(r>.3)))
            for j in range(6):
                for i in range(n):f=[b+j*n+i,b+j*n+(i+1)%n,b+(j+1)*n+(i+1)%n,b+(j+1)*n+i];F.append(f if q>0 else f[::-1])
        return np.array(V),np.array(F)
MT={0:lambda x,y:(x,y),1:lambda x,y:(x,y*.88-x*.22-.002),2:lambda x,y:(x*1.03,y*.86+x*.2),3:lambda x,y:(x*1.04,y*.68-.002),4:lambda x,y:(x*1.1,y*1.13)}
def ML(k):return {0:lambda x,y:(x,y),1:lambda x,y:(x*1.12,y+7.5*x*x-.002),2:lambda x,y:(x*1.05,y*1.55),3:lambda x,y:(x*.82,y*.7),4:lambda x,y:(x*1.42,y*1.1)}[k]
# ---------- gambar
def aa(d,w):return np.clip(d/w+.5,0,1)
hx=lambda c:np.array([int(c[j:j+2],16) for j in(1,3,5)])/255
IR=[('#24110f','#7a4636','#c48d74'),('#0d090c','#4a3a40','#8d7680'),('#0a2c1c','#3f9a62','#9fe0a4'),('#0d1f4e','#3f8fe0','#a4dcff'),('#260f52','#8e5be0','#dcb4ff')]
def mata(i,g,S=256):
    Z=3;n=S*Z;kode=lambda v:np.array([v,v*.22,v*.22]);D,M,L=kode(.17),kode(.5),kode(.86);LA=hx('#161418');out=[]
    for q in(1,-1):                 # kiri gambar = mata yang luarnya di kanan
        x,y=np.meshgrid((np.arange(n)+.5)/n*2-1,(np.arange(n)+.5)/n*2-1);u=x*q;px=2/n*Z
        f=g=='f';ua=np.clip((u+.74)/1.46,0,1)
        # kelopak atas dan bawah (y ke bawah)
        up=-(.56 if f else .50)*np.sin(np.pi*ua**.86)**.62+.10*(1-ua)-.05*ua;lo=(.70 if f else .66)*np.sin(np.pi*ua**1.08)**.72*(.97)-.02+.10*(1-ua)*0;ins=(u>-.74)&(u<.72)
        ey=np.where(ins,np.minimum(y-up,lo-y),-1);a=aa(ey,px*1.2);C=np.zeros((n,n,3))+np.array([1.,1,1]);C*=(1-.26*np.exp(-np.clip(y-up,0,9)/.13))[...,None]
        # iris
        cx,cy,rx,ry=.0,.06,.50,.66;uu=(u-cx)/rx;v=(y-cy)/ry;d=np.hypot(uu,v);t=np.clip((v+.62)/1.5,1e-6,1)[...,None];ir=np.where(t<.5,D+(M-D)*(t*2)**1.2,M+(L-M)*((t-.5)*2)**1.3)
        an=np.arctan2(v,uu);ir=ir*(1+.09*np.sin(an*26)*np.clip((d-.42)/.3,0,1)*(v>-.2))[...,None];rg=np.clip((d-.84)/.14,0,1)[...,None];ir=ir*(1-rg)+D*.8*rg
        k=aa(1-d,px*2.4)[...,None];C=C*(1-k)+ir*k;p=aa(1-np.hypot(uu/.40,(v+.04)/.44),.06)[...,None];C=C*(1-p)+D*.45*p
        sh=np.exp(-np.clip(y-up-.02,0,9)/.16)*.55;C*=(1-sh*(d<1))[...,None]
        xx=(x-0)/rx                 # kilau: sisi yang sama di dua mata
        for hx_,hy,rx_,ry_,o in((-.36,-.36,.25,.21,1.),(.36,.42,.13,.115,.95),(-.02,.66,.34,.10,.28)):p=(aa(1-np.hypot((xx-hx_)/rx_,(v-hy)/ry_),.09)*o)[...,None];C=C*(1-p)+p
        # bulu mata atas: tebal ke luar, ada sayap
        th=(.075+.125*ua**1.4)*(1 if f else .82);ub=np.clip((u+.80)/1.6,0,1);uw=np.clip((u-.52)/.42,0,1);mid=up-.02-uw*.02
        band=np.minimum(y-(up-th),(up+.035)-y);band=np.where((u>-.77)&(u<.74),band,-1);l=aa(band,px*1.4)
        def bilah(x0,y0,x1,y1,w,bend=0):
            dx,dy=x1-x0,y1-y0;L_=np.hypot(dx,dy);s_=((u-x0)*dx+(y-y0)*dy)/L_/L_;e=((u-x0)*-dy+(y-y0)*dx)/L_+bend*s_*(1-s_);return aa(np.where((s_>0)&(s_<1),w*np.clip(1-s_,0,1)**.8-np.abs(e),-1),px*1.4)
        yo=up[0,int(((.66*q)+1)/2*n)]
        l=np.maximum(l,bilah(.50,-.28,.97,-.36 if f else -.24,.12 if f else .09,-.25))
        if f:l=np.maximum(l,bilah(.56,-.2,.93,-.08,.075,-.2));l=np.maximum(l,bilah(.30,-.54,.62,-.84,.055,-.25));l=np.maximum(l,bilah(-.02,-.62,.16,-.88,.04,-.2))
        # garis bawah luar, lipatan kelopak
        lb=.03-np.abs(y-lo-.004);lb=np.where((u>(-.05 if f else .1))&(u<.70),lb,-1);l=np.maximum(l,aa(lb,px*1.4))
        C=C*(1-l[...,None])+LA*l[...,None];a=np.maximum(a,l)
        cr=up-th-.10-.02*ua;lc=aa(np.where((u>-.55)&(u<.62),.022-np.abs(y-cr),-1),px*1.4)*(1 if f else .9);ks=lc*(1-a);C=C*(1-ks[...,None])+hx('#a08d92')*ks[...,None];a=np.maximum(a,lc)
        out.append(np.dstack([C,a]).reshape(S,Z,S,Z,4).mean((1,3)))
    A=np.concatenate(out,1);a=A[...,3:];A[...,:3]=np.where(a>.02,A[...,:3],LA);return np.clip(A,0,1)
def alis(i,W=128,H=64):
    Z=4;x,y=np.meshgrid((np.arange(W*Z)+.5)/W/Z*2-1,(np.arange(H*Z)+.5)/H/Z*2-1);t=np.clip((x+.9)/1.8,0,1);ar,th,tl=[(.42,.20,.0),(.34,.17,-.1),(.40,.12,.0),(.36,.30,-.05),(.85,.18,.1)][i]
    c=.35-ar*np.sin(np.pi*t**.8)*1.1+tl*(t-.5);w=th*np.clip(t/.14,0,1)**.6*np.clip((1-t)/.75,0,1)**.7;a=aa(np.where((x>-.9)&(x<.9),w-np.abs(y-c),-1),.03);a=a.reshape(H,Z,W,Z).mean((1,3));return np.dstack([a*0+.62]*3+[a])
def mulut(W=160,H=80):
    Z=4;x,y=np.meshgrid((np.arange(W*Z)+.5)/W/Z*2-1,(np.arange(H*Z)+.5)/H/Z*2-1);c=.10-.42*x*x;w=.105*(1-np.abs(x)**2.2).clip(0)**.6;a=aa(np.where(np.abs(x)<.92,w-np.abs(y-c+.12),-1),.03);C=np.zeros(x.shape+(3,))+hx('#8e3f3c')
    b=aa(np.where(np.abs(x)<.36,.05-np.abs(y-.52+.5*x*x),-1),.03);C=np.where((b>a)[...,None],hx('#e39a90'),C);A=np.dstack([C,np.maximum(a,b)]);return A.reshape(H,Z,W,Z,4).mean((1,3))
def buka(W=96,H=96):
    Z=3;x,y=np.meshgrid((np.arange(W*Z)+.5)/W/Z*2-1,(np.arange(H*Z)+.5)/H/Z*2-1);top=-.62-.10*x*x+.12*np.abs(x);bot=-.62+1.42*(1-np.abs(x/.86)**2.3).clip(0)**.62;d=np.minimum(y-top,bot-y);a=aa(np.where(np.abs(x)<.86,d,-1),.03);C=np.zeros(x.shape+(3,))+hx('#7a2630');C=np.where((y<top+.30)[...,None],1.,C);C=np.where((((x/.55)**2+((y-.72)/.55)**2)<1)[...,None],hx('#e8737c'),C);C=np.where((d<.07)[...,None],hx('#5a1c22'),C);return np.dstack([C,a]).reshape(H,Z,W,Z,4).mean((1,3))
def kulitmuka(K0,S=512):
    # u: arah (0,5 = depan), v: tinggi dari ubun-ubun. pipi merona, bayangan tipis di bawah hidung dan bibir
    x=np.linspace(-1,1,S)[None,:]*np.pi;y=.24-np.linspace(0,1,S)[:,None]*.48;X=np.sin(x)*.155*np.where(np.abs(x)<1.5,1,9);C=np.zeros((S,S,3))+K0;b=lambda cx,cy,rx,ry:np.exp(-((np.abs(X)-cx)/rx)**2-((y-cy)/ry)**2)[...,None]
    C=C*(1-b(.094,-.054,.026,.015)*np.array([.02,.20,.18]));C=C*(1-b(0,-.058,.008,.0035)*np.array([.06,.16,.16]));C=C*(1-b(0,-.099,.013,.003)*np.array([.05,.13,.12]));C=C*(1-b(0,-.056,.004,.006)*np.array([-.04,-.02,-.02]))
    return np.dstack([np.clip(C,0,1),np.ones((S,S))])
