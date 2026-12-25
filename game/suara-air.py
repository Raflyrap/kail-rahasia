# racik ulang suara air dan gulungan: rekaman CC0 asli berlapis + gelembung (rumus Minnaert) + tetesan
import numpy as np,json,subprocess,glob
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,sosfiltfilt,resample
T='/tmp/claude-0/s/133060213620/scratchpad/';R=T+'au/free-sfx-library.git_/sounds/lavender-cc0-sounds/';SR=32000;g=np.random.default_rng(21);PI=np.pi;H='/home/user/mancing/'
def rd(p,ss=0,t=None,sp=1):
    p=(glob.glob(R+p) or [p])[0];a=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',p,'-ac','1','-ar',str(int(SR/sp)),'-f','f32le','-'];return np.frombuffer(subprocess.run(a,capture_output=True,check=True).stdout,np.float32).astype(float)
def fil(y,lo=None,hi=None,o=2):
    if lo:y=sosfilt(butter(o,lo,'hp',fs=SR,output='sos'),y)
    if hi:y=sosfilt(butter(o,hi,'lp',fs=SR,output='sos'),y)
    return y
def pot(y,th=.03):
    i=np.where(abs(y)>abs(y).max()*th)[0];y=y[max(0,i[0]-40):].copy();y[:20]*=np.linspace(0,1,20);return y/abs(y).max()
class K:
    def __init__(s,d):s.y=np.zeros(int(d*SR))
    def add(s,t,x,a=1):
        i=int(t*SR);n=min(len(x),len(s.y)-i)
        if n>0:s.y[i:i+n]+=x[:n]*a
        return s
def gel(f,d,naik=.35):   # satu gelembung udara di air: nada pendek yang naik terus padam
    n=int(d*5*SR);t=np.arange(n)/SR;e=np.exp(-t/d);ph=2*PI*np.cumsum(f*(1+naik*t/(d*5)*2.2))/SR;return np.sin(ph)*e*np.minimum(1,t/.0012)
def rintik(k,t0,t1,n,f0,f1,a,p=1.6):  # tetesan jatuh balik ke air, makin jarang
    for _ in range(n):
        t=t0+(t1-t0)*g.random()**p;f=f0*(f1/f0)**g.random();k.add(t,gel(f,.004+3.2/f*(1+g.random()),.2+.5*g.random()),a*(.25+.75*g.random()**2)*(1-.75*(t-t0)/(t1-t0)))
def buih(d,tau,lo,hi,at=.004,geser=0):  # desis buih dari rekaman air mengalir, bukan noise mentah
    n=int(d*SR);s=int((8+geser)*SR);x=AR[s:s+n];x=fil(x,lo,hi);t=np.arange(n)/SR;return x/np.sqrt((x**2).mean())*.22*np.minimum(1,t/at)*np.exp(-t/tau)
def ruang(y,a=.10):    # pantulan pendek permukaan air dan udara terbuka
    n=int(.28*SR);h=fil(g.normal(size=n)*np.exp(-np.arange(n)/SR/.07),200,2600);h/=np.sqrt((h**2).sum());w=np.convolve(y,h)[:len(y)];return y+a*w
def nrm(y,rms,pk=.88,fo=.12):
    y=fil(y,35);e=np.sqrt(np.convolve(y**2,np.ones(640)/640,'same'));r=np.sqrt((e[e>e.max()*.25]**2).mean());y=y*10**(rms/20)/r;m=abs(y).max()
    if m>pk:y=np.where(abs(y)>pk*.6,np.sign(y)*(pk*.6+pk*.4*np.tanh((abs(y)-pk*.6)/(pk*.4))),y)
    n=int(fo*SR);y[-n:]*=np.cos(np.linspace(0,PI/2,n))**2;return y
AR=rd(T+'au/omarchy-ambient.git_/sounds/stream.ogg',ss=40,t=34);S=lambda i,sp=1:pot(rd('40-cc0-water*/splash_%02d.ogg'%i,sp=sp));B2=lambda i,sp=1:pot(rd('100-CC0-SFX/splash_%02d.ogg'%i,sp=sp))
P={}
# pelampung/umpan nyemplung kecil: "plup"
L=[]
for i,(f,s) in enumerate(((330,9),(280,10),(385,14),(305,12))):
    k=K(.95);k.add(0,fil(S(s,1.1),500,9000),.30).add(.018,gel(f,.030,.55),.62).add(.060+.01*i,gel(f*1.42,.016,.6),.26).add(.012,buih(.5,.09,900,9000,geser=i),.45);rintik(k,.10,.75,9,900,2600,.085);L.append(nrm(ruang(k.y,.08),-19))
