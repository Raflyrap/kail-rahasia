import numpy as np
# tekstur rambut: 4 kolom kartu helai (2 rapat, 2 jarang) + 1 kolom tali gimbal. Tiap helai digambar satu-satu, ujungnya beda panjang
PI2=2*np.pi
def helai(W=1280,H=1024):
    r=np.random.RandomState(11);cw=W//5;L=np.full((H,W),.45);A=np.zeros((H,W));v=np.linspace(0,1,H)[:,None];X=(np.arange(cw)[None,:]+.5)/cw
    for k in range(4):
        rapat=k<2;l=np.full((H,cw),.42);a=np.zeros((H,cw));nc=5 if rapat else 3;pc=(np.arange(nc)+.5)/nc+r.uniform(-.04,.04,nc)
        for i in range(120 if rapat else 26):
            c0=r.uniform(.05,.95);g=np.argmin(abs(pc-c0));c1=pc[g]*.8+.1+(c0-pc[g])*r.uniform(.15,.75);tepi=abs(c0-.5)*2
            e=r.uniform(.80,1.) if r.rand()<.6 else r.uniform(.6,.92);e-=.14*tepi*r.rand();b=r.uniform(-.018,.018);hw=r.uniform(.010,.019) if rapat else r.uniform(.009,.015)
            xc=c0+(c1-c0)*np.clip(v,0,1)**2.2+b*np.sin(v*r.uniform(3,7)+r.rand()*6);w=hw*np.clip((e-v)/.30,0,1)**.7;w=np.maximum(w,1e-5)
            d=np.abs(X-xc)/w;m=np.clip((1-d)*w*cw+.5,0,1)*(v<e)*(v>r.uniform(0,.035));t=np.clip(r.normal(.53,.12),.28,.82)*(1-.30*np.minimum(d,1)**2)
            l=l*(1-m)+t*m;a=np.maximum(a,m)
        if rapat:a=np.maximum(a,(np.abs(X-.5)<.45*(1-np.clip((v-.42)/.45,0,1)**1.3))*(v>.02)*1.)
        l*=.80+.20*np.clip(v/.14,0,1);L[:,k*cw:(k+1)*cw]=l;A[:,k*cw:(k+1)*cw]=a
    # tali gimbal: helai melilit miring
    l=np.full((H,cw),.4)
    for i in range(3):
        ph=(X*1.0+v*17*(1 if i<2 else -1)+i*.31+.03*np.sin(v*40))*PI2;l+=.075*np.sin(ph)+.045*np.sin(ph*5+3*np.sin(v*25))
    l+=.10*(r.rand(H,cw)-.5);L[:,4*cw:]=l;A[:,4*cw:]=np.abs(X-.5)<.5*(1-.55*np.clip((v-.88)/.12,0,1)*(.5+.5*np.sin(X*70)))
    L=np.clip(L*1.12,0,1);return np.dstack([L,L,L,A])
# rambut cepak: bawah = garis batas berupa ujung rambut lancip, atas = guratan rambut pendek
def cepak(W=1024,H=256):
    r=np.random.RandomState(4);v=1-np.linspace(0,1,H)[:,None];x=np.arange(W)[None,:]/W;n=170;k=np.floor(x*n).astype(int);h=r.uniform(.05,.20,n+1)[k];tr=1-np.abs((x*n)%1-.5)*2
    a=(v>.01+h*(1-tr)**.8*.9)*1.;l=np.full((H,W),.49)
    for _ in range(5200):
        x0=r.randint(W);y0=r.randint(-20,H);p=r.randint(14,34);w=r.choice([1,2]);d=r.normal(0,.085);yy=np.arange(max(0,y0),min(H,y0+p))
        if len(yy):
            f=np.sin(np.pi*(yy-y0+.5)/p)
            for j in range(w):l[yy,(x0+j+((yy-y0)*.08).astype(int))%W]+=d*f
    l=np.clip(l,.14,.8);return np.dstack([l,l,l,a])
