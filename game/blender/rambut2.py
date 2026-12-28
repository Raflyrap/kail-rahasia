"""Dua rambut cewe tambahan: rb5f kuncir ombak, rb6f kepang pita. Bentuknya lembaran dan gulungan padat, bukan kartu helai.
Kepala diambil balik dari ../models.b64, hasilnya ditaruh lagi ke situ.
Versi iritnya juga dibikin di sini (lod.b64), mengikuti jalur helai. Kalau lod.cjs dijalanin, jalanin ini lagi sesudahnya.
python3 rambut2.py [cepat]   (cepat = tanpa pemampatan lama, buat coba-coba)"""
import os,sys,json,hashlib
A=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[A,os.path.join(A,'..')];os.chdir(A)
import numpy as np,padat,gzip
from scipy.spatial import cKDTree
import kepala as _kp
if 'cepat' in sys.argv:padat.mampat=lambda b:gzip.compress(b,6)
F_=os.path.join(A,'..','models.b64');H,D_=padat.buka(F_);M=padat.urai2(H,D_) if H.get('v')==2 else padat.urai(H,D_)
BN=[b[0] for b in H['a']['bf']];ID={n:i for i,n in enumerate(BN)};R_=H['a']['rc'];AN=H['a'];NHK=_kp.NA*_kp.NS
def mesh(k):
    (a,f,sc,c,sk),s=M[k];u=lambda b,n,m:np.frombuffer(b,np.uint8).reshape(n,m).astype(np.int64)
    q=u(s['p'],6,a);v=q[:3]|q[3:]<<8;v=(v>>1)^-(v&1);v=(np.cumsum(v,1)+32768)%65536-32768;P=(v/32000*sc+np.array(c)[:,None]).T;N=np.frombuffer(s['n'],np.int8).reshape(3,a).T/127
    e=u(s['i'],2,3*f);e=e[0]|e[1]<<8;I=np.zeros(3*f,int);h=0
    for i in range(3*f):
        I[i]=h-e[i];h=max(h,I[i]+1)
    return np.c_[P,N],I.reshape(-1,3)
