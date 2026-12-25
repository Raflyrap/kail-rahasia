import kepala as _kp
NHK=_kp.NA*_kp.NS
# sepuluh gaya rambut, dibuat per kunci rambut langsung di atas bentuk kepala
import numpy as np,pickle
from scipy.spatial import cKDTree
from manusia import T,ID,DB as DB_,MO as MO_,emit
R_=pickle.load(open(T+'/rect.pkl','rb'));OR=pickle.load(open(T+'/out/orang.pkl','rb'));MF=pickle.load(open(T+'/morph.pk','rb'));AN=pickle.load(open(T+'/out/anim.pkl','rb'))
rad=np.radians;nm=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9);ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
def spl(K,n):
    K=np.array(K,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(K,axis=0),axis=1)**.5+1e-6)];from scipy.interpolate import PchipInterpolator,CubicSpline
    return (CubicSpline(d,K,bc_type='natural') if len(K)>2 else (lambda t:K[0]+(K[-1]-K[0])*(t/d[-1])[:,None]))(np.linspace(0,d[-1],n))
class Rb:
    def __init__(s,g,seed):
        s.g=g;s.r=np.random.RandomState(seed);v=OR['kpl'+g][0];s.hv=v[:,:3].astype(float);s.hn=v[:,3:6].astype(float);s.hf=OR['kpl'+g][1];k=AN['k'][g];s.ey=k['eye'][1];s.H=k['H'];s.zc=float((s.hv[:,2][s.hv[:,1]>s.ey].min()+s.hv[:,2][s.hv[:,1]>s.ey].max())/2);s.O=np.array([0,s.ey,s.zc]);s.z=1.82;s.nz=lambda q:(q-s.O)/s.z+[0,s.ey,.075];s.dn=lambda q:(q-[0,s.ey,.075])*s.z+s.O;s.hv0=s.hv;s.hv=s.nz(s.hv);s.C=np.array([0,s.ey+.03,.075])
        q=s.hv-[0,s.ey,.075];s.tl=np.arange(len(q))>=NHK;ok=~s.tl&(q[:,1]>-.2);d=s.hv[ok]-s.C;s.rr=np.linalg.norm(d,axis=1);s.tr=cKDTree(d/s.rr[:,None])
        d=s.hv[q[:,1]>-.2]-s.C;s.rr2=np.linalg.norm(d,axis=1);s.tr2=cKDTree(d/s.rr2[:,None])
        s.kn=(([b for b in AN['b'+g] if b[0]=='head'][0][3])-s.ey)/s.z+s.ey
        s.bj=[]
        for i in range(5):
            w=OR[f'bj{i}{g}'][0];b=(w[:,3+3:6+3].sum(1)>=0);q_=s.nz(w[:,:3].astype(float));s.bj.append((cKDTree(q_),q_,w[:,3:6].astype(float)))
        s.Y=[];s.P=[];s.N=[];s.F=[];s.U=[];s.K=[];s.n=0;s.hang=[];s.gl=0;s.gf=4.
    def R(s,D):
        d,i=s.tr.query(D,k=10);w=np.exp(-(d/.12)**2)+1e-9;return (s.rr[i]*w).sum(-1)/w.sum(-1)
    def R2(s,D):
        d,i=s.tr2.query(D,k=3);return s.rr2[i].max(-1)
    def D(s,ph,el):a,e=rad(ph),rad(el);return np.array([np.sin(a)*np.cos(e),np.sin(e),np.cos(a)*np.cos(e)])
    def pt(s,ph,el,l=0.):d=s.D(ph,el);return s.C+d*(s.R(d)+l*.74)
    def add(s,P,N,U,F,col,ay=0.):s.Y.append(np.broadcast_to(np.asarray(ay,float),(len(P),)));s.P.append(P);s.N.append(N);s.U.append(U);s.F.append(F+s.n);s.K.append(np.broadcast_to(np.asarray(col,float),(len(P),)));s.n+=len(P)
    # satu kunci rambut lewat titik-titik K; w lebar, b cembung
    def kunci(s,K,w,b=.25,n=9,m=5,min_=.006,wave=0,wf=3,wp=0,tip=.12,col=1.,v0=0.,v1=1.,ear=False,w0=.55,free=False,axis=None,tw=0,push=True,ay=1.,tumpul=False,anak=3,gl=None):
        gl=s.gl if gl is None else gl
        if gl and not wave and not tumpul and col>=.5:n=max(n,min(25,int(np.linalg.norm(np.diff(np.array(K,float),axis=0),axis=1).sum()*s.gf*8)+2))
        P=spl(K,n)
        if gl or wave:                                              # titiknya dibagi rata, biar lekukannya mulus
            Q=spl(K,160);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))];P=np.stack([np.interp(np.linspace(0,l[-1],n),l,Q[:,i]) for i in range(3)],1)
        t=np.linspace(0,1,n);polos=col<.5
        if polos or tumpul:c=4;anak=0
        else:c=s.r.randint(2);tip=.34;m=3;b=b*.30;w=w*1.12
        if n>8 and not tumpul:v1=max(v1,.97)
        ax=s.C if axis is None else axis
        d=P-s.C;L=np.linalg.norm(d,axis=1);D=d/L[:,None]
        if not free:
            m_=(s.R2(D) if ear else s.R(D))+min_;up=ss(-.75,-.45,D[:,1]);L2=np.where(L<m_,L+(m_-L)*up,L);P=s.C+D*L2[:,None]
        Tn=nm(np.gradient(P,axis=0));o=P-ax;o[:,1]*=np.clip(ss(-.02,.12,P[:,1]-s.C[1]),.0,1);O=nm(o-(o*Tn).sum(1)[:,None]*Tn);S=nm(np.cross(Tn,O))
        if tw:c_,s_=np.cos(tw*t)[:,None],np.sin(tw*t)[:,None];O,S=O*c_+S*s_,S*c_-O*s_
        if wave:
            e=ss(.25,.6,t)*wave;P=P+S*(np.sin(t*wf*6.283+wp)*e)[:,None]+O*(np.cos(t*wf*6.283+wp)*e*.7)[:,None]
        elif gl and not polos and not tumpul:
            # gelombang halus: fasanya ikut tinggi dan arah, jadi helai yang sebelahan meliuk bareng
            q=P-s.C;a=np.arctan2(q[:,0],q[:,2]);r=np.hypot(q[:,0],q[:,2]);f=6.283*s.gf*P[:,1]+1.3*np.sin(2*a+.6)+.8*np.sin(3*a)+s.r.uniform(-.35,.35);e=gl*ss(.18,.62,t)*ss(.02,.10,r)*s.r.uniform(.8,1.2)
            P=P+np.c_[np.cos(a),a*0,-np.sin(a)]*(np.sin(f)*e)[:,None]+np.c_[np.sin(a),a*0,np.cos(a)]*((1+np.cos(f+.5))*e*.55)[:,None]
            Tn=nm(np.gradient(P,axis=0));O=nm(O-(O*Tn).sum(1)[:,None]*Tn);S=nm(np.cross(Tn,O))
        W=w*(w0+(1-w0)*ss(0,.3,t))*(1-(1-tip)*ss(.40,1.,t)**1.6)
        x=np.linspace(-1,1,m);G=P[:,None]+S[:,None]*(x[None,:]*W[:,None]*.5)[...,None]+O[:,None]*((1-x**2)[None]*W[:,None]*b-W[:,None]*b*.35)[...,None]
        an=x*(1.05 if tumpul or polos else .30);Nn=nm(O[:,None]*np.cos(an)[None,:,None]+S[:,None]*np.sin(an)[None,:,None]);G=G.reshape(-1,3)
        if push:
            for tr,q,qn in s.bj:                                # satu baris digeser bareng, biar nggak sobek
                _,i=tr.query(G);dd=((G-q[i])*qn[i]).sum(1);k_=np.where(dd<.014,np.clip(.014-dd,0,.1),0)*(1-ss(s.kn-.05,s.kn+.03,G[:,1]));o=(qn[i]*k_[:,None]).reshape(n,m,3);b=np.linalg.norm(o,axis=2).argmax(1);o=o[np.arange(n),b];
                for _ in range(3):o1=np.r_[o[:1],o,o[-1:]];av=(o1[:-2]+o1[2:]+2*o)/4;o=np.where(np.linalg.norm(av,axis=1,keepdims=True)>np.linalg.norm(o,axis=1,keepdims=True),av,.5*(av+o))
                G=(G.reshape(n,m,3)+o[:,None]).reshape(-1,3)
        u=np.tile((c+.5+x*.47)/5,n);v=np.repeat(v0+(v1-v0)*t,m);F=np.array([[a*m+i,a*m+i+1,(a+1)*m+i+1,(a+1)*m+i] for a in range(n-1) for i in range(m-1)])
        s.add(G,Nn.reshape(-1,3),np.c_[u,1-v],F,col*(s.r.uniform(.86,1.1) if tumpul else s.r.uniform(.95,1.06)),np.repeat(np.clip(np.linalg.norm(np.diff(P,axis=0),axis=1).sum()*.62*ay,.0,.34)*t**1.7,m))
        # helai tipis di atas kartu utama: posisi, panjang, dan arahnya beda-beda
        le=np.linalg.norm(np.diff(P,axis=0),axis=1).sum()
        for i in range(anak):
            q0,q1=s.r.uniform(-.55,.55),s.r.uniform(-.75,.75);w2=w*s.r.uniform(.38,.62);W2=w2*(w0+(1-w0)*ss(0,.3,t))*(1-.5*ss(.4,1,t));up=s.r.uniform(.0015,.004)+(.0012*i);cut=s.r.uniform(.90,1.05)
            C_=P+S*((q0+(q1-q0)*t)*W*.5)[:,None]+O*(up*ss(0,.25,t)*(1-.5*t))[:,None]
            if cut>1:C_=C_+Tn*((cut-1)*le*t**3)[:,None]
            x=np.array([-1.,1.]);G2=(C_[:,None]+S[:,None]*(x[None,:]*W2[:,None]*.5)[...,None]).reshape(-1,3);N2=nm(O[:,None]*np.cos(x*.2)[None,:,None]+S[:,None]*np.sin(x*.2)[None,:,None]).reshape(-1,3)
            if push:
                for tr,q,qn in s.bj:
                    _,j=tr.query(G2);dd=((G2-q[j])*qn[j]).sum(1);k_=np.where(dd<.018,np.clip(.018-dd,0,.1),0)*(1-ss(s.kn-.05,s.kn+.03,G2[:,1]));G2=G2+np.repeat((qn[j]*k_[:,None]).reshape(n,2,3).mean(1),2,0)
            c=2+s.r.randint(2);u=np.tile((c+.5+x*.47)/5,n);v=np.repeat(v0+(min(v1,.99)-v0)*t*min(cut,1.),2);F=np.array([[a*2,a*2+1,a*2+3,a*2+2] for a in range(n-1)])
            s.add(G2,N2,np.c_[u,1-v],F,col*s.r.uniform(.92,1.16),np.repeat(np.clip(le*.62*ay,.0,.34)*t**1.7,2))
        return P
    # rambut tipis di kulit kepala; garis batas menurut arah (0 depan, 180 belakang)
    def kulit(s,garis,lift=.006,fade=.05,col=1.,padat=1):
        q=s.hv-[0,s.ey,.075];ph=np.degrees(np.abs(np.arctan2(q[:,0],q[:,2])));h=q[:,1]-np.interp(ph,*zip(*garis));vv=h/np.interp(ph,[45,72],[min(fade,.03),fade])
        ok=~s.tl;f=s.hf.astype(int);k=(vv[f].max(1)>0)&ok[f].all(1);f=f[k];uq,inv=np.unique(f,return_inverse=True);f=inv.reshape(-1,3)
        P=s.hv[uq]+s.hn[uq]*(lift*ss(-.2,1,vv[uq]))[:,None]+s.hn[uq]*.0015;U=np.c_[ph[uq]/180*.98+.01,np.where(vv[uq]<1,np.clip(vv[uq],0,1)*.25,.25+.73*np.clip(h[uq]/.36,0,1))+.01];s.cap=(P,s.hn[uq],U,f,col)
    def simpan(s,nama):
        P=np.concatenate(s.P);N=np.concatenate(s.N);U=np.concatenate(s.U);F=np.concatenate(s.F);K=np.concatenate(s.K);Y=np.concatenate(s.Y)
        U[:,1]=np.clip(U[:,1],.002,.998);x,y,w,h=R_['helai'];xc,yc,wc,hc=R_['cepak'];uv=np.c_[x+U[:,0]*w,y+(1-U[:,1])*h];Pc,Nc,Uc,fc,cc=s.cap;uc=np.c_[xc+Uc[:,0]*wc,yc+(1-Uc[:,1])*hc]
        f=np.r_[fc,np.r_[F[:,[0,1,2]],F[:,[0,2,3]]]+len(Pc)];P=np.r_[Pc,P];N=np.r_[Nc,N];uv=np.r_[uc,uv];K=np.r_[np.full(len(Pc),cc),K];Y=np.r_[np.zeros(len(Pc)),Y]
        # yang di bawah (dekat kulit) lebih gelap, biar ada kedalaman
        d=P-s.C;L=np.linalg.norm(d,axis=1);dep=L-s.R(d/L[:,None]);K=K*np.where(P[:,1]>s.ey-.1,.74+.26*ss(.002,.030,dep),1.)
        a=ss(s.kn+.02,s.kn-.16,P[:,1]) if 0 else 1-ss(s.kn-.16,s.kn+.02,P[:,1]);W=np.zeros((len(P),21));W[:,ID['head']]=1-a*.8;W[:,ID['chest']]=a*.8
        k=np.argsort(-W,axis=1)[:,:4];ww=np.take_along_axis(W,k,1)
        uq,fi=np.unique(f.ravel(),return_index=True);od=uq[np.argsort(fi)];rm=np.zeros(len(P),int);rm[od]=np.arange(len(od));f=rm[f];P,N,K,k,ww,uv,Y=(q[od] for q in(P,N,K,k,ww,uv,Y))
        OR[nama]=[np.hstack([s.dn(P),N,np.repeat(K[:,None],3,1),np.c_[Y,Y*0],k,ww,uv]).astype(np.float32),f.astype(np.uint32)]
        t=cKDTree(s.hv);d,i=t.query(P,k=6);w=1/(d+.004);w/=w.sum(1,keepdims=True);w*=np.exp(-(d[:,:1]/.12)**2);MF[nama]=(MF['kpl'+s.g][:,i]*w[None,...,None]).sum(2)
        print(nama,len(P),len(f))
exec(open('gaya.py').read())
AN['mk']=list(MF);pickle.dump(OR,open(T+'/out/orang.pkl','wb'));pickle.dump(MF,open(T+'/morph.pk','wb'));pickle.dump(AN,open(T+'/out/anim.pkl','wb'))