P['plung']=L
# cipratan sedang: ikan ngibas di permukaan
L=[]
for i,(a,b) in enumerate(((2,6),(13,15),(6,3),(3,13),(15,2),(8,12))):
    k=K(1.25);k.add(0,S(a,.92+.05*(i%3)),.55).add(.035+.02*(i%2),S(b,1.08),.34).add(0,buih(1.1,.17+.03*(i%3),500,10500,.010,i*1.7),.42);k.add(.03,gel(190+22*i,.028,.4),.22);rintik(k,.08,1.05,26,800,3800,.095);L.append(nrm(ruang(k.y,.10),-20))
P['cipak']=L
# byur besar: hantaman badan, kolom air naik, hujan butiran jatuh balik
L=[]
for i,(a,b,c) in enumerate(((4,7,1),(5,11,4),(7,1,5),(11,4,7))):
    k=K(2.5);n=int(.4*SR);t=np.arange(n)/SR;th=fil(g.normal(size=n),45,210,2);th/=abs(th).max();k.add(0,th*np.exp(-t/.085)*np.minimum(1,t/.004),.85)
    k.add(0,S(a,.74),.62).add(.05,S(b,.86),.50).add(.15,S(c,.97),.30).add(.01,B2(1+i%2,.85),.35);k.add(0,buih(2.4,.42,240,9500,.03,i*3),.55);k.add(.16,buih(2.2,.62,1500,12000,.20,9+i*2),.42)
    for j in range(7):k.add(.05+.09*j*g.random()+.03*j,gel(95+130*g.random(),.045,.35),.20)
    rintik(k,.25,2.2,80,700,4200,.10,1.3);L.append(nrm(ruang(k.y,.14),-16,fo=.4))
P['byur']=L
L=[]
for f in(620,820,1040):
    k=K(.42);k.add(.002,gel(f,.011,.6),.8).add(.055,gel(f*1.5,.007,.5),.32).add(0,buih(.2,.012,2500,12000),.10);L.append(nrm(ruang(k.y,.10),-24,fo=.08))
P['tetes']=L
# air kebelah senar dan badan ikan selama ditarik: bersambung mulus
def putar(x,n,x0=.35):
    m=int(x0*SR);y=x[:n+m].copy();w=np.linspace(0,1,m);y[:m]=y[:m]*np.sqrt(w)+y[n:n+m]*np.sqrt(1-w);return y[:n]
n=int(4*SR);x=fil(AR[2*SR:],170,8500)[:n+SR];lp=pot(rd('100-cc0-sfx-2/sfx100v2_loop_water_02.ogg'),.001);lp=fil(np.tile(lp,2),250,7000)[:len(x)];x=x/np.sqrt((x**2).mean())+.55*lp/np.sqrt((lp**2).mean())
P['arus']=[nrm(putar(x,n),-21,fo=1e-4)]
# ----- gulungan pancing: gigi pinion halus + ayunan engkol + desis senar basah di kumparan
def butir(pat,pj,lo):
    G=[]
    for p in sorted(glob.glob(R+pat)):
        y=fil(rd(p.replace('[','[[]') if 0 else p),lo);e=np.sqrt(np.convolve(y**2,np.ones(64)/64,'same'));i=0
        while i<len(e):
            if e[i]>e.max()*.28:
                j=i+np.argmax(e[i:i+240]);s=max(0,j-50);q=y[s:s+pj].copy()
                if len(q)==pj:q/=abs(q).max();q[:14]*=np.linspace(0,1,14);q*=np.exp(-np.arange(pj)/(pj/4.2));G.append(q)
                i=j+800
            else:i+=1
    return G
