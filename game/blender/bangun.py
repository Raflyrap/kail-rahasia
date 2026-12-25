from manusia import *
for g in 'mf':TL['kulit'+g]=[lambda g=g:kulit(g,0),470,470]
from teksrambut import helai,cepak
TL['helai']=[helai,1280,1024];TL['cepak']=[cepak,1024,256]
import kepala as kp
for i in range(5):
    for g in 'mf' if i==0 else '':TL[f'mata{i}{g}']=[lambda i=i,g=g:kp.mata(i,g),512,256]
    TL[f'alis{i}']=[lambda i=i:kp.alis(i),128,64]
import motif as mo
for n in('pantaim','pantaif','celpanm','celpanf'):TL[n]=[lambda:np.ones((8,8,4)),640 if n[0]=='p' else 400,640 if n[0]=='p' else 400]
TL['sarung']=[mo.sarung,768,384];TL['kamboja']=[mo.kamboja,128,128]
TL['mulut']=[kp.mulut,160,80];TL['buka']=[kp.buka,96,96];TL['mukaan']=[lambda:kp.kulitmuka(KD),512,512]
TL['putih']=[lambda:np.ones((8,8,4)),16,16]
def kain():
    r=np.random.RandomState(3);y,x=np.mgrid[:256,:256];v=.86+.05*np.sin(x*PI/2+(y//2)*PI)+.05*r.rand(256,256)+.03*np.sin(y*PI/1.5);return np.dstack([np.clip(v,0,1)]*3+[np.ones((256,256))])
TL['kain']=[kain,256,256]
C=lambda n,k='diffuse':A+f'clothes/{n}/{n}_{k}.png'
TL['kaos']=[lambda:polos(tint(C('male_casualsuit06')),[(.17,.09,.345,.19),(.4,.08,.7,.26)],.04),560,560];TL['garis']=[lambda:tint(C('male_casualsuit03')),560,560];TL['garisf']=[lambda:tint(C('female_elegantsuit01')),420,420]
TL['jaket']=[lambda:tint(C('male_casualsuit05'),lambda c:np.where((c.max(-1)-c.min(-1)<.12)[...,None],c*np.array([1.75,1.6,1.15]),c)),700,700];TL['jas']=[lambda:tint(C('male_elegantsuit01'),lambda c:np.where((c.max(-1)<.4)[...,None],c*np.array([.95,1.2,1.9]),c)),512,512]
TL['jeans']=[lambda:tint(C('male_casualsuit04')),512,512]
SPT=['shoes06','shoes02','shoes01','shoes03']
for i,n in enumerate(SPT):TL[f'sepatu{i}']=[lambda n=n:tint(C(n)),300,300]
TL['sepatu4']=[lambda:tint(C('shoes06'),lambda c:np.repeat(.45+.6*lum(c),3,-1)),300,300]
for n in('badaim','badaif'):TL[n]=[lambda:np.ones((8,8,4)),512,512]
O,R=pack();print('atlas',O.shape);Image.fromarray(O).save(T+'/atlas.png');Image.fromarray(O).save(T+'/atlas.webp',quality=84,method=6);print(os.path.getsize(T+'/atlas.webp')//1024,'KB')

RPX=R;R={k:(x/O.shape[1],y/O.shape[0],w/O.shape[1],h/O.shape[0]) for k,(x,y,w,h) in R.items()};ID4=np.eye(21)
bf=(BF<NB).all(1);KUL+=[R['kulitm'],R['kulitf']]
BD={g:Body(g) for g in 'mf'}
from chibi import chibi
for g in 'mf':chibi(BD[g],g)
def uvmuka(uv):u0,v0,u1,v1=FC;return np.c_[(uv[:,0]-u0)/(u1-u0),1-((1-uv[:,1])-v0)/(v1-v0)]
SH=[(n,Clo('clothes/'+n)) for n in('shoes06','shoes02','shoes01','shoes03')]
CL={n:Clo('clothes/'+n) for n in('male_casualsuit06','male_casualsuit03','female_elegantsuit01','male_casualsuit05','male_elegantsuit01','male_casualsuit04')}
def morphs(c):
    # bentuk mata, mulut, dan muka: selisih posisi terhadap muka dasar
    e=lambda n:[f'eyes/{s}-eye-{n}' for s in 'lr'];X=lambda L:sum(tg(n)*w for ns,w in L for n in(ns if isinstance(ns,list) else [ns]))
    k=1 if c=='m' else .9
    return [[X(L) for L in [[(e('height2-decr'),.55),(e('corner2-down'),.8),(e('eyefold-down'),.7)],[(e('corner2-up'),1.),(e('height2-decr'),.35),(e('eyefold-angle-up'),.6)],[(e('height2-decr'),.7),(e('height1-decr'),.6),(e('height3-decr'),.6),(e('epicanthus-in'),.8)],[(e('scale-incr'),.65),(e('height2-incr'),.5),(e('height1-incr'),.4)]]],
     [X(L) for L in [[('mouth/mouth-angles-up',1.),('mouth/mouth-scale-horiz-incr',.35),('mouth/mouth-dimples-in',.8),('mouth/mouth-laugh-lines-in',.4)],[('mouth/mouth-lowerlip-volume-incr',.9),('mouth/mouth-upperlip-volume-incr',.9),('mouth/mouth-lowerlip-height-incr',.4),('mouth/mouth-upperlip-height-incr',.4)],[('mouth/mouth-lowerlip-height-decr',.7),('mouth/mouth-upperlip-height-decr',.7)],[('mouth/mouth-scale-horiz-incr',.8),('mouth/mouth-cupidsbow-incr',.6)]]],
     [X(L) for L in [[('head/head-round',.55*k),('head/head-fat-incr',.35)],[('head/head-square',.6*k),('chin/chin-width-incr',.5),('chin/chin-bones-incr',.4)],[('head/head-invertedtriangular',.8*k),('chin/chin-width-decr',.4)],[('head/head-rectangular',.5*k),('chin/chin-height-incr',.5),('head/head-fat-decr',.4)]]]]
def addmorph(n,vi,P0,fn,V0):
    D=[]
    for S_ in MS:
        for d in S_:D.append((fn(V0+d)-P0)[vi])
    MO[n]=np.array(D)
nm_=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9)
for g,b in BD.items():
    P0_=b.P.copy();P=b.P;N=normals(P,BF[bf]);kn=b.B['head'][1];MS=[]
    # kepala dan leher: leher dari badan asli, kepala bikinan sendiri
    ck=b.B['head'][1]+.035;ZK=1.60;o_=[0,ck+.104*ZK,.035];KP_=kp.Kepala(g,o_,ZK);K0_=KP_.muka();H0=KP_.dunia(K0_);eye0=KP_.dunia(np.array([.067,0,.125]))
    hw=b.W[:,[ID[q] for q in('head','eyes','lash','brow','mouth')]].sum(1);yF=P[BF][:,:,1].mean(1);wF=hw[BF].mean(1)
    # titik kepala lama dipindah ke permukaan kepala baru, biar topi dan kacamata pas
    from scipy.spatial import cKDTree
    oc=np.array(o_)+[0,.02,0];hd_=H0-oc;hr_=np.linalg.norm(hd_,axis=1);ht_=cKDTree(hd_/hr_[:,None]);old=np.where((hw>.5)&(P[:,1]>ck-.02))[0];om=(P[old].min(0)+P[old].max(0))/2;d_=nm_(P[old]-om);P[old]=oc+d_*hr_[ht_.query(d_)[1]][:,None]
    b.J['eye.L']=(eye0,eye0);b.J['eye.R']=(eye0*[-1,1,1],)*2
    ew,eh=(.108,.092) if g=='f' else (.100,.076);ex_=.073 if g=='f' else .070;my=-.085;B0=lambda x,y,z:KP_.dunia(np.array([x,y,z]))
    b.B['eyes']=B0(0,-.02,.1);b.B['lash']=B0(0,my,.12);b.B['mouth']=B0(0,my,.12);b.B['brow']=B0(0,.07,.1)
    def bagian(mt=0,ml=0,wj=0):
        KP_.muka(wj);D={'kpl':KP_.L.copy()};k=1 if wj!=4 else 1.09;D['mta']=np.concatenate([KP_.tempel(ex_*q,-.008,ew,eh,11,9,.0035,kp.MT[mt],q) for q in(1,-1)])
        D['mul']=np.concatenate([KP_.tempel(0,my*k,.036,.020,9,5,.003,kp.ML(ml)),KP_.tempel(0,my*k-.002,.042,.036,7,7,.0042,kp.ML(ml) if ml!=1 else None)])
        D['al']=np.concatenate([KP_.tempel(ex_*1.0*q,.055 if g=='f' else .047,.076,.030,9,4,.004,None,q) for q in(1,-1)]);return {n:KP_.dunia(v) for n,v in D.items()}
    D0=bagian();VR=[bagian(mt=i) for i in range(1,5)]+[bagian(ml=i) for i in range(1,5)]+[bagian(wj=i) for i in range(1,5)]
    def pasang_(nama,k,F,U,W,rc,em=0.,N=None,col=1.):vi=emit(nama,D0[k],F,U,F,W,rc,col,em,N=N);MO[nama]=np.array([(v[k]-D0[k])[vi] for v in VR])
    one=lambda n_,k:np.tile(ID4[ID[k]],(n_,1));U_=lambda n,m,x0=0,x1=1:np.stack(np.meshgrid(np.linspace(x0,x1,n),np.linspace(1,0,m)),-1).reshape(-1,2)
    # kepala + telinga + leher jadi satu bagian
    nH=len(H0);az=(np.repeat(KP_.a[None],kp.NS,0).ravel()+np.pi)%(2*np.pi)-np.pi;UH=np.c_[az/(2*np.pi)+.5,1-(.24-K0_[:,1])/.48];NH=normals(H0,KP_.F);NH[:kp.NA]=[0,1,0]
    Te,Tf=KP_.telinga();Tw=KP_.dunia(Te);NT=normals(Tw,Tf);print('telinga arah',(NT[:14*4]*np.array([1,0,0])).sum(0));UT=np.tile([.02,.5],(len(Te),1))
    nkF=bf&(hw[BF].mean(1)>.02)&(P0_[BF][:,:,1].max(1)<ck-.075)&(P0_[BF][:,:,1].min(1)>kn-.3)&(b.W[:,[4,5,6,7,8,9]].sum(1)[BF].mean(1)<.4)&(np.abs(P0_[BF][:,:,0]).max(1)<.3)&(P0_[BF][:,:,2].max(1)<.14);dagu=(P0_[BF][:,:,1].max(1)>ck-.118)&(P0_[BF][:,:,2].mean(1)>.045)&(P0_[BF][:,:,1].max(1)<ck+.1)&(np.abs(P0_[BF][:,:,0]).max(1)<.15)&(b.W[:,[4,5,6,7,8,9]].sum(1)[BF].mean(1)<.4);nkF&=~dagu;uF=BT[BU];inface=nkF|((uF[:,:,0]>FC[0]-.002).all(1)&(uF[:,:,1]<1-FC[1]).all(1)&(uF[:,:,1]>1-FC[3]).all(1)&(P0_[BF][:,:,1].min(1)>kn-.3)&(b.W[:,[4,5,6,7,8,9]].sum(1)[BF].mean(1)<.4)&(np.abs(P0_[BF][:,:,0]).max(1)<.3));inface|=(hw[BF].mean(1)>.45)&(P0_[BF][:,:,1].mean(1)>ck-.06);inface|=dagu;col_sk=np.ones((len(P),3))
    vn=np.unique(BF[nkF]);rm=np.full(len(P),-1);rm[vn]=np.arange(len(vn));Pn=P0_[vn].copy();dk=np.hypot(Pn[:,0]/.085,(Pn[:,2]-.02)/.085);sh_=smooth(ck-.03,ck+.02,Pn[:,1])*np.clip(1-1/np.maximum(dk,1),0,1);Pn[:,0]*=1-sh_;Pn[:,2]=.02+(Pn[:,2]-.02)*(1-sh_)
    # leher halus
    na_=26;yl=np.linspace(ck+.05,ck-.125,8);rl=np.interp(yl,[ck-.125,ck-.07,ck],[.128,.098,.088]);a_=np.linspace(0,2*np.pi,na_,endpoint=False);zl=np.interp(yl,[ck-.125,ck],[.0,.012]);Lh=np.array([[np.sin(q)*r_,y_-(.03*np.cos(q)*(y_<ck-.06)),z_+np.cos(q)*r_*.94] for y_,r_,z_ in zip(yl,rl,zl) for q in a_]);Lf=np.array([[j*na_+i,(j+1)*na_+i,(j+1)*na_+(i+1)%na_,j*na_+(i+1)%na_] for j in range(7) for i in range(na_)]);Tf=np.concatenate([Tf,Lf+len(Tw)]);NT=np.concatenate([NT,normals(Lh,Lf)]);UT=np.tile([.02,.5],(len(UT)+len(Lh),1));nT0=len(Tw);Tw=np.concatenate([Tw,Lh])
    A_=np.concatenate([H0,Tw,Pn]);FA=np.concatenate([KP_.F,Tf+nH,rm[BF[nkF]]+nH+len(Tw)]);NA_=np.concatenate([NH,NT,N[vn]]);UA=np.concatenate([UH,UT,np.tile([.02,.5],(len(vn),1))]);WA=np.concatenate([one(nH+len(Tw),'head'),b.W[vn]]);lw_=smooth(ck-.13,ck-.02,Lh[:,1])[:,None];WA[nH+nT0:nH+len(Tw)]=ID4[ID['head']]*lw_+ID4[ID['chest']]*(1-lw_)
    cA=np.ones((len(A_),3));sd_=smooth(ck-.13,ck+.0,Pn[:,1])[:,None];cA[nH+nT0:nH+len(Tw)]*=1-smooth(ck-.14,ck-.02,Lh[:,1])[:,None]*np.array([.06,.13,.13]);ud=smooth(-.142,-.156,K0_[:,1])[:,None]*np.array([.08,.14,.14]);cA[:nH]*=1-ud
    D0['kpl']=A_
    for v in VR:v['kpl']=np.concatenate([v['kpl'],Tw,Pn])
    pasang_('kpl'+g,'kpl',FA,UA,WA,R['mukaan'],N=NA_,col=cA)
    Fk=kp.Kepala.kisi;nrm=lambda k:nm_(D0[k]-np.array([0,o_[1]-.02,-.12]))
    ne=99;F2=np.concatenate([Fk(11,9),Fk(11,9)+ne]);pasang_('mta'+g,'mta',F2,np.concatenate([U_(11,9,0,.5),U_(11,9,1,.5)]),one(2*ne,'eyes'),R['mata0'+g],.12,nrm('mta'))
    rx=lambda k:R[k];mU=np.concatenate([np.c_[R['mulut'][0]+q[:,0]*R['mulut'][2],R['mulut'][1]+(1-q[:,1])*R['mulut'][3]] for q in[U_(9,5)]]+[np.c_[R['buka'][0]+q[:,0]*R['buka'][2],R['buka'][1]+(1-q[:,1])*R['buka'][3]] for q in[U_(7,7)]]);mU[:,1]=1-mU[:,1]
    pasang_('bulu'+g,'mul',np.concatenate([Fk(9,5),Fk(7,7)+45]),mU,np.concatenate([one(45,'mouth'),one(49,'lash')]),(0,0,1,1),.12,nrm('mul'))
    for i in range(5):pasang_(f'al{i}{g}','al',np.concatenate([Fk(9,4),Fk(9,4)+36]),np.concatenate([U_(9,4),U_(9,4,1,0)]),one(72,'brow'),R[f'alis{i}'],0,nrm('al'))
    P=b.P
    # ---------- pakaian: setelan dipisah jadi atasan dan bawahan
    wy=b.B['hips'][1]+(.1 if g=='m' else .13);low=P[BF][:,:,1].mean(1)<wy;arm=b.W[:,[ID[q] for q in('uaR','faR','haR','uaL','faL','haL')]].sum(1)[BF].mean(1)>.5
    skinT=bf&~inface&(~low|arm);skinL=bf&~inface&low&~arm;foot=SH[0][1].dl
    AW=b.W[:NB][:,[4,5,6,7,8,9]].sum(1)
    def tutup(p,F,cw,cn):
        # titik badan yang pasti ketutup kain
        from scipy.spatial import cKDTree
        e=np.sort(np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]],1);u,n_=np.unique(e,axis=0,return_counts=True);u=u[n_==1];bd_=p[np.unique(u)];us=np.unique(F);cv=p[us];d,i=cKDTree(cv).query(P[:NB]);out=((cv[i]-P[:NB])*N[:NB]).sum(1)>-.012;h=(d<.06)&out&(np.abs(cw[us][i]-AW)<.5)&((cn[us][i]*N[:NB]).sum(1)>.25)&~((P[:NB,1]>kn-.15)&(np.abs(P[:NB,0])<.19))
        # tepi yang kebetulan nyambung sama bagian lain bukan tepi beneran
        ed,_=cKDTree(bd_).query(cv);d2,_=cKDTree(bd_).query(P[:NB]);h&=d2>.035;z=np.zeros(len(P),bool);z[:NB]=h;return z[BF].all(1)
    def split(n):
        c=CL[n];p=c.fit(b);cp=comps(c.F,len(p));m={q:p[cp==q][:,1].mean() for q in np.unique(cp)};top=np.array([m[q] for q in cp])>wy+.02;return c,p,c.W(b),top
    def wear(nm,n,up,tile_,col=1.,keepf=None,push=0,skin=1,em=0.):
        c,p,w,top=split(n);k=top[c.F[:,0]]==bool(up)
        if keepf is not None:k&=keepf(p)[c.F].all(1)
        nn=normals(p,c.F);
        if push:p=p+nn*(push(p) if callable(push) else push)[:,None] if callable(push) else p+nn*push
        emit(f'{nm}{g}',p,c.F,c.U,c.FU,w,R[tile_],col(p) if callable(col) else col,N=normals(p,c.F),keep=k,em=em(p) if callable(em) else em)
        if skin:
            hid=tutup(p,c.F[k],w[:,[4,5,6,7,8,9]].sum(1),normals(p,c.F));sk=(skinT if up else skinL&~foot[BF].any(1))&~hid
            if keepf is not None:sk=skinL&~foot[BF].any(1)&(P[BF][:,:,1].mean(1)<CUT+.03)
            emit(f'{nm}{g}s',P,BF,BT,BU,b.W,R['kulit'+g],col_sk,N=N,keep=sk)
    hem=lambda p:.004+.012*np.clip((wy+.1-p[:,1])/.12,0,1)+.012*smooth(kn-.24,kn-.14,p[:,1])
    wear('bj1','male_casualsuit03' if g=='m' else 'female_elegantsuit01',1,'garis' if g=='m' else 'garisf',push=hem);wear('bj2','male_casualsuit05',1,'jaket',push=hem);wear('bj3','male_elegantsuit01',1,'jas',push=hem)
    CUT=b.B['shR'][1]+.02;wear('cl1','male_casualsuit04',0,'jeans',col=(.95,.86,.66),keepf=lambda p:p[:,1]>CUT,push=lambda p:.004+.03*np.clip((b.B['thR'][1]-p[:,1])/.6,0,1));wear('cl2','male_casualsuit04',0,'jeans',col=(.4,.41,.46));wear('cl3','male_elegantsuit01',0,'jas')
    for i,(n,c) in enumerate(SH):p=c.fit(b);p[:,1]=np.maximum(p[:,1],.004);emit(f'sp{i}{g}',p,c.F,c.U,c.FU,c.W(b),R[f'sepatu{i}'])
    p=SH[0][1].fit(b);p[:,1]=np.maximum(p[:,1],.004);c=SH[0][1];emit(f'sp4{g}',p,c.F,c.U,c.FU,c.W(b),R['sepatu4'],np.where((p[:,1]<.05)[:,None],[.3,1,.9],[.13,.17,.3]),em=np.where(p[:,1]<.05,1.,0.))
    # baju dan celana dari kulit yang ditebalkan, gambarnya dilukis di posisi 3D
    def lukis(size,faces):
        M=np.full((size,size,3),np.nan);UV=BT[BU[faces]];Q=P[BF[faces]]
        for t in((0,1,2),(0,2,3)):
            for uv,q in zip(UV[:,t]*[size,-size]+[0,size],Q[:,t]):
                x0,y0=np.floor(uv.min(0)-1).astype(int);x1,y1=np.ceil(uv.max(0)+1).astype(int);x0,y0=max(x0,0),max(y0,0);x1,y1=min(x1,size),min(y1,size);X,Y=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5);d=np.linalg.det(np.c_[uv[1]-uv[0],uv[2]-uv[0]])
                if abs(d)<1e-9:continue
                a=((X-uv[0,0])*(uv[2,1]-uv[0,1])-(uv[2,0]-uv[0,0])*(Y-uv[0,1]))/d;c_=((uv[1,0]-uv[0,0])*(Y-uv[0,1])-(X-uv[0,0])*(uv[1,1]-uv[0,1]))/d;m=(a>-.6)&(c_>-.6)&(a+c_<1.6);v=q[0]+a[...,None]*(q[1]-q[0])+c_[...,None]*(q[2]-q[0]);sl=M[y0:y1,x0:x1];m&=np.isnan(sl[...,0])|((a>=0)&(c_>=0)&(a+c_<=1));sl[m]=v[m]
        m=np.isnan(M[...,0]);_,ix=distance_transform_edt(m,return_indices=True);return M[ix[0],ix[1]]
    J_=b.B;ny=J_['head'][1];wr=J_['haR'];cx=J_['uaR'][0]
    torso=bf&~inface&~arm;yy=P[BF][:,:,1].mean(1);zz=P[BF][:,:,2].mean(1)
    fj=bf&~inface&((torso&(yy>wy-.09)&(yy<ny-.015))|(arm&(np.abs(P[BF][:,:,1].mean(1))>wr[1]+.025)))
    fc=torso&(yy<wy+.05)&(yy>.12)
    XYZ=lukis(512,fj|fc);px,py,pz=XYZ[...,0],XYZ[...,1],XYZ[...,2];ln=lambda d,w:np.clip(1.5-np.abs(d)/w,0,1);isarm=np.abs(px)>np.interp(py,[wr[1],J_['uaR'][1]],[wr[0]-.055,cx-.02]);base=np.array([.07,.1,.17])*(1+.25*np.random.RandomState(1).rand(512,512))[...,None];top=py>wy
    pan=np.where(top&~isarm,np.clip((py-(ny-.42-.35*np.abs(px)))*30,0,1),0)[...,None];base=base*(1-pan)+np.array([.11,.2,.3])*pan
    seam=np.maximum(ln(py-(ny-.42-.35*np.abs(px)),.007)*(top&~isarm),ln(px,.006)*(pz>0)*top*(py<ny));seam=np.maximum(seam,ln((py-wr[1])%.16-.08,.006)*(isarm&(py<J_['faR'][1]))*(top|isarm));th=J_['thR'][0]
    side=np.abs(px)-np.interp(py,[J_['ftR'][1],J_['shR'][1],J_['thR'][1]],[J_['ftR'][0],J_['shR'][0],J_['thR'][0]]);leg=~top&~isarm;seam=np.maximum(seam,ln(pz-.03,.007)*leg*(side>0));seam=np.maximum(seam,ln(py-(J_['shR'][1]-.1+.25*np.abs(side)),.007)*leg*(pz>.03))
    col3=base*(1-seam[...,None])+np.array([.25,1,.88])*seam[...,None];x,y,w,h=RPX['badai'+g];O[y:y+h,x:x+w,:3]=(np.clip(col3,0,1)*255).astype(np.uint8);O[y:y+h,x:x+w,3]=255
    nb=np.zeros_like(P);nb[:NB]=N[:NB]
    from scipy.sparse import coo_matrix
    e_=np.r_[BF[bf][:,[0,1]],BF[bf][:,[1,2]],BF[bf][:,[2,3]],BF[bf][:,[3,0]]];Ad=coo_matrix((np.ones(len(e_)),(e_[:,0],e_[:,1])),(len(P),len(P))).tocsr();Ad=((Ad+Ad.T)>0).astype(float);dg_=np.maximum(np.asarray(Ad.sum(1)).ravel(),1)[:,None]
    S1=P.copy()
    for _ in range(14):S1=.45*S1+.55*(Ad@S1)/dg_
    S2=S1.copy()
    for _ in range(40):S2=.45*S2+.55*(Ad@S2)/dg_
    def tepi(q,f):
        F_=BF[f];e=np.sort(np.concatenate([F_[:,[i,(i+1)%4]] for i in range(4)]),1);u,c_=np.unique(e,axis=0,return_counts=True);u=u[c_==1];q=q.copy();n_=np.zeros(len(q));np.add.at(n_,u.ravel(),1)
        for _ in range(30):s_=np.zeros_like(q);np.add.at(s_,u[:,0],q[u[:,1]]);np.add.at(s_,u[:,1],q[u[:,0]]);k=n_>0;q[k]+=.5*(s_[k]/n_[k][:,None]-q[k])*[.35,1,.35]
        return q
    def kulit2(nm,f,off,smo,tile_,em):
        sm=np.broadcast_to(np.asarray(smo,float),(len(P),))[:,None];q=P*(1-sm)+S1*sm;q=P+nb*np.maximum(((q-P)*nb).sum(1),0)[:,None]+(q-P)*.0+nb*np.broadcast_to(np.asarray(off,float),(len(P),))[:,None];zz_=(.65*smooth(.13,.05,np.abs(P[:,0]))*smooth(J_['thR'][1]-.4,J_['thR'][1]-.15,P[:,1]))[:,None] if nm=='cl4' else 0.;q=q*(1-zz_)+(S2+nb*.03)*zz_;q=tepi(q,f);emit(f'{nm}{g}',q,BF,BT,BU,b.W,R[tile_],em=em,keep=f,N=normals(q,BF[bf]))
    kulit2('bj4',fj,.03+.012*np.clip((wy+.05-P[:,1])/.1,0,1),.8,'badai'+g,.55);kulit2('cl4',fc,.026+.018*np.clip((J_['thR'][1]-P[:,1])/.8,0,1),.9,'badai'+g,.55)
    nk_=33;aa_=np.linspace(0,2*np.pi,nk_);yk=ck-.045;Rk=[(.205,-.150),(.150,-.095),(.120,-.045),(.117,-.012),(.110,-.010),(.106,-.05)];VV=np.array([[np.sin(a)*r_*1.04,yk+dy-.035*np.cos(a),.004+np.cos(a)*r_*.98] for r_,dy in Rk for a in aa_]);FF=np.array([[a*nk_+i,a*nk_+i+1,(a+1)*nk_+i+1,(a+1)*nk_+i] for a in range(5) for i in range(nk_-1)])[:,::-1];gl=np.repeat([0,0,0,1,1,0],nk_);emit(f'bj4{g}x',VV,FF,np.tile([.5,.5],(len(VV),1)),FF,np.tile(ID4[ID['chest']],(len(VV),1)),R['putih'],np.where(gl[:,None]>0,[.25,1.,.88],[.10,.15,.24]),N=normals(VV,FF),em=gl*.8)
    emit(f'bj4{g}s',P,BF,BT,BU,b.W,R['kulit'+g],col_sk,N=N,keep=skinT&~fj&((yy>ny-.12)|arm));
    # ---- set pantai
    rs=np.random.RandomState(5+(g=='m'));el=J_['faR'][1];ax_=np.abs(P[BF][:,:,0].mean(1))
    fp=bf&~inface&((torso&(yy>wy-(.13 if g=='m' else .10))&(yy<ny-.03))|(arm&(yy>el+(.07 if g=='m' else .17))&(ax_>cx-.12)));fp&=~((yy>ny-(.13 if g=='m' else .15)-.0)&(ax_<.105)&(zz>.0))
    X_=lukis(640,fp);px,py,pz=X_[...,0],X_[...,1],X_[...,2];aX=np.interp(py,[wr[1],J_['uaR'][1]],[wr[0],cx]);isarm=np.abs(px)>np.interp(py,[el,J_['uaR'][1]-.12,J_['uaR'][1]+.05],[J_['faR'][0]-.10,cx-.035,cx+.03]);
    st=np.where(pz>.02,px,5+px);sa=np.sign(px)*(2+np.arctan2(np.abs(px)-aX,pz)*.09)
    s_=np.where(isarm,sa,st);C=np.zeros(px.shape+(3,))
    if g=='m':
        C+=np.array([.93,.93,.955]);nv=mo.hx('#1f7f86');kr=mo.hx('#ef7f63');fk=mo.sebar(rs,-.26,.26,wy-.1,ny,.21,.05,.4)+mo.sebar(rs,4.74,5.26,wy-.1,ny,.21,.05,.4)+mo.sebar(rs,-2.3,-1.7,el,ny+.05,.2,.045,.4)+mo.sebar(rs,1.7,2.3,el,ny+.05,.2,.045,.4);mo.cap(C,s_,py,mo.sebar(rs,-.26,.26,wy-.1,ny,.235,.12,.2)+mo.sebar(rs,4.74,5.26,wy-.1,ny,.235,.12,.2),mo.PL,nv);mo.cap(C,s_,py,mo.sebar(rs,-2.3,-1.7,el,ny+.05,.215,.095,.2)+mo.sebar(rs,1.7,2.3,el,ny+.05,.215,.095,.2),mo.PL,nv)
        mo.cap(C,s_,py,[q for q in fk],mo.IK,kr)
        bk_=.060+.05*np.clip((ny-.05-py)/.9,0,1);dl_=(pz>0)&~isarm;tee=np.clip((bk_-np.abs(px))/.004+.5,0,1)*dl_;C=C*(1-tee[...,None])+np.array([.93,.94,.97])*(.93+.07*np.clip(np.abs(px)/.05,0,1))[...,None]*tee[...,None];e_1=np.maximum(np.clip(1.4-np.abs(np.abs(px)-bk_-.016)/.003,0,1)*.22,np.exp(-np.clip(bk_-np.abs(px),0,1)/.012)*.30*(np.abs(px)<bk_))*dl_;C=C*(1-e_1)[...,None];bt_=(np.hypot(px-bk_-.022,((py-wy)%.13)-.065)<.0075)&dl_;C[bt_]=mo.hx('#7a86ad')
        hm=np.clip(1.4-np.abs(py-(wy-.105))/.003,0,1)*.0
    else:
        C+=mo.hx('#5fbdbd');mo.bungacap(C,s_,py,mo.sebar(rs,-.26,.26,wy-.1,ny+.05,.105,.052,3)+mo.sebar(rs,4.74,5.26,wy-.1,ny+.05,.105,.052,3)+mo.sebar(rs,-2.3,-1.7,el,ny+.1,.1,.05,3)+mo.sebar(rs,1.7,2.3,el,ny+.1,.1,.05,3),mo.hx('#fff8f0'),mo.hx('#f2a48f'))
        wb=np.clip(1.5-np.abs(py-(wy+.10))/.012,0,1)*~isarm;C=C*(1-wb[...,None])+mo.hx('#ef7f63')*wb[...,None]
    x,y,w,h=RPX['pantai'+g];O[y:y+h,x:x+w,:3]=(np.clip(C,0,1)*255).astype(np.uint8);O[y:y+h,x:x+w,3]=255
    if g=='m':op=smooth(.035,.075,np.abs(P[:,0])-.05*np.clip((ny-.05-P[:,1])/.9,0,1))*(P[:,2]>.0)+(P[:,2]<=.0);of_=np.where(op>0,.012+.022*op,.012)+.03*np.clip((wy+.12-P[:,1])/.25,0,1)*op+.022*np.clip((wy+.10-P[:,1])/.08,0,1)*(1-op)+.014*(np.abs(P[:,0])>cx)*np.clip((J_['uaR'][1]-P[:,1])/.25,0,1)
    else:of_=.010+.016*np.clip((wy+.08-P[:,1])/.18,0,1)+.016*(np.abs(P[:,0])>cx)*np.clip((J_['uaR'][1]-P[:,1])/.12,0,1)
    kulit2('bj0',fp,of_,.75 if g=='m' else .9,'pantai'+g,0);emit(f'bj0{g}s',P,BF,BT,BU,b.W,R['kulit'+g],col_sk,N=N,keep=skinT&~(fp&(yy<ny-.2)&~arm))
    CT=J_['shR'][1]+(.13 if g=='m' else .3);fq=torso&(yy<wy+.05)&(yy>CT);X_=lukis(400,fq);px,py,pz=X_[...,0],X_[...,1],X_[...,2];C=np.zeros(px.shape+(3,))+(np.array([.11,.17,.25]) if g=='m' else mo.hx('#f4f5fb'));sd=np.abs(px)-J_['thR'][0]
    ab=mo.hx('#b9bcc8') if g=='m' else mo.hx('#3fa0a5');gr=lambda d,w,o:C.__setitem__(slice(None),C*(1-(np.clip(1.5-np.abs(d)/w,0,1)*o)[...,None])+ab*(np.clip(1.5-np.abs(d)/w,0,1)*o)[...,None])
    gr(py-CT-.035,.003,.7);gr(py-(wy-.03),.003,.6);gr(pz-.02,.003,.45*(sd>.02));sL=np.where(pz>0,px,9);mo.cap(C,sL,py,[(J_['thR'][0]+.01,CT+.12,.095,.2)],mo.IK,ab)
    for q in(-1,1):k=(np.abs(px-q*(.012+.10*np.clip(wy-.02-py,0,1)))<.006)&(py<wy)&(py>wy-.17)&(pz>.02);C[k]=[.95,.95,.97]
    x,y,w,h=RPX['celpan'+g];O[y:y+h,x:x+w,:3]=(np.clip(C,0,1)*255).astype(np.uint8);O[y:y+h,x:x+w,3]=255
    kulit2('cl0',fq,.012+.040*np.clip((J_['thR'][1]+.03-P[:,1])/.55,0,1),.9,'celpan'+g,0);emit(f'cl0{g}s',P,BF,BT,BU,b.W,R['kulit'+g],col_sk,N=N,keep=skinL&~foot[BF].any(1)&(yy<CT+.12))
    # kerah dan pita
    def pita(c,n,L,warna,tulang,nama,ekor=.22,miring=0.):
        n=nm_(np.array(n,float));up=np.array([0,1.,0]);sd=nm_(np.cross(up,n));up=np.cross(n,sd);c=np.array(c);VV=[];FF=[];CC=[]
        def lembar(J,W_,A,k):
            m=5;b0=len(VV)
            for t_,(p_,w_,q_) in enumerate(zip(J,W_,A)):
                for i in range(m):x=i/2-1;VV.append(p_+q_*w_*x);CC.append(mo.hx(warna)*(1.+.10*(abs(x)>.9))*(k-.12*np.sin(t_/len(J)*3.1)))
            for a in range(len(J)-1):
                for i in range(m-1):FF.append([b0+a*m+i,b0+a*m+i+1,b0+(a+1)*m+i+1,b0+(a+1)*m+i])
        for q in(1,-1):
            t=np.linspace(0,1,11);J=[c+(sd*q*np.sin(np.pi*x)+up*.28*np.sin(np.pi*x))*L+n*(L*.30*np.sin(2*np.pi*x)+.012) for x in t];lembar(J,L*(.14+.34*np.sin(np.pi*t)**.8),[nm_(up-sd*q*.25)]*11,1.)
            t=np.linspace(0,1,8);J=[c+sd*q*L*(.15+.55*x)-up*ekor*x*(1. if q>0 else .8)+n*(.014+.02*np.sin(x*3)) for x in t];lembar(J,L*(.10+.30*t**.8),[nm_(sd+up*q*.25)]*8,.94)
        t=np.linspace(0,1,9);J=[c+up*np.cos(np.pi*x)*L*.17+n*(np.sin(np.pi*x)*L*.22+.014) for x in t];lembar(J,L*(.13+0*t),[sd]*9,1.06)
        VV=np.array(VV);FF=np.array(FF);NN=normals(VV,FF);NN=np.where((NN@n)[:,None]<0,-NN,NN);emit(nama,VV,FF,np.tile([.5,.5],(len(VV),1)),FF,np.tile(ID4[ID[tulang]],(len(VV),1)),R['putih'],np.clip(np.array(CC),0,1),N=NN)
    if g=='m':
        nk_=33;aa_=np.linspace(np.radians(24),np.radians(336),nk_);VV=[];uu=np.abs(np.linspace(-1,1,nk_));yk=ck-.045
        for r_,dy,kz in((.106,-.055,0),(.108,.012,0),(.118,.022,0),(.142,-.012,1),(.164,-.046,1),(.158,-.052,1)):
            for a,u in zip(aa_,uu):VV.append([np.sin(a)*r_*(1.12 if kz else 1.05),yk+dy-.045*np.cos(a)-(.035*max(0,u-.8)/.2 if kz else 0),-.004+np.cos(a)*r_*(1.0 if kz else .98)+(.02*max(0,u-.8)/.2 if kz else 0)])
        VV=np.array(VV);FF=np.array([[a*nk_+i,a*nk_+i+1,(a+1)*nk_+i+1,(a+1)*nk_+i] for a in range(5) for i in range(nk_-1)])[:,::-1];NN=normals(VV,FF);emit('bj0mx',VV,FF,np.tile([.5,.5],(len(VV),1)),FF,np.tile(ID4[ID['chest']],(len(VV),1)),R['putih'],np.array([.95,.95,.98]),N=NN)
    else:
        kd=P[:NB][(np.abs(P[:NB,0])<.03)&(np.abs(P[:NB,1]-(wy+.10))<.03)][:,2].max();pita([0,wy+.105,kd+.02],[0,0,1],.062,'#ef7f63','chest' if 0 else 'spine','bj0fx',.10)
    # sandal: telapak dari garis kaki, tali di atasnya
    from scipy.spatial import ConvexHull
    ff=bf&foot[BF].any(1);Pf=P.copy();Pf[:,1]+=.044*(1-smooth(.10,.22,P[:,1]));nf=normals(Pf,BF[bf]);emit(f'sp0{g}s',Pf,BF,BT,BU,b.W,R['kulit'+g],col_sk,N=nf,keep=ff)
    VS=[];FS=[];CS=[];WS=[];fx_=np.unique(BF[ff])
    for q in(1,-1):
        kk=fx_[(P[fx_,0]*q>0)&(P[fx_,1]<.07)];xz=P[kk][:,[0,2]];hl=xz[ConvexHull(xz).vertices];cc=hl.mean(0);ag=np.linspace(0,2*np.pi,28,endpoint=False);dr=np.c_[np.cos(ag),np.sin(ag)];rd=np.array([max(np.linalg.norm(hl-cc,axis=1)[np.argsort(-((nm_(hl-cc))@d))[:3]].mean(),.02) for d in dr]);rd=(rd+np.roll(rd,1)+np.roll(rd,-1))/3+.016;b0=len(VS)
        for yy_,rr_ in((.0,.94),(.006,1.),(.040,1.),(.048,.95),(.048,.0)):
            for d,r_ in zip(dr,rd):VS.append([cc[0]+d[0]*r_*rr_,yy_,cc[1]+d[1]*r_*rr_]);CS.append([.97,.97,.98] if yy_>.045 else [.80,.86,.97])
        for a in range(4):
            for i in range(28):FS.append([b0+a*28+i,b0+(a+1)*28+i,b0+(a+1)*28+(i+1)%28,b0+a*28+(i+1)%28])
        WS+=[ID4[ID['ftR' if q>0 else 'ftL']]]*140
    VS=np.array(VS);FS=np.array(FS);nz_=len(VS);zt=P[fx_][:,2];z0_,z1_=zt.min(),zt.max();fs_=ff&(Pf[BF][:,:,2].mean(1)>z0_+(z1_-z0_)*.56)&(Pf[BF][:,:,2].mean(1)<z0_+(z1_-z0_)*.80)&(nf[BF][:,:,1].mean(1)>-.25);vs=np.unique(BF[fs_]);rm=np.full(len(P),-1);rm[vs]=np.arange(len(vs))+nz_;Pb=Pf[vs]+nf[vs]*.012
    fA=np.concatenate([FS,rm[BF[fs_]]]);vA=np.concatenate([VS,Pb]);cA=np.concatenate([np.array(CS),np.tile([.98,.98,1.] if g=='f' else [.93,.94,.97],(len(vs),1))]);wA=np.concatenate([np.array(WS),b.W[vs]])
    # bunga kecil di tali
    bp=[];bf_=[];bc=[];bw=[]
    KU=R['kamboja'];buv=[]
    def kembang(c,n,z,W_,base):
        n=nm_(np.array(n,float));u=nm_(np.cross([0,1,.01],n));v=np.cross(n,u);b0=base+len(bp)
        for j in range(5):
            for i in range(5):x,y=i/2-1,j/2-1;r2=x*x+y*y;bp.append(np.array(c)+(u*x+v*y)*z+n*z*.20*(r2-.3));bc.append([1.,1.,1.]);bw.append(W_);buv.append([KU[0]+(x+1)/2*KU[2],KU[1]+(1-(y+1)/2)*KU[3]])
        for j in range(4):
            for i in range(4):o=b0+j*5+i;bf_.append([o,o+1,o+6,o+5])
    nb0=len(vA)
    if g=='f' or 1:
        for q in(1,-1):
            k=vs[P[vs,0]*q>0];tp_=k[np.argmax(Pf[k,1]+Pf[k,2]*.3)]
            if g=='f':kembang(Pf[tp_]+nf[tp_]*.026,nf[tp_],.045,ID4[ID['ftR' if q>0 else 'ftL']],nb0)
    if bp:vA=np.concatenate([vA,np.array(bp)]);fA=np.concatenate([fA,np.array(bf_)]);cA=np.concatenate([cA,np.array(bc)]);wA=np.concatenate([wA,np.array(bw)])
    PU=[R['putih'][0]+R['putih'][2]/2,R['putih'][1]+R['putih'][3]/2];uA=np.concatenate([np.tile(PU,(len(vA)-len(buv),1)),np.array(buv).reshape(-1,2)]);uA[:,1]=1-uA[:,1];emit(f'sp0{g}',vA,fA,uA,fA,wA,(0,0,1,1),cA)
    # rok: mengikuti lingkar pinggul, lalu melebar
    if g=='f':
        hipv=P[:NB][(b.W[:NB][:,[4,5,6,7,8,9]].sum(1)<.4)];hy=J_['hips'][1];cz=.0;nA=72;an=np.linspace(0,2*PI,nA,endpoint=False)
        def rad(y):
            s_=hipv[np.abs(hipv[:,1]-y)<.03];d=s_[:,[0,2]]-[0,cz];return np.array([max((d@[np.sin(a),np.cos(a)]).max(),.05) for a in an])
        def rok(i,y1,flare,wave,wn,colf,em=0.,pleat=0,hemw=0,tile_='kain',mir_=0):
            y0=wy+.05;nR=22;ys=np.linspace(y0,y1,nR);G_=[];acc=None
            for j,y in enumerate(ys):
                r=rad(y);acc=r if acc is None else np.maximum(r,acc-.0);t=j/(nR-1);t2=max(0,(wy-.13-y)/(wy-.13-y1));am=wave*t**.8;w_=np.sin(an*wn) if not pleat else (2*np.abs((an*wn/(2*PI))%1-.5)*2-1);rr=acc+.011+(.02+flare*t2**1.15+am*w_*t2**.3)*min(1,t2*6);y_=y+(hemw*np.sin(an*wn+1)*t**3);G_.append(np.c_[np.sin(an)*rr,np.broadcast_to(y_,nA),cz+np.cos(an)*rr])
            V=np.array(G_);n1,n2=V.shape[:2];Vf=V.reshape(-1,3);F=np.array([[a*n2+c,(a+1)*n2+c,(a+1)*n2+(c+1)%n2,a*n2+(c+1)%n2] for a in range(n1-1) for c in range(n2)])
            tt=np.repeat(np.linspace(0,1,n1),n2);aa=np.tile(an,n1);U_=np.c_[(aa/(2*PI)*3)%1*.0+np.abs((aa/PI*2)%2-1),1-tt];wl=smooth(.0,.75,tt)*.8;sR=smooth(-.09,.09,Vf[:,0]);W_=np.zeros((len(Vf),21));W_[:,0]=1-wl;W_[:,ID['thR']]=wl*sR;W_[:,ID['thL']]=wl*(1-sR)
            c_=np.array([colf(t,a) for t,a in zip(tt,aa)]);bt=(tt<.075);c_[bt]*=.72;
            if mir_:Vf[:,1]+=mir_*(.5+.5*np.cos(aa-1.15))*tt**1.2;fu=F.copy();n_=len(Vf);sm_=F[:,2]%n2==0;fu[sm_,2]=F[sm_,2]//n2+n_;fu[sm_,3]=F[sm_,3]//n2+n_;U_=np.r_[np.c_[aa/(2*PI),1-tt],np.c_[np.ones(n1),1-np.linspace(0,1,n1)]]
            else:fu=F
            if i==0:
                k=np.argmin(np.abs(an-1.0))+3*n2;pn=np.array([np.sin(1.0),.1,np.cos(1.0)]);pita(Vf[k]+pn*.02,pn,.115,'#ef8f73','hips','rk0fx',.34)
            emit(f'rk{i}f',Vf,F,U_,fu,W_,R[tile_],c_,em(tt,aa) if callable(em) else em)
        pl=lambda a,n:.8+.2*np.cos(a*n);lt_=J_['shR'][1]
        rok(0,lt_-.22,.055,.010,7,lambda t,a:np.ones(3)*(.97+.05*np.sin(a*7)),tile_='sarung',mir_=.20)
        rok(1,lt_-.05,.17,.03,11,lambda t,a:rgb('#c8553d')*pl(a,11) if (np.sin(a*9+np.sin(t*20)*2)*np.sin(t*24+a*3))<.62 else rgb('#f6e3c0'),hemw=.01)
        rok(2,lt_+.12,.05,.004,8,lambda t,a:rgb('#5b7ba6')*(.92+.12*np.sin(a*8))*(1 if abs(t-.93)>.012 else 1.5))
        rok(3,lt_-.36,.13,.022,14,lambda t,a:(rgb('#0f6f6a')*(1-t)+rgb('#d9a441')*t)*(.78+.3*abs(np.sin(t*30+np.sin(a*24)*.9))),em=.12)
        rok(4,lt_-.42,.2,.04,9,lambda t,a:rgb('#101a33')*(1-t**2)+rgb('#2fe0cf')*t**2 if np.sin(a*9)<.93 else rgb('#4dffe0'),em=lambda t,a:.1+.7*t**2,hemw=.03)
    if g=='f':
        # bunga kamboja di rambut
        bp=[];bf_=[];bc=[];bw=[];buv.clear()
        for az_,el_,z_ in((-60,26,.12),):a_,e_=np.radians([az_,el_]);d=np.array([np.sin(a_)*np.cos(e_),np.sin(e_),np.cos(a_)*np.cos(e_)]);kembang(oc+d*(hr_[ht_.query(d)[1]]+.125),d+np.array([0,.1,.35]),z_,ID4[ID['head']],0)
        BUNGA=(np.array(bp),np.array(bf_),np.array(bw),np.array(bc),np.array(buv)*[1,-1]+[0,1])
    # kaki penuh buat rok
    emit(f'kaki{g}',P,BF,BT,BU,b.W,R['kulit'+g],col_sk,N=N,keep=skinL&~foot[BF].any(1)&(P[BF][:,:,1].max(1)<b.B['thR'][1]-.12))
    exec(open('pasang.py').read())
    if g=='f':v_,f_,w_,c_,u_=BUNGA;emit('tp0f',v_,f_,u_,f_,w_,(0,0,1,1),c_)
