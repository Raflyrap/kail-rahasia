# suara khas Joran Rahasia: kaca/kristal hasil hitungan sendiri (parsial lonceng kaca + desir), tanpa rekaman orang
import numpy as np,json
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,fftconvolve
SR=32000;g=np.random.default_rng(77);PI=np.pi;H='/home/user/mancing/'
def fil(y,lo=None,hi=None):
    if lo:y=sosfilt(butter(2,lo,'hp',fs=SR,output='sos'),y)
    if hi:y=sosfilt(butter(2,hi,'lp',fs=SR,output='sos'),y)
    return y
def ting(f,d,k=1.):  # gelas dipukul: parsial tak harmonis, yang tinggi mati duluan, dua nada berdekatan biar berdenyut
    t=np.arange(int(d*SR))/SR;y=0
    for r,a,q in[(1,1,1),(2.32,.42,.62),(4.25,.2,.36),(6.63,.09,.2)]:
        if f*r<14500:
            for b in(-1.1,1.1):y=y+a*.5*np.sin(2*PI*(f*r+b*r**.5)*t+g.uniform(0,6))*np.exp(-t*5.2/(d*q))
    y+=.10*k*fil(g.normal(size=len(t)),5000)*np.exp(-t*160);n=int(.0025*SR);y[:n]*=np.linspace(0,1,n);m=int(.04*SR);y[-m:]*=np.linspace(1,0,m)**2;return y
def sapu(d,f0,f1,p,bw=.5):  # desir udara dengan pusat nada yang naik/turun
    n=int(d*SR);w=g.normal(size=n);o=np.zeros(n);B=256;e=np.hanning(B*2)
    for i in range(0,n-B*2,B):
        k=i/n;f=f0*(f1/f0)**k;S=np.fft.rfft(w[i:i+B*2]*e);h=np.fft.rfftfreq(B*2,1/SR);o[i:i+B*2]+=np.fft.irfft(S*np.exp(-(np.log2((h+1)/f)/bw)**2))
    k=np.linspace(0,1,n);return o/abs(o).max()*np.minimum(k/p,1)**2*np.minimum((1-k)/(1-p),1)**1.6
IR=(lambda t:fil(g.normal(size=len(t))*np.exp(-t*5.5),700,7500))(np.arange(int(1.1*SR))/SR);IR/=np.sqrt((IR**2).sum())
def ruang(y,m=.22,ek=.7):
    y=np.concatenate([y,np.zeros(int(ek*SR))]);w=fftconvolve(y,IR)[:len(y)];y=y+m*w;n=int(.25*SR);y[-n:]*=np.linspace(1,0,n)**2;return y
def taruh(d,L):
    o=np.zeros(int(d*SR))
    for t,y,a in L:
        i=int(t*SR);y=y[:len(o)-i];o[i:i+len(y)]+=y*a
    return o
nrm=lambda y,p=.8:y/abs(y).max()*p
D=[587.33,659.26,880.,987.77,1174.66,1318.5,1760.,1975.5,2349.3,2637.]
P={}
# muter: desir dua putaran makin naik, kristal berjatuhan naik tangga nada
P['putar']=[nrm(ruang(taruh(1.3,[(0,sapu(.55,350,1500,.6),.5),(.34,sapu(.62,500,3200,.7),.75)]+[(.08+.085*i,ting(D[i],.55),.10+.018*i) for i in range(9)]),.25,.5))]
# lepas: hentakan kaca + ekor berkilau
P['lepas']=[nrm(ruang(taruh(1.1,[(0,sapu(.42,2600,600,.12),.8),(.0,ting(587.33,1.),.35),(.012,ting(880,.95),.3),(.03,ting(1174.66,.9),.26)]+[(.1+.045*i+g.uniform(0,.02),ting(g.choice(D[4:]),.35),.09) for i in range(9)]),.3))]
P['plung']=[nrm(ruang(taruh(1.1,[(0,ting(f,1.),.5),(.07,ting(f*1.5,.9),.3),(.15,ting(f*2,.8),.2)]+[(.22+.06*i,ting(g.choice(D[5:]),.3),.06) for i in range(5)]),.3),.7) for f in(440.,493.88)]
P['denting']=[nrm(ting(f,.42,.6),.7) for f in D[:8]]
P['gigit']=[nrm(ruang(taruh(.7,[(0,ting(1174.66,.4),.5),(.09,ting(1760,.5),.6),(.0,sapu(.3,900,2800,.4),.25)]),.25,.45))]
P['dapat']=[nrm(ruang(taruh(1.7,[(.075*i,ting(f,1.2),.4-.02*i) for i,f in enumerate([587.33,739.99,880,1174.66,1479.98,1760,2349.3])]+[(.55,sapu(.8,1500,6500,.3),.12)]+[(.6+.05*i,ting(g.choice(D[6:]),.3),.05) for i in range(12)]),.3))]
P['ulur']=[nrm(ruang(taruh(.75,[(.055*i,ting(D[7-i],.4),.3) for i in range(6)]+[(0,sapu(.55,3000,900,.2),.3)]),.25,.4),.7)]
man={};buf=[np.zeros(320)];o=320
for k,L in P.items():
    man[k]=[]
    for y in L:man[k].append([round(o/SR,6),round(len(y)/SR,6)]);buf+=[y,np.zeros(640)];o+=len(y)+640
y=np.concatenate(buf);wavfile.write(H+'suara/kristal.wav',SR,(np.clip(y,-1,1)*32767).astype(np.int16));json.dump(man,open(H+'kristal.json','w'),separators=(',',':'));print(round(o/SR,1),'dtk',len(y)*2//1024,'KB',{k:round(len(v[0])/SR,2) for k,v in P.items()})
