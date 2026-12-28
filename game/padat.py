#!/usr/bin/env python3
"""Madetin paket model: bagian yang kembar disimpan sekali, posisi dibuletin ke ketelitian yang masih nggak kelihatan bedanya,
dan ikan dasar dipisah ke ikan/dasar.txt biar nggak ikut diunduh di awal. Aman dijalanin ulang (paket yang udah padat dilewat).
Jalanin abis blender/pack.py, sebelum lod.cjs."""
import base64,gzip,json,os,sys,hashlib,zlib
import numpy as np
from concurrent.futures import ProcessPoolExecutor
try:
    from zopfli import gzip as zg
    mampat=lambda b:zg.compress(b,numiterations=3)
except ImportError:mampat=lambda b:gzip.compress(b,9)
A=os.path.dirname(os.path.abspath(__file__));AWAL={'f0','f5','f7','f31'}# empat ikan ini jadi pengganti sementara selagi paketnya dimuat
z=lambda b:len(zlib.compress(b,6))
def buka(f):
    d=gzip.decompress(base64.b64decode(open(f).read()));n=int.from_bytes(d[:4],'little');return json.loads(d[4:4+n]),d[4+n:]
def urai(H,D):
    o=dict(H['o']);M={}
    for k,(a,f,sc,c,sk) in H['m'].items():
        s={}
        for t,l in[('p',6*a),('n',3*a),('c',3*a),('x',2*a),('i',6*f)]+([('j',4*a),('w',4*a)] if sk else [])+([('u',4*a)] if sk==2 else []):s[t]=D[o[t]:o[t]+l];o[t]+=l
        if k in H.get('mo',{}):s['m']=D[o['m']:o['m']+36*a];o['m']+=36*a
        M[k]=([a,f,sc,c,sk],s)
    return M
def urai2(H,D):# kebalikannya rakit(): paket yang udah padat dibalikin ke bentuk mentah
    o=dict(H['o']);M={}
    for k,h in H['m'].items():
        a,f,sc,c,sk=h[:5];rf,dl=(h[5],h[6]) if len(h)>5 else({},'');s={}
        for t,l in[('p',6*a),('n',3*a),('c',3*a),('x',2*a),('i',6*f)]+([('j',4*a),('w',4*a)] if sk else [])+([('u',4*a)] if sk==2 else []):
            if t in rf:s[t]=M[rf[t]][1][t];continue
            b=D[o[t]:o[t]+l];o[t]+=l;s[t]=np.cumsum(np.frombuffer(b,np.uint8).reshape(3,a),1,dtype=np.uint8).tobytes() if t in dl else b
        if k in H.get('mo',{}):s['m']=D[o['m']:o['m']+36*a];o['m']+=36*a
        M[k]=([a,f,sc,c,sk],s)
    return M
def bulat(b,n,q):# posisi: beda antar titik, dibuletin ke kelipatan q
    lo=np.frombuffer(b[:3*n],np.uint8).astype(np.int64);hi=np.frombuffer(b[3*n:],np.uint8).astype(np.int64);v=(lo|hi<<8).reshape(3,n);v=(v>>1)^-(v&1)
    v=(np.cumsum(v,1)+32768)%65536-32768;v=np.round(v/q).astype(np.int64)*q;d=np.diff(v,axis=1,prepend=0);d=(d+32768)%65536-32768;e=((d<<1)^(d>>63))&65535
    return (e&255).astype(np.uint8).tobytes()+(e>>8).astype(np.uint8).tobytes()
def rakit(M,extra):
    B={t:[] for t in'pncxijwum'};P={t:0 for t in B};H={};seen={}
    for k,(h,s) in M.items():
        a,f,sc,c,sk=h;r={};dl=''
        for t,b in s.items():
            if t=='m':B[t].append(b);continue
            if t=='p':b=bulat(b,a,4 if sk else 8)
            if t in'nc':
                e=np.diff(np.frombuffer(b,np.uint8).reshape(3,a),axis=1,prepend=np.uint8(0)).tobytes()
                if z(e)<z(b)*.985:b=e;dl+=t
            q=(t,t in dl,hashlib.md5(b).digest())
            if q in seen and len(b)>64:r[t]=seen[q]
            else:seen[q]=k;B[t].append(b)
        H[k]=h+([r,dl] if r or dl else [])
    o={};n=0
    for t in B:o[t]=n;n+=sum(map(len,B[t]))
    X={'m':H,'o':o,'v':2,**extra};j=json.dumps(X,separators=(',',':')).encode();j+=b' '*(-(len(j)+4)%4)
    return base64.b64encode(mampat(len(j).to_bytes(4,'little')+j+b''.join(b for t in B for b in B[t]))).decode()
def satu(a):
    f,M,x=a;t=rakit(M,x);open(f,'w').write(t);return os.path.basename(f),len(t)*3//4096
if __name__=='__main__':
    K=[];p=lambda*a:os.path.join(A,*a);H,D=buka(p('models.b64'))
    if H.get('v')!=2:
        M=urai(H,D);ik=lambda k:k[0]=='f' and k[1:].isdigit() and k not in AWAL
        K+=[(p('models.b64'),{k:v for k,v in M.items() if not ik(k)},{'a':H['a'],'mo':H['mo']}),(p('ikan','dasar.txt'),{k:v for k,v in M.items() if ik(k)},{})]
    for i in range(4):
        H,D=buka(p('ikan',f'laut{i}.txt'))
        if H.get('v')!=2:K.append((p('ikan',f'laut{i}.txt'),urai(H,D),{}))
    with ProcessPoolExecutor(4) as e:
        for n,k in e.map(satu,K):print(n,k,'KB')
