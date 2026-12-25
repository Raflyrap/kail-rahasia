    # aksesoris lama dipas ke badan baru (dijalankan di dalam bangun.py)
if 1:
    OLD={}
    for f in glob.glob(T+'/out/lama/*.pkl'):OLD.update(pickle.load(open(f,'rb')))
    hv=P[:NB][hw[:NB]>.9];hx=np.percentile(np.abs(hv[(hv[:,1]>b.J['eye.L'][0][1]+.03)][:,0]),99.5);top_=hv[:,1].max();sk_=hv[hv[:,1]>b.J['eye.L'][0][1]+.05];zc=(sk_[:,2].min()+sk_[:,2].max())/2;hz=(sk_[:,2].max()-sk_[:,2].min())/2;ey=b.J['eye.L'][0];print(g,'kepala',hx,hz,top_,zc,ey)
    nk=P[:NB][np.abs(P[:NB,1]-(kn-.05))<.03];nk=nk[np.abs(nk[:,0])<.2];bk=P[:NB][(np.abs(P[:NB,1]-J_['pack'][1])<.12)&(np.abs(P[:NB,0])<.15)][:,2].min();fr=lambda y:P[:NB][(np.abs(P[:NB,1]-y)<.05)&(np.abs(P[:NB,0])<.16)][:,2].max()
    for k,(X,F) in OLD.items():
        s=k[:2]
        if s not in('tp','ts','tg','kc','lh') or (len(k)>3 and k[3]!=g):continue
        Q=X[:,:3].astype(float).copy();Nn=X[:,3:6].copy();W_=np.zeros((len(X),21));bn=None
        if s=='tp':
            z=1.13;S3=np.array([hx*z/.468,(top_-ey[1]+.07)/.62*1.02,hz*z/.46]);
            # rim: tinggi pinggir topi dari mata, r0: posisi pinggirnya sekarang, sy: tinggi topi, a: miring ke belakang
            r0,rim,sy,a={'0m':(.147,.078,.95,.09),'0f':(.138,.075,.85,.1),'1':(.08,.045,.8,.09),'2':(.155,.082,.9,.1),'3':(.12,.085,.9,.24),'4':(.18,.085,.85,.1)}[k[2:]]
            Q=(Q-[0,2.02,-.025])*S3*[.97,1,.99]-[0,.005,0];Q[:,1]=(Q[:,1]-r0)*sy;R_=np.array([[1,0,0],[0,np.cos(a),np.sin(a)],[0,-np.sin(a),np.cos(a)]]);Q=Q@R_.T;Nn=Nn@R_.T;Q=Q+[0,ey[1]+rim,zc];bn='head'
        elif s=='kc':
            sx=ey[0]/.168*.98;Q[:,0]*=np.where(Q[:,2]>.3,sx,(hx+.012)/.47);S3=[1,1,1];Q[:,1]=(Q[:,1]-2.07)*sx*.98+ey[1];Q[:,2]=np.interp(Q[:,2],[-.1,.455,.6],[ey[2]-.24,ey[2]+.062,ey[2]+.11]);bn='head'
        elif s=='tg':
            S3=np.array([.62]*3);w0=np.array([-.46,.86,0]);c0=(Q.min(0)+Q.max(0))/2;c0[1]=Q[:,1].mean();w1=J_['haL']+(J_['faL']-J_['haL'])*.1;Q=(Q-c0)*S3+w1;bn='haL'
        elif s=='lh':
            S3=np.array([.78,.86,.72]);Q=(Q-[0,1.58,0])*S3+[0,kn-.085,nk[:,2].mean()];bn='chest'
            lo_=Q[:,1]<kn-.13
            if lo_.any():dz=np.interp(Q[:,1],[kn-.55,kn-.35,kn-.13],[fr(kn-.42)+.055,fr(kn-.33)+.05,0]);Q[:,2]=np.where(lo_&(Q[:,2]>0),np.maximum(Q[:,2],dz),Q[:,2])
        elif s=='ts':
            S3=np.array([.62,.72,.62]);Q=(Q-[0,1.5,-.27])*S3+[0,kn-.17,bk-.05];bn='pack'
        col_=X[:,6:9].copy()
        if s=='ts' or k[:3] in('lh0','lh1','lh2'):
            from scipy.spatial import cKDTree
            tb=P[:NB][AW<.5];tn=N[:NB][AW<.5];m_=(X[:,2]>-.2) if s=='ts' else (Q[:,1]<kn-.1)&(Q[:,2]>0);m_&=~((k=='ts4')&(np.abs(X[:,0])>.42))
            if k[:3] in('ts3',):m_&=np.abs(X[:,0])<.36
            _,i_=cKDTree(tb).query(Q);dd=((Q-tb[i_])*tn[i_]).sum(1);lo2,hi2=(.05,.075) if s=='ts' else (.03,.07);nd=lo2+np.clip((dd-dd[m_].min())/(np.ptp(dd[m_])+1e-6),0,1)*(hi2-lo2) if m_.any() else dd;Q=np.where(m_[:,None],Q+tn[i_]*(np.clip(dd,lo2,hi2)-dd)[:,None],Q)
        if int(k[2])<3:
            gy=(col_@[.3,.55,.15])[:,None];col_=(gy+(col_-gy)*(.6 if s in('ts','lh','tp') else .85))*(.8 if s=='ts' else .9)
        W_[:,ID[bn]]=1;x_,y_,w_,h_=R['putih'];j_=np.argsort(-W_,1)[:,:4];q_=np.take_along_axis(W_,j_,1);DB[f'{s}{k[2]}{g}']=[np.hstack([Q,Nn,col_,X[:,9:11],j_,q_,np.tile([x_+w_/2,y_+h_/2],(len(X),1))]).astype(np.float32),F]