OR={k:mesh(k) for k in['kplf']+[f'bj{i}f' for i in range(5)]}
MF={'kplf':np.frombuffer(M['kplf'][1]['m'],np.int8).reshape(12,-1,3)*H['mo']['kplf']/127}
# kelas Rb dipakai bareng sama sepuluh gaya yang lama
t=open('rambut.py').read();exec(t[t.index('rad='):t.index("exec(open('gaya.py')")].replace('W=np.zeros((len(P),21))','W=np.zeros((len(P),len(ID)))'))
GC=[(0,.115),(25,.11),(45,.085),(62,.06),(72,.0),(82,-.03),(95,.012),(115,-.01),(135,-.06),(155,-.1),(180,-.11)]
PUTIH=(434/2048,4272/4352);MERAH=(.93,.17,.10);SALJU=(1.,1.,1.);PI2=2*np.pi
AY=43/127;lentur=lambda f:AY*np.maximum(0,f)**(1/.7)# kelenturan supaya letaknya di untai pas f (0-1)
class R2(Rb):
    def __init__(s,seed):super().__init__('f',seed);s.G=[]
    # P titik, N arah, U gambar (u 0-1 satu kolom helai, v akar-ujung), F segi empat, K terang, Y lentur, W ikut kepala penuh, C warna tetap
    def taruh(s,P,N,U,F,K,Y,kaku=False,C=None,L=None,g=0):
        n=len(P);b=lambda q,m=None:np.broadcast_to(np.asarray(q,float),(n,) if m is None else (n,m)).copy()
        s.G.append((P,N,b(U,2),F,b(K),b(Y),b(1. if kaku else 0.),b(-1. if C is None else C,3),F if L is None else L,b(np.asarray(g))))
    def kisi(s,G,luar,U,K,Y,tutup=False,irit=None,**k):# G (n,m,3)
        n,m=G.shape[:2]
        a=np.gradient(G,axis=0);b=np.gradient(G,axis=1)
        if tutup:g=np.concatenate([G[:,-2:-1],G,G[:,1:2]],1);b=(g[:,2:]-g[:,:-2])/2
        N=np.cross(a,b);l=np.linalg.norm(N,axis=-1);N=np.where((l<np.median(l)*.02)[...,None],nm(np.broadcast_to(np.asarray(luar,float),N.shape)),nm(N))# ujung yang gepeng: ikut arah keluar
        N*=np.where((N*luar).sum(-1,keepdims=True)<0,-1,1)
        F=np.array([[i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j] for i in range(n-1) for j in range(m-1)]);fn=np.cross(G.reshape(-1,3)[F[:,1]]-G.reshape(-1,3)[F[:,0]],G.reshape(-1,3)[F[:,3]]-G.reshape(-1,3)[F[:,0]])
        bl=(fn*N.reshape(-1,3)[F[:,0]]).sum(1).sum()<0
        if bl:F=F[:,::-1]
        r=lambda n,L:sorted({x for x in L if x<n}|{0,n-1});ri,rj=(r(n,range(0,n,2)),r(m,range(0,m,2))) if irit is None else(r(n,irit[0]),r(m,irit[1]))
        L=np.array([[a*m+c,a*m+d,b*m+d,b*m+c] for a,b in zip(ri,ri[1:]) for c,d in zip(rj,rj[1:])]);L=L[:,::-1] if bl else L
        s.taruh(G.reshape(-1,3),N.reshape(-1,3),U.reshape(-1,2),F,np.broadcast_to(K,(n,m)).ravel(),np.broadcast_to(Y,(n,m)).ravel(),L=L,**k)
    # gulungan pipih lewat titik K. w lebar, d tebal (fungsi 0-1), o arah tebalnya, geser = pindah ke samping sepanjang jalan
    def gulung(s,K,w,d,o,n=26,m=10,ay=AY,ay0=0.,geser=0.,alur=.05,na=5,kol=0,v=(.04,.40),t0=0.,t1=1.,terang=1.,fase=0.,ph=1.7,datar=None,**k):
        Q=spl(K,240);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))];l/=l[-1];tt=np.linspace(t0,t1,n);Pt=lambda x:np.stack([np.interp(x,l,Q[:,i]) for i in range(3)],-1)
        P=Pt(tt);T=nm(np.gradient(P,axis=0));ox=o(P) if callable(o) else np.broadcast_to(np.array(o,float),P.shape);O=nm(ox-(ox*T).sum(1)[:,None]*T);S=nm(np.cross(T,O));t=np.linspace(0,1,n)
        # lebarnya condong ke arah datar, biar lekukan dalam nggak patah
        if datar is not None:h=np.array(datar,float);h=h*np.sign((S[n//2]*h).sum() or 1);S=nm(S*(1-ss(.10,.30,tt))[:,None]+(S*.30+h*.70)*ss(.10,.30,tt)[:,None]);O=nm(np.cross(S,T));O*=np.sign((O*ox).sum(1))[:,None]
        W=np.array([w(x) for x in t]);Dp=np.array([d(x) for x in t]);gs=np.array([geser(x) for x in t]) if callable(geser) else np.full(n,geser);P=P+S*gs[:,None]
        a=np.linspace(0,PI2,m+1);al=1+alur*np.cos(na*a[None]+fase+2*t[:,None]);G=P[:,None]+(S[:,None]*(np.cos(a)[None]*W[:,None]/2)[...,None]+O[:,None]*(np.sin(a)[None]*Dp[:,None]/2)[...,None])*al[...,None]
        x=np.abs(a/np.pi-1);U=np.stack([np.broadcast_to((kol+.14+.72*x)/5,(n,m+1)),np.repeat((v[0]+(v[1]-v[0])*t)[:,None],m+1,1)],-1)
        s.kisi(G,G-P[:,None]+1e-6*O[:,None],U,terang*(.93+.09*(al-1)/max(alur,1e-3)),(ay0+(ay-ay0)*tt**ph)[:,None],tutup=True,**k);return P,S,O
    # belahan kepala: helai jalan dari titik awal(s) ke titik ikat, ngikutin bentuk kepala
    def tudung(s,awal,ikat,turun,naik,sg,n=46,m=22,klp=9,v=(.03,.40),alur=.0045,awal_t=.10):
        G=np.zeros((n,m,3));K=np.zeros((n,m));U=np.zeros((n,m,2));L=np.zeros((n,m,3));b=s.D(*ikat)
        for i,q in enumerate(np.linspace(0,1,n)):
            a=awal(q);w=np.arccos(np.clip(a@b,-1,1))
            for j,t in enumerate(np.linspace(0,1,m)**1.15):
                d=(np.sin((1-t)*w)*a+np.sin(t*w)*b)/np.sin(w);d=nm(d+turun(q,t));r=max(s.R(d),float(s.R2(d))) if True else 0
                gl=np.cos(q*klp*PI2);g2=np.cos(q*klp*2.7*PI2+1.);buk=np.sin(np.pi*min(1,t*1.02))**.6
                h=naik(q,t)*(.25+.75*ss(0,awal_t,t))+alur*(gl*.7+g2*.3)*buk*ss(0,.25,t)
                h=max(h,.007);G[i,j]=s.C+d*(r+h);L[i,j]=d;K[i,j]=(.80+.20*ss(0,.12,t))*(1+.06*gl*buk)*(1-.16*ss(.80,1,t));x=abs((q*klp*.5)%1*2-1);U[i,j]=[(.14+.72*x)/5,v[0]+(v[1]-v[0])*t]
        # jari-jarinya dihaluskan biar kuping nggak bikin benjol tajam
        r=np.linalg.norm(G-s.C,axis=2)
        for _ in range(3):p=np.pad(r,1,mode='edge');r=np.maximum(r,.5*r+.125*(p[2:,1:-1]+p[:-2,1:-1]+p[1:-1,2:]+p[1:-1,:-2]))
        G=s.C+L*r[...,None];G[:,0,0]-=.004;G[...,0]*=sg;L=L*[sg,1,1];g=(n-1)//klp;s.kisi(G,L,U,K,0.,irit=([a+b for a in range(0,n,g) for b in(0,g//2)],[0,2,5,9,13,17,19]+list(range(20,m,3))));return G
    def simpan(s,nama):
        P,N,U,F,K,Y,Kk,Cw,Lr,Gg=zip(*s.G);of=np.cumsum([0]+[len(p) for p in P[:-1]]);F,Lr=(np.concatenate([f+o for f,o in zip(q,of)]) for q in(F,Lr));P,N,U,K,Y,Kk,Cw,Gg=map(np.concatenate,(P,N,U,K,Y,Kk,Cw,Gg));tt=Cw[:,0]>=0
        x,y,w,h=R_['helai'];xc,yc,wc,hc=R_['cepak'];uv=np.c_[x+U[:,0]*w,y+U[:,1]*h];uv[tt]=PUTIH;Pc,Nc,Uc,fc,cc=s.cap;uc=np.c_[xc+Uc[:,0]*wc,yc+(1-Uc[:,1])*hc];nc=len(Pc)
        f=np.r_[fc,np.r_[F[:,[0,1,2]],F[:,[0,2,3]]]+nc];P=np.r_[Pc,P];N=np.r_[Nc,N];uv=np.r_[uc,uv];Y=np.r_[np.zeros(nc),Y];Kk=np.r_[np.zeros(nc),Kk];tt=np.r_[np.zeros(nc,bool),tt];Gg=np.r_[np.zeros(nc),Gg];C=np.r_[np.full((nc,3),cc*.8),np.where(Cw>=0,Cw*K[:,None],K[:,None]*.92)]
        assert all(np.isfinite(q).all() for q in(P,N,uv,C,Y)) and np.linalg.norm(N,axis=1).min()>.5
        ar=np.linalg.norm(np.cross(P[f[:,1]]-P[f[:,0]],P[f[:,2]]-P[f[:,0]]),axis=1);f=f[ar>1e-9];lr=np.r_[fc,np.r_[Lr[:,[0,1,2]],Lr[:,[0,2,3]]]+nc]
        a=(1-ss(s.kn-.16,s.kn+.02,P[:,1]))*(1-Kk);W=np.zeros((len(P),len(ID)));W[:,ID['head']]=1-a*.8;W[:,ID['chest']]=a*.8
        kk=np.argsort(-W,axis=1,kind='stable')[:,:4];ww=np.take_along_axis(W,kk,1);uq,fi=np.unique(f.ravel(),return_index=True);od=uq[np.argsort(fi)];rm=np.zeros(len(P),int);rm[od]=np.arange(len(od));hd=np.zeros(len(P),bool);hd[od]=1;lr=lr[hd[lr].all(1)];LODB[nama]=rm[lr].ravel();f=rm[f];P,N,C,kk,ww,uv,Y,tt,Gg=(q[od] for q in(P,N,C,kk,ww,uv,Y,tt,Gg))
        t=cKDTree(s.hv);d,i=t.query(P,k=6);w=1/(d+.004);w/=w.sum(1,keepdims=True);w*=np.exp(-(d[:,:1]/.12)**2);mf=(MF['kplf'][:,i]*w[None,...,None]).sum(2)
        # dibungkus seperti pack.py. fx.y = kelompok gerak (rambut.js), +64 = warnanya tetap, nggak ikut warna rambut (rakit.js)
        X=s.dn(P);lo,hi=X.min(0),X.max(0);c=(lo+hi)/2;sc=float((hi-lo).max()/2);q=np.round((X-c)/sc*32000).astype(int);zz=lambda q:(lambda e:((e<<1)^(e>>63))&65535)((np.diff(q,axis=0,prepend=0)+32768)%65536-32768)
        B=lambda a:a.astype(np.uint8).tobytes();z=zz(q);fl=f.ravel();hw=np.maximum.accumulate(np.r_[-1,fl])[:-1]+1;e=hw-fl;zu=zz(np.round(uv*65535).astype(int));wq=np.round(ww*255).astype(int);wq[:,0]+=255-wq.sum(1)
        ms=float(np.abs(mf).max());H['mo'][nama]=round(ms,6);M[nama]=([len(X),len(f),round(sc,5),[round(float(v),5) for v in c],2],{'p':B(z.T&255)+B(z.T>>8),'n':np.round(N*127).astype(np.int8).T.tobytes(),'c':B(np.round(C*255).clip(0,255).T),'x':B(np.round(np.c_[Y*127,tt*64+Gg]).T),'i':B(e&255)+B(e>>8),'j':B(kk),'w':B(wq),'u':B(zu.T&255)+B(zu.T>>8),'m':np.round(mf/ms*127).astype(np.int8).tobytes()})
        print(nama,len(X),'titik',len(f),'segitiga, irit',len(lr),'tinggi',round(float(lo[1]),2),round(float(hi[1]),2))
LODB={}
# ---------- bentuk
def lancip(w,a=.72,awal=.55,p=.85):return lambda t:w*(awal+(1-awal)*float(ss(0,.22,t)))*max(0,1-max(0,(t-a)/(1-a))**1.5)**p
exec(open('gaya2.py').read())
for i,f in((5,kuncirOmbak),(6,kepangPita)):s=R2(60+i);f(s);s.simpan(f'rb{i}f')
# urutan paket: rambut baru di belakang rambut lama
K=[k for k in M if k not in('rb5f','rb6f')];j=K.index('rb4f')+1;K[j:j]=['rb5f','rb6f'];M={k:M[k] for k in K};mo={k:H['mo'][k] for k in K if k in H['mo']};H['a']['mk']=list(mo)
s=padat.rakit(M,{'a':H['a'],'mo':mo});open(F_,'w').write(s);print('paket',len(s)*3//4096,'KB')
# lod.b64: selisih antar indeks, dua bagian bita (lihat loadLod di models.js)
FL=os.path.join(A,'..','lod.b64');import base64;d=gzip.decompress(base64.b64decode(open(FL).read()));n=int.from_bytes(d[:4],'little');HL=json.loads(d[4:4+n]);d=d[4+n:];n=len(d)//2;O={k:(d[a:a+c],d[n+a:n+a+c]) for k,(a,c) in HL.items() if k not in LODB};Z={}
for k,v in O.items():
    Z[k]=v
    if k=='rb4f':
        for q,i in LODB.items():e=np.diff(i.astype(int),prepend=0);e=np.where(e<0,-e*2-1,e*2);Z[q]=((e&255).astype(np.uint8).tobytes(),(e>>8).astype(np.uint8).tobytes())
HL={};n=0
for k,v in Z.items():HL[k]=[n,len(v[0])];n+=len(v[0])
h=json.dumps(HL,separators=(',',':')).encode();open(FL,'w').write(base64.b64encode(gzip.compress(len(h).to_bytes(4,'little')+h+b''.join(v[0] for v in Z.values())+b''.join(v[1] for v in Z.values()),9)).decode())
