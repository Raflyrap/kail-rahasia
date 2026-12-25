# hitung awan volumetrik jadi panorama. python3 awan.py jenis lebar
# R = cahaya matahari yang nembus, G = terang dari langit, B = kejernihan (1 dekat, 0 jauh ketutup kabut), A = tebal awan
import sys,numpy as np
from numba import njit,prange
from PIL import Image
rs=np.random.RandomState(7);PM=rs.permutation(256).astype(np.int64);PM=np.r_[PM,PM,PM];GR=rs.normal(size=(256,3));GR/=np.linalg.norm(GR,axis=1)[:,None];RN=rs.rand(256,3)
@njit(fastmath=True)
def per(x,y,z):
    X=int(np.floor(x));Y=int(np.floor(y));Z=int(np.floor(z));x-=X;y-=Y;z-=Z;u=x*x*x*(x*(x*6-15)+10);v=y*y*y*(y*(y*6-15)+10);w=z*z*z*(z*(z*6-15)+10);r=0.
    for i in range(2):
        for j in range(2):
            for k in range(2):
                g=GR[PM[PM[PM[(X+i)&255]+((Y+j)&255)]+((Z+k)&255)]];r+=(u if i else 1-u)*(v if j else 1-v)*(w if k else 1-w)*(g[0]*(x-i)+g[1]*(y-j)+g[2]*(z-k))
    return r*1.5
@njit(fastmath=True)
def wor(x,y,z):
    X=int(np.floor(x));Y=int(np.floor(y));Z=int(np.floor(z));m=9.
    for i in range(-1,2):
        for j in range(-1,2):
            for k in range(-1,2):
                q=RN[PM[PM[PM[(X+i)&255]+((Y+j)&255)]+((Z+k)&255)]];a=X+i+q[0]-x;b=Y+j+q[1]-y;c=Z+k+q[2]-z;d=a*a+b*b+c*c
                if d<m:m=d
    return min(1.,np.sqrt(m))
@njit(fastmath=True)
def fbm(x,y,z,o):
    r=0.;a=.5
    for i in range(o):r+=a*per(x,y,z);x=x*2.03+7.1;y=y*2.03+3.7;z=z*2.03+9.2;a*=.5
    return r
@njit(fastmath=True)
def ss(a,b,x):
    t=min(1.,max(0.,(x-a)/(b-a)));return t*t*(3-2*t)
# satu lapis: base, tebal, skala gumpal, ambang, lembut, billow, rapat, skala rincian, seed, jenis
@njit(fastmath=True)
def rapat(x,y,z,L,hi):
    D=0.
    for q in L:
        h=(y-q[0])/q[1]
        if h<=0 or h>=1:continue
        s=q[2];o=q[8];k=int(q[9])
        if k==1: # sirus: serat tipis ketarik angin
            wx=x*.9+z*.45;wz=z*.9-x*.45;f=fbm(wx*s*.22+o,y*.3,wz*s+fbm(x*.1,o,z*.1,2)*2.5,5 if hi else 3)+.55*fbm(x*s*.12,o+4,z*s*.12,2);D+=q[6]*max(0.,f-q[3])*S1(h);continue
        n=fbm(x*s,o,z*s,3)+.75*fbm(x*s*.23+o,o,z*s*.23,2);m=ss(q[3],q[3]+q[4],n)
        if m<=.01:continue
        if k==2: # hamparan mendung: dasar bergelombang
            b=fbm(x*s*2.2,o+9,z*s*2.2,5);bot=.32+.42*b-.15*(1-wor(x*s*4.5,y*.8,z*s*4.5))-.07*(1-wor(x*s*11,y*1.6,z*s*11));f=ss(bot-.07,bot+.12,h)*(.35+.65*m);
            if hi:f-=(1-m*.6)*.35*wor(x*q[7],y*q[7],z*q[7])
            D+=q[6]*max(0.,f);continue
        f=m**.6-h*1.04
        if f<-.02:continue
        d=q[7];w=1-(.40*wor(x*d*.5+1,y*d*.5,z*d*.5)+.31*wor(x*d,y*d,z*d)+.18*wor(x*d*2.1+3,y*d*2.1,z*d*2.1)+(.11*wor(x*d*4.3,y*d*4.3+5,z*d*4.3) if hi else .055));e=q[5]*(.55+.6*min(1.,h*2.2))
        f=f-e*(1-w)*1.25+e*.30
        D+=q[6]*max(0.,min(1.,f*4.5))*ss(0.,.07,h)
    return D
