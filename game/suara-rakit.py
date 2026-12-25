import numpy as np,glob,os,subprocess,json
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
R='free-sfx-library.git_/sounds/lavender-cc0-sounds/';SR=32000;rg=np.random.default_rng(7);OUT='/home/user/mancing/suara';os.makedirs(OUT,exist_ok=True)
def rd(p,ch=1,sr=SR,ss=0,t=None,af=None):
    p=(glob.glob(R+glob.escape(p) if not any(c in p for c in'*?') else R+p) or [p])[0]
    a=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',p]+(['-af',af] if af else [])+['-ac',str(ch),'-ar',str(sr),'-f','f32le','-'];y=np.frombuffer(subprocess.run(a,capture_output=True,check=True).stdout,np.float32).astype(float);return y.reshape(-1,ch) if ch>1 else y
def fil(y,lo=None,hi=None):
    if lo:y=sosfilt(butter(2,lo,'hp',fs=SR,output='sos'),y)
    if hi:y=sosfilt(butter(2,hi,'lp',fs=SR,output='sos'),y)
    return y
def trim(y,th=.02,mx=3,fo=.06):
    a=np.abs(y);i=np.where(a>a.max()*th)[0];y=y[max(0,i[0]-60):i[-1]+400][:int(mx*SR)].copy();n=min(len(y)//2,int(fo*SR));y[-n:]*=np.linspace(1,0,n)**1.5;y[:30]*=np.linspace(0,1,30);return y
def nrm(y,rms=-18,pk=.9):
    # samakan keras rata-rata bagian yang bunyi, puncak dijaga
    e=np.sqrt(np.convolve(y**2,np.ones(640)/640,'same'));r=np.sqrt((e[e>e.max()*.2]**2).mean());y=y*10**(rms/20)/r;m=abs(y).max();return np.tanh(y/pk)*pk if m>pk else y
# potongan klik dari rekaman ratchet
def grains(pat,n):
    G=[]
    for p in sorted(glob.glob(R+pat)):
        y=fil(rd(p),300);e=np.sqrt(np.convolve(y**2,np.ones(96)/96,'same'));i=0
        while i<len(e):
            if e[i]>e.max()*.3:
                j=i+np.argmax(e[i:i+320]);s=max(0,j-90);g=y[s:s+1250].copy()
                if len(g)==1250:g/=abs(g).max();g[:20]*=np.linspace(0,1,20);g*=np.exp(-np.arange(1250)/420);G.append(g)
                i=j+1200
            else:i+=1
    print(pat,len(G));return G[:n]
GM=grains('bb - Smol*/Ratchet Muted*',24);GH=grains('bb - Smol*/Ratchet Harsh*',40)
def loopc(G,rate,sec,teeth,jit,lo,hi,var=.35):
    N=int(sec*SR);y=np.zeros(N);n=int(rate*sec)//teeth*teeth;W=1-var*rg.random(teeth);ix=rg.integers(0,len(G),teeth)
    for k in range(n):
        s=int((k+jit*rg.normal())*N/n);g=G[ix[k%teeth]]*W[k%teeth]*(1-.12*rg.random());y[(s+np.arange(len(g)))%N]+=g
    q=fil(np.r_[y,y,y],lo,hi)[N:2*N];return q
def turun(G,sec,r0,r1,hi):
    y=np.zeros(int((sec+.1)*SR));t=0
    while t<sec:
        u=t/sec;g=G[rg.integers(0,len(G))];s=int(t*SR);y[s:s+len(g)]+=g[:len(y)-s]*(.55+.3*rg.random())*np.sin(min(1,u*6+.2)*np.pi/2)*(1-u)**.7;t+=1/(r0+(r1-r0)*u)*(1+.06*rg.normal())
    return fil(y,250,hi)
S='40-cc0-water*/splash_%02d.ogg';K='kenney_impactsounds/Audio/footstep_%s_%03d.ogg';W2='100-cc0-sfx-2/sfx100v2_';RP='kenney_rpgaudio/Audio/'
P={
'gulung':[nrm(loopc(GM,19,2.0,19,.06,350,6500),-21)],
'seret':[nrm(loopc(GH,38,1.5,19,.05,500,7500),-21)],
'ulur':[nrm(turun(GM,1.0,46,14,6000),-24)],
'ayun':[nrm(trim(rd(f'Micro*/Swish {i}.wav')),-20) for i in(1,2,4)],
'plung':[nrm(trim(fil(rd(S%i),120),mx=.9),-17) for i in(9,10,12)],
'cipak':[nrm(trim(fil(rd(S%i),120),mx=1.1),-20) for i in(2,6,13,14,15,3)],
'byur':[nrm(trim(fil(rd(S%i),70),mx=1.4,fo=.25),-15) for i in(4,7,8,11)],
'tetes':[nrm(trim(rd('40-cc0-water*/bubble_0%d.ogg'%i),mx=.5),-22) for i in(1,2)],
'pasir':[nrm(trim(fil(rd(K%(n,i)),90,3800),mx=.22),-22) for n,i in(('grass',0),('grass',1),('grass',2),('grass',3),('carpet',1),('carpet',3))],
'kayu':[nrm(trim(rd(K%('wood',i)),mx=.25),-19) for i in range(5)],
'koin':[nrm(trim(rd(p),mx=1.1),-19) for p in('80-CC0-RPG-SFX/item_coins_01.ogg','80-CC0-RPG-SFX/item_coins_03.ogg',RP+'handleCoins.ogg',RP+'handleCoins2.ogg')],
'kain':[nrm(trim(rd(RP+f'cloth{i}.ogg'),mx=.7),-22) for i in(1,2,3)],
'putus':[nrm(trim(rd('bb - Toolbox*/SNAP.wav'),mx=.6),-19)],
'jepret':[nrm(trim(rd(W2+'switch_01.ogg'),mx=.5),-18)],
'derit':[nrm(trim(rd(RP+f'creak{i}.ogg'),mx=.8),-23) for i in(1,2,3)],
'guntur':[nrm(trim(rd(W2+'thunder_01.ogg'),th=.12,mx=4.6,fo=1.4),-14)],
'desir':[nrm(trim(rd('free-sfx-library.git_/sounds/barty-motion-graphics/whoosh/fs-169867-swoosh.ogg'),mx=2.1,fo=.3),-17)],
}
y=rd('omarchy-ambient.git_/sounds/stream.ogg',ss=12,t=1.1);y=fil(y,150)*np.sin(np.linspace(0,np.pi,len(y)))**1.4;P['dayung']=[nrm(y,-23)]
J=sorted(glob.glob(R+'kenney_musicjingles/**/*[sS][tT][eE][eE][lL]*.ogg',recursive=True))
for p in J:
    y=rd(p);print(os.path.basename(p),round(len(y)/SR,2),'nada akhir naik' if 0 else '')
json.dump([os.path.basename(p) for p in J],open('j.json','w'))
P['steel']=[nrm(trim(rd(J[i]),mx=2.6,fo=.2),-20) for i in(8,10,15,2,13)]
man={};buf=[np.zeros(320)];o=320
for k,L in P.items():
    man[k]=[]
    for y in L:man[k].append([round(o/SR,5),round(len(y)/SR,5)]);buf+=[y,np.zeros(640)];o+=len(y)+640
y=np.concatenate(buf);wavfile.write(OUT+'/sfx.wav',SR,(np.clip(y,-1,1)*32767).astype(np.int16));json.dump(man,open(OUT+'/../sprite.json','w'),separators=(',',':'));print('sprite',round(o/SR,1),'dtk',os.path.getsize(OUT+'/sfx.wav')//1024,'KB')