# bagian kulit yang nggak pernah kelihatan dikosongkan
from PIL import ImageDraw
for g in 'mf':
    x,y,w,h=RPX['kulit'+g];m=Image.new('L',(w,h));d=ImageDraw.Draw(m)
    for f in USE[R['kulit'+g]]:
        for q in f:d.polygon([tuple(v) for v in BT[q]*[w,-h]+[0,h]],fill=255)
    m=np.asarray(m.filter(ImageFilter.MaxFilter(7)))>0;s=O[y:y+h,x:x+w,:3];s[~m]=224
Image.fromarray(O).save(T+'/atlas.png');Image.fromarray(O).save('/home/user/mancing/atlas.webp',quality=86,method=6);print('atlas',os.path.getsize('/home/user/mancing/atlas.webp')//1024,'KB')
an=pickle.load(open(T+'/out/anim.pkl','rb'));an['bm'],an['bf']=[[[n,PR[i],*[round(float(v),4) for v in BD[g].B[n]]] for i,n in enumerate(NM)] for g in 'mf'];an['b']=an['bm'];an['rc']={k:[round(float(q),6) for q in v] for k,v in R.items() if k[:4] in('mata','alis','hela','cepa')}
an['k']={g:dict(H=float(BD[g].P[:NB,1].max()),eye=[round(float(v),4) for v in BD[g].J['eye.L'][0]]) for g in 'mf'};an['mk']=list(MO);pickle.dump(an,open(T+'/out/anim.pkl','wb'))
an['grip']={g:[round(float(v),4) for v in (np.mean([BD[g].J[f'finger{i}-{j}.L'][0] for i in(2,3,4) for j in(1,3)],0)-BD[g].B['haR'])] for g in 'mf'};print('GRIP',an['grip'],{g:BD[g].J['finger3-2.L'][0]-BD[g].B['haR'] for g in 'mf'},{g:BD[g].J['finger1-3.L'][0]-BD[g].B['haR'] for g in 'mf'});pickle.dump(an,open(T+'/out/anim.pkl','wb'))
pickle.dump(DB,open(T+'/out/orang.pkl','wb'));pickle.dump(MO,open(T+'/morph.pk','wb'));print('mesh',len(DB),sum(len(v[1]) for v in DB.values()))

pickle.dump({k:R[k] for k in('helai','cepak')},open(T+'/rect.pkl','wb'));exec(open('rambut.py').read())