@njit(fastmath=True)
def S1(h):return np.sin(h*np.pi)
@njit(parallel=True,fastmath=True)
def pano(W,H,L,sun,y0,y1,far,sig,NS,HZ,R2):
    O=np.zeros((H,W,4))
    for j in prange(H):
        v=1-(j+.5)/H;el=np.pi/2*v**1.7;se=np.sin(el);ce=np.cos(el)
        for i in range(W):
            az=2*np.pi*(i+.5)/W;dx=np.sin(az)*ce;dz=np.cos(az)*ce
            # bumi agak melengkung: tinggi = t*se + (t*ce)^2/R2
            A=ce*ce/R2;t0=(-se+np.sqrt(se*se+4*A*y0))/(2*A) if A>1e-7 else y0/se;t1=(-se+np.sqrt(se*se+4*A*y1))/(2*A) if A>1e-7 else y1/se
            t1=min(t1,far)
            if t0>=t1:continue
            n=NS;Tr=1.;r=g=b=0.;js=np.random.random();u=js/n
            # langkah makin panjang di kejauhan
            q=(t1/t0)
            tp=t0
            for s in range(n):
                f=(s+js)/n;t=t0*q**f if q<40 else t0+(t1-t0)*f;st=t*np.log(q)/n if q<40 else (t1-t0)/n
                x=dx*t;z=dz*t;y=t*se+(t*ce)**2/R2;d=rapat(x,y,z,L,True)
                if d<=.002:continue
                # bayangan ke arah matahari
                od=0.;a=.05
                for k in range(6):
                    od+=rapat(x+sun[0]*a,y+sun[1]*a,z+sun[2]*a,L,False)*a*.62;a*=1.75
                od*=sig
                li=.62*np.exp(-od)+.28*np.exp(-od*.28)+.10*np.exp(-od*.07);pw=1-.55*np.exp(-d*sig*.25)
                hg=(y-y0)/(y1-y0);ab=.25+.75*np.exp(-od*.16)*(.5+.5*min(1.,hg*2.2));cl=np.exp(-t/HZ)
                a=1-np.exp(-d*sig*st);w=Tr*a;r+=w*li*pw;g+=w*ab;b+=w*cl;Tr*=1-a
                if Tr<.01:break
            A_=1-Tr
            if A_>1e-4:O[j,i,0]=r/A_;O[j,i,1]=g/A_;O[j,i,2]=b/A_;O[j,i,3]=min(1.,A_*1.01)
    return O
# base, tebal, skala, ambang, lembut, billow, rapat, rincian, seed, jenis
J=dict(
 cerah=([[1.0,2.6,.26,.09,.42,.62,1.,1.5,3.3,0],[7.5,.7,.35,.10,.5,0,.10,0,21.,1]],(-.49,.62,.38),70,9.,26.),
 kabut=([[.9,1.0,.34,-.10,.6,.55,.8,1.9,8.1,0],[3.2,.7,.42,.02,.5,.7,.35,2.2,14.7,0]],(-.49,.62,.38),50,6.,13.),
 senja=([[1.1,2.1,.22,.08,.42,.62,1.,1.6,31.3,0],[4.2,.55,.55,-.02,.45,.8,.45,2.4,17.2,0],[7.5,.7,.3,.02,.5,0,.13,0,5.,1]],(-.62,.26,.48),75,8.,30.),
 malam=([[1.2,1.7,.24,.12,.42,.6,.8,1.6,47.3,0],[6.5,.8,.3,.04,.5,0,.12,0,71.,1]],(-.49,.62,.38),70,7.,30.),
 hujan=([[.8,2.2,.16,-.65,.9,.6,.55,1.3,11.2,2],[.55,.6,.4,.05,.5,.7,.5,2.2,51.2,0]],(-.49,.7,.38),45,2.4,15.),
 badai=([[.7,3.2,.13,-.7,1.,.7,.7,1.1,61.7,2],[.45,.9,.3,-.02,.5,.75,.8,1.8,83.2,0]],(-.49,.7,.38),45,3.2,17.))
if __name__=='__main__':
    k=sys.argv[1];W=int(sys.argv[2]);H=W//8;L,s,far,sig,hz=J[k];L=np.array(L,float);s=np.array(s,float);s/=np.linalg.norm(s);ov=2 if W<=2048 else 1
    y0=L[:,0].min();y1=(L[:,0]+L[:,1]).max();import time;t=time.time()
    O=pano(W,H,L,s,y0,y1,float(far),sig,int(sys.argv[3]) if len(sys.argv)>3 else 90,hz,2600.)
    # rentangkan terang-gelapnya biar gumpalannya kebaca
    al=O[...,3]>.3;lo,hi_={'hujan':(.05,.95),'badai':(.02,.98)}.get(k,(.0,1.))
    for c in(0,1):
        p,q=np.percentile(O[...,c][al],(1,99.3));O[...,c]=np.clip((O[...,c]-p)/(q-p),0,1)*(hi_-lo)+lo
    a=(O*255).clip(0,255).astype(np.uint8)
    # isi warna di tempat kosong biar pinggirannya nggak gelap waktu dikompres
    from scipy import ndimage as N
    w=O[...,3:]+1e-4;f=np.stack([N.gaussian_filter(O[...,c]*w[...,0],6,mode=['nearest','wrap'])/N.gaussian_filter(w[...,0],6,mode=['nearest','wrap']) for c in range(3)],2);m=np.clip(O[...,3:]*6,0,1);O[...,:3]=O[...,:3]*m+f*(1-m)
    np.save(f'/tmp/claude-0/s/133060213620/scratchpad/aw_{k}.npy',(O*255).clip(0,255).astype(np.uint8));print(k,O.shape,'%.0f dtk'%(time.time()-t),'tutupan %.2f'%O[H//4:,:,3].mean(),'R',O[...,0].max().round(2),'rata RGB',[(O[...,c]*O[...,3]).sum()/O[...,3].sum() for c in range(3)])
    if W>=2048:Image.fromarray((O*255).clip(0,255).astype(np.uint8),'RGBA').save(f'/home/user/mancing/langit/{k}.webp',quality=int(sys.argv[4]) if len(sys.argv)>4 else 62,alpha_quality=70,method=6,exact=True)