GM=butir('bb - Smol*/Ratchet Muted*',620,500);GH=butir('bb - Smol*/Ratchet Harsh*',460,900);print(len(GM),len(GH))
def lingkar(y,n):return y[n:2*n]
def mesin(sec,putarn,gigi,G,jit,var,lo,hi,desis,dengung):
    n=int(sec*SR);y=np.zeros(3*n);N=int(putarn*gigi);W=1-var*g.random(gigi);ix=g.integers(0,len(G),gigi);u=np.arange(n)/n*putarn*2*PI;ay=.80+.20*np.sin(u)+.07*np.sin(2*u+1)
    for k in range(N):
        s=int((k+jit*g.normal())*n/N);q=G[ix[k%gigi]]*W[k%gigi]*(1-.18*g.random())*ay[min(n-1,max(0,s))]
        for r in range(3):
            i=s+r*n
            if i>=0 and i+len(q)<3*n:y[i:i+len(q)]+=q
    y=lingkar(fil(y,lo,hi),n);y/=np.sqrt((y**2).mean())
    d=np.tile(fil(AR[6*SR:6*SR+n+SR],1800,7500),1);d=putar(d,n,.3);d/=np.sqrt((d**2).mean());f=round(N/sec*sec)/sec
    t=np.arange(n)/SR;w=np.sin(2*PI*f*2*t+.35*np.sin(u))+.5*np.sin(2*PI*f*3*t+.5*np.sin(u+1));return y+desis*d*(ay**2)+dengung*w*ay
P['gulung']=[nrm(mesin(2.0,4,17,GM,.035,.40,260,5200,.24,.10),-22,fo=1e-4)]
P['seret']=[nrm(mesin(1.5,3,37,GH,.045,.30,700,8200,.30,.05),-23,fo=1e-4)]
# senar meluncur keluar waktu dilempar: desis menurun + klik makin jarang
k=K(1.35);n=int(1.25*SR);t=np.arange(n)/SR;d=AR[12*SR:12*SR+n];a=fil(d,2600,11000);b=fil(d,900,4200);m=np.clip(t/.7,0,1);a=(a/np.sqrt((a**2).mean())*(1-m)+b/np.sqrt((b**2).mean())*m)*.2*np.minimum(1,t/.05)*np.exp(-t/.42);k.add(0,a,1);q=0
while q<1.1:k.add(q,GM[g.integers(0,len(GM))],.16*(1-q/1.25)*(.5+.5*g.random()));q+=1/(62*(1-q/1.25)**1.2+9)*(1+.1*g.normal())
P['ulur']=[nrm(k.y,-25,fo=.3)]
# engkol dibalik, bail nutup: "klek"
k=K(.3);k.add(0,pot(rd('bb - Smol*/Click Button 2.wav'))[:int(.2*SR)],.8).add(.055,GM[1],.45).add(.095,GM[3],.3);P['klek']=[nrm(k.y,-22,fo=.05)]
# ----- susun: yang lama dipakai lagi, yang di atas diganti
_,W=wavfile.read(T+'sfx_v37.wav');W=W/32767.;old=json.load(open(T+'sprite_v37.json'));man={};buf=[np.zeros(320)];o=320
for key,Lx in [(q,P.get(q)) for q in old]+[(q,P[q]) for q in P if q not in old]:
    if Lx is None:Lx=[W[int(round(a*SR)):int(round(a*SR))+int(round(d*SR))] for a,d in old[key]]
    man[key]=[]
    for y in Lx:man[key].append([round(o/SR,6),round(len(y)/SR,6)]);buf+=[y,np.zeros(640)];o+=len(y)+640
y=np.concatenate(buf);wavfile.write(H+'suara/sfx2.wav',SR,(np.clip(y,-1,1)*32767).astype(np.int16));json.dump(man,open(H+'sprite.json','w'),separators=(',',':'));print(round(o/SR,1),'dtk',len(y)*2//1024,'KB')
# gambar buat dicek mata
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as M
f,A=M.subplots(3,6,figsize=(18,8))
for j,(n_,y) in enumerate([('plung',P['plung'][0]),('cipak',P['cipak'][0]),('byur',P['byur'][0]),('tetes',P['tetes'][0]),('gulung',P['gulung'][0]),('seret',P['seret'][0]),('ulur',P['ulur'][0]),('arus',P['arus'][0]),('klek',P['klek'][0])]):
    a=A[j//6*1][j%6] if j<6 else A[1][j-6];a.specgram(y+1e-9*g.normal(size=len(y)),512,SR,noverlap=384,vmin=-130,vmax=-40);a.set_title(n_)
for j,q in enumerate(['plung','cipak','byur','gulung','seret','ulur']):
    a,d=old[q][0];x=W[int(a*SR):int((a+d)*SR)];A[2][j].specgram(x+1e-9*g.normal(size=len(x)),512,SR,noverlap=384,vmin=-130,vmax=-40);A[2][j].set_title('LAMA '+q)
M.tight_layout();M.savefig(T+'k/spek.png',dpi=60)
