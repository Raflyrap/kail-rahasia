# potong deburan ombak satu-satu dari rekaman CC0, plus hantaman rendah buat ombak gede -> suara/debur.mp3
import numpy as np,json,subprocess
from scipy.signal import butter,sosfilt
T='/tmp/claude-0/s/133060213620/scratchpad/';SR=32000;g=np.random.default_rng(4)
y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',T+'au/omarchy-ambient.git_/sounds/waves.ogg','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
f=lambda x,a,b:sosfilt(butter(2,[a,b],'bp',fs=SR,output='sos'),x);h=SR//10;e=np.array([np.sqrt((y[i:i+h]**2).mean()) for i in range(0,len(y)-h,h)]);e=np.convolve(e,np.ones(7)/7,'same');db=20*np.log10(e+1e-9)
C=[]
for i in range(25,len(db)-45):
    if db[i]==db[i-20:i+21].max():
        a=i-25+int(np.argmin(db[i-25:i]));b=i+8+int(np.argmin(db[i+8:i+45]));C.append((db[i],db[i]-max(db[a],db[b]),a,i,b))
C.sort(key=lambda c:-(c[0]+c[1]*.8));big=[c for c in C if c[3]-c[2]>8][:4];sm=sorted([c for c in C if c not in big and -23<c[0]<-18 and c[1]>4],key=lambda c:-c[1])[:4];print('gede',big,'\nkecil',sm)
out=[];sp={'g':[],'k':[]};t=0
def tambah(k,c,D,rms):
    global t
    p=c[3]*h+h//2;pre=int((1.5 if k=='g' else 1.0)*SR);a=max(0,p-pre);n=int(D*SR);x=y[a:a+n].copy();tt=(np.arange(n)-pre)/SR
    x=f(x,60,13000);w=np.where(tt<0,np.exp(tt*(1.7 if k=='g' else 2.6)),np.exp(-np.maximum(0,tt-.35)*(.75 if k=='g' else 1.1)));x*=w
    if k=='g':
        th=f(g.normal(size=n),38,150);th/=abs(th).max();x/=np.sqrt((x**2).mean())/.1;x+=th*np.where(tt<0,np.exp(tt*7),np.exp(-np.maximum(tt,0)*2.2))*.42
    x*=np.minimum(1,np.arange(n)/(.25*SR))*np.minimum(1,(n-np.arange(n))/(.9*SR));r=np.sqrt((x[pre-SR//4:pre+SR//2]**2).mean());x*=10**(rms/20)/r;m=.62;x=np.where(abs(x)>m,np.sign(x)*(m+(.93-m)*np.tanh((abs(x)-m)/(.93-m))),x)
    out.append(np.r_[x,np.zeros(int(.12*SR))]);sp[k].append([round(t,3),D,round(pre/SR,2)]);t+=D+.12
for c in big:tambah('g',c,6.2,-13)
for c in sm:tambah('k',c,4.0,-17)
z=np.concatenate(out);print('puncak',abs(z).max(),'detik',len(z)/SR);subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','96k','suara/debur.mp3'],input=z.astype(np.float32).tobytes(),check=True);json.dump(sp,open('debur.json','w'));print(sp)
