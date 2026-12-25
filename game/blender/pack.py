# gabung semua mesh hasil Blender jadi satu paket kecil
import pickle,glob,json,gzip,base64,numpy as np,sys,os
O='/tmp/claude-0/s/133060213620/scratchpad/out';H={'m':{},'a':None};st={k:[] for k in['p','n','c','x','i','j','w','u','m']};nv=nf=ns=0
for f in sorted(glob.glob(O+'/*.pkl')):
    if f.endswith('anim.pkl'):H['a']=pickle.load(open(f,'rb'));continue
    for k,(X,F) in pickle.load(open(f,'rb')).items():
        if k.startswith('cloud'):continue
        assert len(X)<65536 and k not in H['m'],('dobel atau kegedean',k)
        lo,hi=X[:,:3].min(0),X[:,:3].max(0);c=(lo+hi)/2;s=float(max((hi-lo).max()/2,1e-6));q=np.round((X[:,:3]-c)/s*32000).astype(np.int16);sk=X.shape[1]>11
        H['m'][k]=[len(X),len(F),round(s,5),[round(float(v),5) for v in c],int(sk)]
        d=np.diff(np.r_[np.zeros((1,3),np.int16),q],axis=0).astype(np.int16);z=((d.astype(np.int32)<<1)^(d.astype(np.int32)>>31)).astype(np.uint32)&0xffff
        st['p']+=[(z&255).astype(np.uint8).T.ravel(),(z>>8).astype(np.uint8).T.ravel()];st['n'].append(np.round(X[:,3:6]*127).astype(np.int8).T.ravel());st['c'].append(np.round(X[:,6:9]*255).clip(0,255).astype(np.uint8).T.ravel());st['x'].append(np.round(X[:,9:11]*127).clip(0,255).astype(np.uint8).T.ravel())
        # indeks: jarak dari titik tertinggi yang sudah muncul
        fl=F.ravel().astype(np.int64);hw=np.maximum.accumulate(np.r_[-1,fl])[:-1]+1;e=(hw-fl).astype(np.uint16);st['i']+=[(e&255).astype(np.uint8),(e>>8).astype(np.uint8)]
        if X.shape[1]>19:H['m'][k][4]=2;u=np.round(X[:,19:21]*65535).clip(0,65535).astype(np.uint16);du=np.diff(np.r_[np.zeros((1,2),np.uint16),u].astype(np.int32),axis=0).astype(np.int16).astype(np.int32);zu=((du<<1)^(du>>31)).astype(np.uint32)&0xffff;st['u']+=[(zu&255).astype(np.uint8).T.ravel(),(zu>>8).astype(np.uint8).T.ravel()]
        if sk:st['j'].append(X[:,11:15].astype(np.uint8).ravel());st['w'].append(np.round(X[:,15:19]*255).astype(np.uint8).ravel());ns+=1
MO=pickle.load(open('/tmp/claude-0/s/133060213620/scratchpad/morph.pk','rb'));H['mo']={}
for k,D in MO.items():s=float(np.abs(D).max());H['mo'][k]=round(s,6);st['m'].append(np.round(D/s*127).astype(np.int8).ravel())
B=b'';H['o']={}
for k,l in st.items():
    b=b''.join(a.tobytes() for a in l);H['o'][k]=len(B);B+=b
h=json.dumps(H,separators=(',',':')).encode();raw=len(h).to_bytes(4,'little')+h+B;g=gzip.compress(raw,9);open('/home/user/mancing/models.b64','w').write(base64.b64encode(g).decode());print('mesh',len(H['m']),'titik',sum(v[0] for v in H['m'].values()),'mentah',len(raw)//1024,'KB, paket',len(g)//1024,'KB')
