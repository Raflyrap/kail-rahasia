# contoh warna: python3 pratinjau.py out jenis...
import sys,numpy as np;from PIL import Image
h=lambda c:np.array([int(c[i:i+2],16)/255 for i in(1,3,5)])
SK=dict(cerah=('#2f9fe6','#c9f1f5','#fff4dc'),kabut=('#5d7f93','#d3e0dc','#fff0d8'),senja=('#4a2242','#ff9a5c','#ffb48a'),malam=('#0b1040','#5b4aa8','#9fb4ff'),hujan=('#4b6572','#a9bac1','#ffffff'),badai=('#1d232b','#4d565f','#cfd8e0'))
I=[]
for k in sys.argv[2:]:
    O=np.load(f'/tmp/claude-0/s/133060213620/scratchpad/aw_{k}.npy')/255.;H,W=O.shape[:2];a,b,s=map(h,SK[k]);O=O[:, :W//2];v=1-(np.arange(H)+.5)/H;d=np.sin(np.pi/2*v**1.7);t=np.clip(d/.55,0,1);t=(t*t*(3-2*t))[:,None,None];sky=b*(1-t)+a*t
    c=(a*.5+b*.5)*(.42+.62*O[...,1:2])+s*O[...,:1]*.62;c=c/(1+np.maximum(c-.8,0));c=b*(1-O[...,2:3])+c*O[...,2:3];r=sky*(1-O[...,3:])+c*O[...,3:];I.append(Image.fromarray((r.clip(0,1)*255).astype(np.uint8)).resize((1600,400)))
C=Image.new('RGB',(1600,400*len(I)));[C.paste(m,(0,400*i)) for i,m in enumerate(I)];C.save(sys.argv[1])
