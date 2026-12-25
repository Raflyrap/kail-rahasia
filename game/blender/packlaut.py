# bungkus ikan laut jadi 4 paket (satu per pulau) dan tulis daftar ikannya buat game
import sys;sys.path.insert(0,'/home/user/mancing/blender')
from jenis import *;import os
import pickle,glob,json,gzip,base64,numpy as np
D={}
for f in glob.glob('/tmp/claude-0/s/133060213620/scratchpad/out/laut/*.pkl'):D.update(pickle.load(open(f,'rb')))
assert len(D)==136,len(D)
for p in range(4):
    H={'m':{}};st={k:[] for k in'pncxi'}
    for n in range(50+34*p,84+34*p):
        X,F=D[f'f{n}'];assert len(X)<65536;lo,hi=X[:,:3].min(0),X[:,:3].max(0);c=(lo+hi)/2;s=float((hi-lo).max()/2);q=np.round((X[:,:3]-c)/s*32000).astype(np.int16);H['m'][f'f{n}']=[len(X),len(F),round(s,5),[round(float(v),5) for v in c],0]
        d=np.diff(np.r_[np.zeros((1,3),np.int16),q],axis=0).astype(np.int16).astype(np.int32);z=((d<<1)^(d>>31)).astype(np.uint32)&0xffff
        st['p']+=[(z&255).astype(np.uint8).T.ravel(),(z>>8).astype(np.uint8).T.ravel()];st['n'].append(np.round(X[:,3:6]*127).astype(np.int8).T.ravel());st['c'].append(np.round(X[:,6:9]*255).clip(0,255).astype(np.uint8).T.ravel());st['x'].append(np.round(X[:,9:11]*127).clip(0,255).astype(np.uint8).T.ravel())
        fl=F.ravel().astype(np.int64);hw=np.maximum.accumulate(np.r_[-1,fl])[:-1]+1;e=(hw-fl).astype(np.uint16);st['i']+=[(e&255).astype(np.uint8),(e>>8).astype(np.uint8)]
    B=b'';H['o']={}
    for k,l in st.items():H['o'][k]=len(B);B+=b''.join(a.tobytes() for a in l)
    h=json.dumps(H,separators=(',',':')).encode();g=gzip.compress(len(h).to_bytes(4,'little')+h+B,9);os.makedirs('/home/user/mancing/ikan',exist_ok=True);open(f'/home/user/mancing/ikan/laut{p}.txt','w').write(base64.b64encode(g).decode());print(p,'titik',sum(v[0] for v in H['m'].values()),len(g)//1024,'KB')
L=[[[n,r,sh,lo,hi] for n,r,lo,hi,f,sh in Q[34*p:34*p+34]] for p in range(4)]
open('/home/user/mancing/ikanlaut.js','w').write('// ditulis otomatis oleh blender/packlaut.py: ikan laut tambahan tiap pulau [nama,kelangkaan,bentuk,berat min,berat max]\nconst LAUT='+json.dumps(L,ensure_ascii=False,separators=(',',':'))+';\n')
