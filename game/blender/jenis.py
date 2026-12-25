import sys;sys.path.insert(0,'/home/user/mancing/blender')
from laut import *
Q=[];W_='#ffffff';HT='#15171c'
def J(n,r,lo,hi,f,sh='laut'):Q.append((n,r,lo,hi,f,sh))
def lama(sh,A,B,C,*X):
    def f(i,r):
        while len(FI.FL)<=i:FI.FL.append(None)
        FI.FL[i]=('x',r,sh,A,B,C,1,2,*X);FI.fish(i)
    return f
K_1=(.3,.3)
# =============== PULAU KELAPA: karang tropis
J('Sarden Jawa',0,.05,.3,lambda i,r:pelagis(i,r,'#2f6f96','#eef4f6','#8fa9b5',[blk('#d9b85a',.25,1,.12,.3,hv=.05),ttk('#1d3f55',7,.035,.3,.75,.0,.12)],H=.24,W=.55,ek=(.42,.36,.55),pn=.2,sab=.3,fl=0,pgr=(.42,.56),p2=.1))
J('Selar Kuning',0,.1,.7,lambda i,r:pelagis(i,r,'#5f9aa8','#f4f8f4','#f2c63a',[grs('#f5c92e',[.12],.13,.15,1),oval('#1c2a30',.29,.25,.018,.16)],H=.32,W=.42,ek=(.5,.4,.6),pn=.2,sab=.45,fl=0,ec='#f2c63a',pgr=(.36,.56),p2=.13))
J('Kepe-kepe Kuning',0,.05,.4,lambda i,r:kakap(i,r,'#f7cf28','#fbe88a','#f5b91f',[bar('#1b1a1f',[.125],.028),grs('#e58f1d',[-.5,-.25,0,.25,.5,.75],.035,.3,.95,mir=-.5),oval('#1b1a1f',.72,.72,.07,.18)],H=.72,W=.24,x=(.95,-.8),ek=(.3,.26,.05),pn=.24,pgr=(.24,.95),dpr=(.55,.95),dpk=1,ppk=.75,mata=.08,kep=.02,dd=.3,sisik=.15,te='#fff3b0'))
J('Sersan Mayor',0,.05,.35,lambda i,r:kakap(i,r,'#c9d977','#f0f5ea','#8fa0a0',[blk('#f3d53a',.2,.9,.5,1.2,kuat=.8),bar('#1d2430',[.24,.38,.53,.68,.83],.03)],H=.56,W=.4,ek=(.42,.34,.4),pn=.2,x=(.95,-.82),kep=.25,dd=.36))
J('Ikan Badut',0,.03,.2,lambda i,r:kakap(i,r,'#f2711c','#ff9a3d','#f2711c',[bar('#1a1416',[.235,.52,.86],.062,tajam=6),bar(W_,[.235,.52,.86],.043,tajam=6)],H=.44,W=.6,ek=(.3,.34,-.22),pn=.2,rt=.1,te='#1a1416',pe_='#1a1416',mata=.085,kep=.45,sisik=0,pe=.36,dd=.44,ir='#e0672a',x=(.95,-.82)))
J('Betok Biru',0,.03,.2,lambda i,r:kakap(i,r,'#1f58e0','#4f9aff','#ffd23a',[blk('#ffd23a',.8,1.1,gy=.05),lor('#5fb8ff',9,.15,.1,kuat=.5)],H=.48,W=.42,ek=(.4,.34,.35),pn=.18,mata=.085,x=(.92,-.8),ir='#1f3f9a'))
J('Ekor Kuning',0,.2,1.5,lambda i,r:kakap(i,r,'#3f8fd6','#f0f3f6','#ffd23a',[blk('#ffd02e',.45,1.2,.05,1.3,mir=-.35,gy=.03)],H=.33,W=.55,ek=(.56,.42,.58),pn=.14,x=(1.08,-1.),pe=.22))
def _jul(i,r):
    s=Ikan(i,r,'#4f8f84','#eef6f2','#7fa69c');s.badan(pf(.13,.8,1,.3,.35,.4),1.1,-1.3,[grs('#e6f4f2',[.1],.12,.12,1)],kilap=.6);s.ekor(.3,.26,.45,dn=1.25);s.pg(.78,.94,.15,.3,.25);s.pg(.78,.94,.15,.3,.25,bw=1);s.dd(.22,.1,.26,.6,.2,.3);s.mata(.07,.25,.05).mulut(.05,-.3,.1);s.o.append(tube([(1.05,-.04,0),(1.35,-.055,0),(1.66,-.05,0)],[.045,.025,.006],lambda P:mx('#4f8f84','#e5562f',ss(1.5,1.6,P[:,0])),seg=7));return s
J('Julung-julung',0,.05,.4,_jul)
J('Biji Nangka',0,.1,.8,lambda i,r:kakap(i,r,'#e58a5a','#fff0e2','#f7c65a',[grs('#c9402e',[.18],.09,.05,1),grs('#f7c94a',[.0],.06,.2,1),oval('#8a2a22',.9,.2,.03,.3)],H=.32,W=.62,ek=(.44,.38,.58),pn=.2,pgr=(.26,.5),x=(1.08,-1.),mata=.075,kep=.35).sungut(.34,-.75,.05,1,'#fbe2c0'))
J('Belanak Perak',0,.2,1.6,lambda i,r:kakap(i,r,'#7d93a0','#f3f6f6','#93a3a8',[grs('#4f6470',[.05,.25,.45,.65],.045,.28,.95,kuat=.55)],H=.28,W=.78,ek=(.44,.38,.48),pn=.17,pgr=(.34,.48),x=(1.12,-1.02),mata=.065,kep=.5,sisik=.6))
J('Kakatua Hijau',1,2,8,lambda i,r:kakap(i,r,'#22a896','#7fe0c0','#2f86d8',[lor('#ff8fb0',5,.12,.12,kuat=.7),blk('#ffb04a',.05,.24,-.6,-.2,kuat=.8),blk('#2f6fd8',.0,.24,.45,1.2,kuat=.5)],H=.44,W=.62,sisik=.7,te='#ffb04a',pe_='#ff8fb0',ek=(.46,.4,.2),pn=.17,rt=.1,kep=.55,mata=.065,ir='#e0702a',mt=.05).gigi(.0,.03,-.3,.3,2,.05,.05,(.9,-.1,0),'#f0fff4'))
J('Botana Biru',1,.4,2,lambda i,r:kakap(i,r,'#1c55d8','#3f7ff0','#1b2f8a',[blk('#121634',.2,.9,.28,1.2,gy=.05),oval('#2f74ee',.46,.42,.15,.24),blk('#ffd21f',.93,1.2)],H=.56,W=.34,ec='#ffd21f',te='#ffe88a',ek=(.44,.38,.22),pn=.17,rt=.05,pgr=(.2,.92),dpr=(.5,.92),mata=.075,kep=.35,sisik=0,x=(.98,-.85),dc='#ffd21f'))
def _bend(i,r):
    s=kakap(i,r,'#fdfaf0','#fff7d8','#ffd640',[blk('#fbd434',.6,.8,kuat=.8),bar('#17161c',[.2,.82],.075,tajam=8),blk('#f09a2e',.02,.09,.0,1,kuat=.8)],H=.72,W=.22,x=(.98,-.72),ek=(.32,.26,.1),ec='#17161c',te=W_,pn=.2,pgr=(.4,.92),dpr=(.5,.92),kep=0,mata=.07,sisik=0,dd=.28,ir='#5a3a1a');p=s.H(.38);s.o.append(fan([p+V(.12,-.05,0),p+V(-.12,-.05,0)],[p+V(-.75,1.05,0),p+V(-.5,.35,0)],W_,n=8,m=8,wave=.004,sc=0));return s
J('Bendera Karang',1,.3,1.5,_bend)
J('Pelatuk Kembang',1,1,5,lambda i,r:kakap(i,r,'#17181f','#17181f','#ffe9a0',[jala('#e8c23a',5,8,.25,.35),rapi('#ffffff',8,3,.42,.3,.92,-1.2),bar(W_,[.18],.014,.3,1),blk('#ff9a1f',0,.05),grs('#ffe04a',[-.35],.09,.0,.13)],H=.56,W=.38,x=(1.,-.85),ek=(.36,.32,.02),te='#17181f',pn=.24,pgr=(.58,.9),dpr=(.62,.9),dpk=.9,rt=.3,mata=.06,kep=.1,sisik=0,mt=.05,dd=.24).pg(.34,.48,.28,.35,.2,c='#17181f',duri=3))
J('Kerapu Macan',1,3,14,lambda i,r:kakap(i,r,'#a5713f','#e6cfa8','#8a5a30',[lor('#6e4424',3,.05,.12),ttk('#4a2a16',70,.032,.04,.98,-1,1,acak=.2)],H=.44,W=.7,x=(1.12,-.92),ek=(.38,.36,-.2),pn=.2,rt=.15,duri=9,kep=.5,mata=.075,mt=.15,sisik=0,dd=.44,pe=.32))
J('Baronang Totol',1,.5,2.5,lambda i,r:kakap(i,r,'#6f7a3a','#cfd08f','#8a8a4a',[ttk('#f0e07a',80,.022,.08,.97,-.9,1,acak=.1)],H=.5,W=.36,ek=(.42,.38,.25),pn=.2,rt=.1,duri=12,pgr=(.22,.92),dpr=(.48,.92),mata=.075,kep=.2,sisik=0,mt=.05))
J('Kuwe Gerong',1,6,30,lambda i,r:pelagis(i,r,'#8fa0a8','#eef2f2','#56636a',[ttk('#22282c',26,.014,.3,.9,.0,1),lor('#5f7078',3,.1,.2,kuat=.4)],H=.52,W=.42,kep=.55,ek=(.68,.42,.66),pn=.24,sab=.7,fl=0,p2=.3,pe=.07,mt=.08,x=(1.02,-.95)))
J('Tenggiri Batang',1,3,18,lambda i,r:pelagis(i,r,'#3f7f9a','#eef6f8','#3f5f70',[bar('#24465a',list(np.linspace(.26,.94,16)),.009,-.65,.8,.03,kuat=.8)],H=.25,W=.6,x=(1.25,-1.2),ek=(.58,.36,.74),pn=.16,sab=.32,pgr=(.24,.55),mt=.06))
def _tbg(i,r):
    s=Ikan(i,r,'#2458b0','#eff5fa','#7fb0e0');s.badan(pf(.21,.85,1,.5,.3,.3),1.1,-1.,[grs('#9fd0f0',[.05],.12,.1,1)],kilap=.5);s.ekor(.38,.36,.6,dn=1.35);s.pg(.68,.84,.17,.3,.25);s.pg(.72,.84,.13,.3,.25,bw=1)
    for g in(-1,1):p=s.on(.27,.35,g,-.02);s.o.append(fan([p+V(.08,0,0),p+V(-.06,-.02,0)],[p+V(.25,.3,g*1.05),p+V(-.15,.34,g*1.1),p+V(-.5,.26,g*.9),p+V(-.72,.14,g*.5),p+V(-.6,.05,g*.18)],'#4f8fd8','#d6ecff',n=20,m=6,wave=.012,nrm=(0,1,0)));p=s.on(.62,-.4,g,-.02);s.o.append(fan([p+V(.05,0,0),p-V(.05,0,0)],[p+V(-.05,-.02,g*.4),p+V(-.35,-.04,g*.3)],'#4f8fd8','#d6ecff',n=9,m=4,nrm=(0,1,0)))
    s.mata(.1,.25,.075).mulut(.06,-.3,.1);return s
J('Ikan Terbang',1,.3,1.2,_tbg)
J('Angel Kaisar',1,.8,3.5,lambda i,r:kakap(i,r,'#2348b8','#2f62d0','#f5c62e',[grs('#ffd93a',list(np.linspace(-.85,.95,7)),.06,.3,1.1,mir=.35),blk('#f3e6c0',0,.09,kuat=.9),bar('#13193c',[.14,.3],.035,-1,.8),bar('#4fb0ff',[.175,.335],.007)],H=.62,W=.3,x=(.98,-.82),ek=(.38,.34,-.15),ec='#f7c62e',pn=.22,rt=.1,pgr=(.26,.95),dpr=(.52,.95),pc='#2f5fd0',pe_='#ffd93a',mata=.065,kep=.3,sisik=0))
def _lem(i,r):
    s=Ikan(i,r,'#1f9f8f','#f2d83a','#2a6fd0');s.badan([(0,.1,.06,.06),(.03,.34,.17,.13),(.1,.45,.25,.19),(.22,.42,.29,.22),(.45,.3,.24,.18),(.7,.18,.17,.12),(.92,.07,.07,.05),(1,.07,.07,.03)],1.15,-1.2,[lor('#2f7fe0',2.4,.05,.2,kuat=.7,v0=.1),ttk('#1f4fc0',60,.018,.05,.95,-.8,.5)],kilap=.7);s.ekor(.72,.55,.8,c='#e8d23a');s.pg(.07,.93,.34,.25,.15,c='#2a62d0',e='#5fd0e0',n=44,rt=.75);s.pg(.5,.93,.16,.3,.2,bw=1,n=22,c='#e8d23a');s.dd(.25,-.2,.42,.45,.2);s.mata(.1,-.05,.06).mulut(.09,-.7,-.4);return s
J('Lemadang',2,12,40,_lem)
J('Napoleon Karang',2,40,190,lambda i,r:kakap(i,r,'#2a9088','#8fd0b0','#3f9f98',[jala('#1c5a78',5,7,.3,-1,.65),grs('#17404f',[.12],.03,.05,.16),blk('#e6c56a',.3,1,-1,-.3,kuat=.35)],H=.5,W=.52,x=(1.12,-.95),ek=(.4,.38,-.15),pn=.18,rt=.0,mata=.055,kep=.75,sisik=.6,pe_='#ffe08a',te='#ffe08a',mt=.1,pe=.34))
s0=dict(layar=.72)
J('Layaran',2,30,90,lambda i,r:paruh(i,r,'#1f3f8f','#e9eef2','#2b56c8',[bar('#7fb8f0',list(np.linspace(.2,.9,13)),.006,-.4,.9,kuat=.7)],H=.24,L=.85,layar=.78,x=(1.15,-1.25)))
J('Tuna Sirip Kuning',2,40,180,lambda i,r:pelagis(i,r,'#1f3f6a','#eef1f0','#ffd12a',[grs('#f0c02a',[.1],.1,.12,.98,kuat=.8)],H=.38,W=.78,ek=(.72,.38,.82),pn=.26,sab=.62,p2=.62,fc='#ffd12a',pc='#e8b82a',p2c='#ffd12a',kep=.35))
J('Barakuda Perak',2,8,35,lambda i,r:kakap(i,r,'#6f8a92','#f2f5f5','#4a5a60',[bar('#3a4c54',list(np.linspace(.28,.92,17)),.011,.1,.9,.02,kuat=.7),ttk('#22282c',10,.03,.5,.92,-.5,-.1)],H=.17,W=.85,x=(1.4,-1.25),ek=(.42,.4,.6),pn=.17,pgr=(.4,.52),dpr=(.66,.78),mata=.065,kep=.12,mt=.17,pe=.42,sisik=.2,b=1.,pu=.45).pg(.67,.79,.19,.5,.3).gigi(.03,.14,-.38,-.1,7,.05,.012))
J('Hiu Sirip Hitam',3,60,160,lambda i,r:hiuL(i,r,'#a08c74','#f7f3ec',H=.31,te='#17181c',pola=[grs('#e9e0d2',[-.12],.06,.4,.95,kuat=.6)]))
def martil(i,r,A,B,H=.34,pd=.7,lb=.72,pola=(),x0=1.2):
    s=hiuL(i,r,A,B,H=H,x0=x0,x1=-1.4,pd=pd,mt=.001,mon=.1,pola=pola,mu=(.12,.18));xx=x0+.02;G=[]
    for q in np.linspace(-1,1,31):
        a=abs(q);cx=xx-.24*a**2;L=.2*(1-.18*a)*(1-a**14)**.5+.01;T=.105*(1-.45*a)*(1-a**12)**.5+.006;G.append([(cx+L*np.sign(K(h))*abs(K(h))**.8-.02*S(q*9)**2*(K(h)>.5),.03+T*S(h),q*lb) for h in np.linspace(0,2*PI,18,endpoint=False)])
    s.o.append(surf(G,lambda P:mx(B,A,ss(-.03,.05,P[:,1])),cv=True,cap=True))
    for g in(-1,1):s.o.append(eye(.06,(xx-.2,.03,g*(lb-.005)),(.25,.05,g),'#d8c89a'))
    return s
J('Hiu Martil',3,90,320,lambda i,r:martil(i,r,'#8c8268','#f6f1e4'))
J('Pari Manta',3,300,1100,lambda i,r:pari(i,r,'#1b2230','#f3f4f4','#1b2230','manta',[pbh('#e9edf0')],.9),'ray')
J('Pari Elang Totol',3,60,220,lambda i,r:pari(i,r,'#22304a','#f7f7f4','#22304a','elang',[ptk('#f7f7ff',70,.034,u0=.05)],2.3),'ray')
def _mola(i,r):
    s=Ikan(i,r,'#8b98a2','#e0e4e4','#6f7d88');s.badan([(0,.07,.07,.05),(.04,.24,.24,.12),(.2,.6,.6,.25),(.45,.82,.82,.31),(.7,.8,.8,.24),(.9,.7,.7,.11),(1,.6,.6,.03)],1.,-.72,[lor('#c9d2d6',3,.05,.2,kuat=.6),lor('#5f6d78',5,.18,.15,kuat=.5)],insang=0,sisik=0,kasar=.012);s.pg(.68,.9,1.0,.22,.3,rt=.55,n=16);s.pg(.68,.9,1.0,.22,.3,bw=1,rt=.55,n=16);s.o.append(fan([(-.66,.6,0),(-.7,0,0),(-.66,-.6,0)],[(-.88,.66,0),(-1.0,.3,0),(-1.03,0,0),(-1.0,-.3,0),(-.88,-.66,0)],s.C,n=26,m=4,sc=.12));s.dd(.4,-.02,.26,.9,.24,.3);s.mata(.17,.1,.06,ir='#4a3a2a');s.o.append(tube([(.99+.012*K(q),.05*S(q),.045*K(q)) for q in np.linspace(0,2*PI,13)],.025,lt(s.A,.3),seg=6,k=1,round_=False));return s
J('Mola-mola',3,400,1500,_mola)
J('Hiu Belimbing',3,40,120,lambda i,r:hiuL(i,r,'#d9c08a','#fbf6ea',H=.27,x0=1.2,x1=-1.1,pola=[ttk('#3a2c20',90,.03,.06,.98,-.35,1,acak=.25)],ek=(.5,1.25,.25),pd=.32,mon=.2,kep=.5,gg=0,ps=.6,dor2=.24,W=1.05))
J('Kerapu Raksasa',3,150,400,lambda i,r:kakap(i,r,'#5e5a4a','#b0a888','#4f4a3c',[lor('#c0a860',2.5,.08,.15,kuat=.7),lor('#2f2c26',3.5,.1,.1,3,kuat=.7),ttk('#1f1c18',60,.025,.1,.98,-1,1)],H=.52,W=.78,x=(1.2,-.95),ek=(.42,.4,-.2),pn=.2,rt=.1,duri=11,kep=.65,mata=.05,mt=.17,sisik=0,dd=.48,pe=.34))
def _hpaus(i,r):
    T=[(0,.1,.13,.34),(.015,.17,.2,.44),(.06,.25,.28,.5),(.16,.34,.36,.5),(.32,.42,.4,.46),(.5,.36,.32,.36),(.7,.22,.2,.2),(.9,.1,.09,.1),(1,.09,.08,.05)];s=Ikan(i,r,'#2f4f66','#f2f3ee','#3a5b72')
    gr=lambda s,k,t,v,z,P,no:mx_(k,hc('#9fb8c4'),.55*np.exp(-(((t*17)%1-.5)/.12)**2)*ss(-.1,.1,v)*ss(.14,.2,t))
    rid=lambda s,k,t,v,z,P,no:mx_(k,hc('#1f3a4e'),.6*np.max([np.exp(-((v-q)/.035)**2) for q in(.25,.55,.8)],0)*ss(.2,.3,t))
    s.badan(T,1.45,-1.35,[rid,gr,rapi('#eef4f2',34,13,.27,.03,.97,.0),blk('#14202a',.0,.012,-.45,.5,h=.004),insangh((.2,.225,.25,.275,.3),0,.6)],batas=(-.25,.0),insang=0,kilap=.1,pk=.8);s.ekor(1.05,.6,.6,dn=.62,n=26);s.pg(.5,.62,.42,.6,.45,sc=0);s.pg(.74,.8,.16,.7,.4,sc=0);s.pg(.74,.8,.14,.7,.4,bw=1,sc=0);s.sabit(.3,-.45,.95,.95,.42,.12,.55);s.mata(.045,-.05,.035,.4,'#1a1a1c')
    s.o.append(tube([(1.452,-.03,z) for z in np.linspace(-.3,.3,9)],.028,lt('#2f4f66',-.55),seg=6,k=2))
    for g in(-1,1):
        for t in np.linspace(.12,.5,2):s.o.append(ttk_bintil(s,g))
    return s
def ttk_bintil(s,g):return tube([s.on(q,.55,g,.004)+V(0,.006,0) for q in np.linspace(.2,.92,14)],.014,'#4a6d82',seg=5,k=1)
J('Hiu Paus',4,3000,9500,_hpaus)
TB=[(0,.03,.1,.1),(.03,.1,.2,.2),(.12,.2,.36,.33),(.26,.34,.5,.44),(.4,.4,.46,.43),(.58,.33,.34,.34),(.78,.17,.18,.19),(.93,.09,.09,.09),(1,.07,.07,.06)]
def _bungkuk(i,r):
    s=paus(i,r,'#232c38','#e6eaec',TB,(1.5,-1.35),[alur(.55,30,-.2,.56),lor('#dfe5e8',6,.28,.05,kuat=.6,v0=-1)],(1.15,.6),(.6,.7,.16,1.1),(.3,-.45,1.25,.24),(.17,-.1,.04),ben=.07,mul=(.19,.1,-.25),fe='#f0f2f2',sc_='#e8ecee',batas=(-.42,-.12))
    for j in range(34):t=.015+.13*((j*.618)%1);g=1 if j%2 else -1;s.o.append(ball(.02,'#3f4b5a',s.on(t,[.95,.6,.05,-.2][j%4],g,-.004),seg=7))
    for j in range(26):t=.1+.5*((j*.618)%1);g=1 if j%2 else -1;s.o.append(ball((.018,.014,.018),'#cfd6d6',s.on(t,-.75+.3*((j*.37)%1),g,-.004),seg=6))
    return s
J('Paus Bungkuk',4,4000,9999,_bungkuk)
# =============== PULAU KABUT: laut dingin dan muara
J('Hering Utara',0,.1,.6,lambda i,r:pelagis(i,r,'#3a6a86','#f2f6f7','#7d929c',[lor('#8fd0d8',7,.1,.1,kuat=.45)],H=.27,W=.5,ek=(.46,.38,.62),pn=.17,sab=.28,fl=0,pgr=(.44,.58),p2=.1,sisik=.6))
J('Makerel Loreng',0,.2,1.5,lambda i,r:pelagis(i,r,'#2f8f86','#f0f6f4','#5f7f82',[lambda s,k,t,v,z,P,no:mx_(k,hc('#14323a'),.9*ss(.1,.5,S_(t*95+3*S_(v*9)+2*no))*ss(.1,.25,v)*ss(.2,.26,t))],H=.25,W=.68,ek=(.46,.34,.7),pn=.19,sab=.28,mt=.065))
J('Kod Kelabu',0,1,8,lambda i,r:kakap(i,r,'#7f8468','#eeeade','#8a8a6c',[ttk('#55583f',60,.035,.06,.95,-.1,1),grs('#e6e2cc',[.22],.035,.2,1)],H=.33,W=.72,x=(1.15,-1.05),ek=(.32,.34,.06),pn=.2,pgr=(.24,.4),dpr=(.48,.64),mata=.075,kep=.5,mt=.1).pg(.43,.61,.2,.4,.25).pg(.64,.82,.17,.4,.25).pg(.67,.84,.15,.4,.25,bw=1).sungut(.12,-.98,.05,1,r=.014,lb=.02,dn=1.4))
J('Haddock Bahu Hitam',0,.6,4,lambda i,r:kakap(i,r,'#6a6474','#f5f3f4','#5f5a68',[grs('#22202a',[.18],.035,.16,1),oval('#22202a',.34,-.02,.035,.24)],H=.32,W=.65,x=(1.12,-1.05),ek=(.42,.36,.35),pn=.32,pgr=(.24,.38),dpr=(.48,.64),mata=.08,kep=.4,rt=.8).pg(.42,.6,.18,.4,.25).pg(.63,.82,.15,.4,.25).pg(.67,.84,.14,.4,.25,bw=1))
J('Bandeng Payau',0,.4,3,lambda i,r:kakap(i,r,'#7f9fae','#f7fafa','#a9b8bd',H=.29,W=.6,x=(1.12,-1.02),ek=(.7,.56,.7),pn=.24,pgr=(.42,.54),dpr=(.8,.87),dpk=.5,mata=.075,kep=.3,sisik=.7,mt=.05,rt=.85))
J('Sebelah Pasir',0,.2,2,lambda i,r:pari(i,r,'#a08a62','#f7f2e6','#b09a70','sebelah',[plr('#7c6845',4,.08),ptk('#e8d9b0',26,.035),ptk('#d9822f',14,.03,sd=5)]),'ray')
def _glo(i,r):
    s=Ikan(i,r,'#7a6a4c','#d9cda8','#5f7f9a');s.badan(pf(.2,.95,1,.75,.35,.22),1.,-1.05,[lor('#4f4430',4,.05,.12),ttk('#6fd0e0',40,.014,.1,.9,-.4,.9)],kilap=.2,insang=.24);s.ekor(.24,.32,-.3);s.pg(.26,.42,.34,.2,.35,c='#4f6f9a',e='#ff9a5a',rt=.3,duri=5);s.pg(.52,.86,.2,.3,.2,c='#4f6f9a',e='#8fe0f0',rt=.2)
    for g in(-1,1):s.o+=[ball((.1,.1,.08),s.A,(.84,.2,g*.09),seg=10),eye(.075,(.85,.27,g*.1),(.3,.35,g),'#d9a040')];p=s.on(.24,-.5,g,-.02);s.o+=[tube([p,p+V(.08,-.08,g*.1),p+V(.16,-.16,g*.14)],[.07,.055,.04],s.A,seg=8),fan([p+V(.2,-.12,g*.12),p+V(.1,-.17,g*.16)],[p+V(.3,-.2,g*.3),p+V(.1,-.22,g*.36)],s.C,n=8,m=3,nrm=(0,1,0))]
    s.mulut(.06,-.6,-.1);return s
J('Glodok Lumpur',0,.02,.2,_glo)
J('Sembilang Karang',0,.1,1.2,lambda i,r:belut(i,r,'#3a2a22','#efe3cc','#4a372c',[grs('#f5ecd0',[.28,-.12],.05,.0,.96)],H=.2,W=.9,x=(1.05,-1.35),am=.07,fr=6,pn=.12,pg=(.35,.985),mata=.045,batas=(-.6,-.3)).pg(.2,.29,.24,.4,.3,rt=.5).dd(.19,-.3,.26,.6,.18).sungut(.42,-.3,.012,2,'#f0e4c4',.013))
J('Kiper Totol',0,.1,1,lambda i,r:kakap(i,r,'#b0a45c','#e6e0b4','#8a7f4a',[rapi('#2a2a20',11,5,.3,.2,.95,-1.2)],H=.62,W=.32,x=(.95,-.82),ek=(.34,.32,.05),pn=.2,rt=.3,duri=9,dpr=(.55,.9),mata=.075,kep=.15,sisik=0))
J('Sumpit Bakau',0,.05,.4,lambda i,r:kakap(i,r,'#d9dcc0','#f7f8f0','#c9b84a',[bar('#1d1f22',[.2,.42,.62,.84],.045,.05,1.1)],H=.46,W=.42,x=(1.1,-.88),ek=(.34,.32,.08),pn=.2,pgr=(.58,.82),dpr=(.58,.86),pc='#e0c83a',pe_='#1d1f22',mata=.09,kep=-.1,sisik=.2,mt=.09))
J('Salmon Merah',1,2,7,lambda i,r:kakap(i,r,'#c8262a','#f0705a','#b02a2c',[blk('#3f7a4c',-.1,.23,gy=.04),blk('#e8ebe0',-.1,.2,-1.2,-.45,kuat=.7)],H=.42,W=.52,x=(1.15,-1.02),ek=(.44,.38,.2),pn=.18,pgr=(.44,.58),dpr=(.66,.78),mata=.06,kep=.2,sisik=.5,mt=.16).pg(.76,.8,.09,1.,.6,n=5).gigi(.02,.13,-.4,-.05,5,.045,.012))
J('Kakap Putih Muara',1,4,25,lambda i,r:kakap(i,r,'#7d8f86','#f4f5ee','#5f6a62',H=.42,W=.55,x=(1.15,-.95),ek=(.36,.36,-.18),pn=.26,duri=7,pgr=(.32,.55),dpr=(.66,.8),mata=.07,kep=-.02,sisik=.8,mt=.14,ir='#f0a62e').pg(.58,.8,.2,.4,.3))
J('Halibut Utara',1,10,90,lambda i,r:pari(i,r,'#56513c','#f7f6f0','#4a4634','sebelah',[plr('#3a3626',3,.05),ptk('#a59a70',34,.03)]),'ray')
J('Kerapu Lumpur',1,5,30,lambda i,r:kakap(i,r,'#7a6650','#c9b797','#5f4c3a',[bar('#443324',[.3,.46,.62,.78,.93],.045,-.5,1.1,.05,.06,.75),ttk('#e0782f',50,.022,.05,.95,-1,.8,acak=.15)],H=.42,W=.74,x=(1.18,-.95),ek=(.36,.36,-.2),pn=.19,rt=.1,duri=10,kep=.5,mata=.065,mt=.16,sisik=0,dd=.44,pe=.33))
J('Kuda Laut Rawa',1,.02,.2,lambda i,r:kudalaut(i,r,'#d9a43a','#fff0b8','#e8c05a'))
J('Gurita Karang',1,1,9,lambda i,r:gurita(i,r,'#a5482f','#f2c9a8','#c96a48'))
J('Trout Laut',1,1,8,lambda i,r:kakap(i,r,'#8a8f6a','#f5f0e0','#a08a5a',[ttk('#22241c',44,.026,.06,.95,-.1,1,cincin='#e8e6d0'),ttk('#d03a2a',16,.026,.2,.95,-.2,.5,sd=4,cincin='#f7efe0')],H=.34,W=.6,x=(1.15,-1.02),ek=(.38,.36,.12),pn=.19,pgr=(.42,.56),dpr=(.67,.78),mata=.065,kep=.3,sisik=.2,mt=.14).pg(.76,.8,.08,1.,.6,n=5,c='#c96a3a'))
J('Serigala Laut',1,4,20,lambda i,r:belut(i,r,'#5a6a7c','#a9b4bc','#4a5868',[bar('#2f3a48',list(np.linspace(.18,.92,10)),.02,-.6,1.1,.03,.05,.8)],T=[(0,.14,.14,.14),(.03,.26,.24,.2),(.1,.34,.32,.27),(.2,.31,.33,.24),(.55,.2,.21,.14),(.85,.1,.1,.06),(1,.04,.04,.02)],x=(1.1,-1.45),am=.06,fr=5,pn=.2,pg=(.18,.985),mata=.06,mt=.07,ml=.09,kasar=.01).dd(.2,-.35,.42,.7,.36).gigi(.005,.07,-.5,-.25,4,.11,.028,(.35,-1,0)).gigi(.0,.06,-.62,-.4,4,.09,.026,(.35,1,0)).ekor(.12,.14,-.3))
J('Bawal Tembaga',1,.8,4,lambda i,r:kakap(i,r,'#9a7a6a','#f0e2d4','#7f6050',[lor('#c99a7a',6,.05,.15,kuat=.5)],H=.64,W=.28,x=(.98,-.8),ek=(.56,.48,.68),pn=.4,pgr=(.38,.85),dpr=(.42,.85),dpk=1,ppk=.18,rt=.85,mata=.065,kep=.5,sisik=.4,mt=.05,pe=.12))
J('Pari Totol Biru',1,2,9,lambda i,r:pari(i,r,'#c9a24a','#faf6ea','#3f86e0','bulat',[ptk('#2f7cf0',44,.045,'#7fd0ff')],1.7,2),'ray')
def _stur(i,r):
    s=Ikan(i,r,'#5a5f66','#e0ddd2','#4a4f56');s.badan([(0,.03,.03,.04),(.05,.08,.07,.12),(.14,.17,.15,.2),(.25,.26,.22,.25),(.42,.27,.24,.25),(.65,.19,.17,.18),(.85,.09,.08,.08),(1,.05,.05,.03)],1.45,-1.25,[],kasar=.008,kilap=.2);s.ekor(.62,.46,.6,dn=.5);s.pg(.74,.84,.22,.5,.35);s.pg(.77,.85,.17,.5,.35,bw=1);s.dd(.25,-.6,.42,.6,.3);s.dd(.66,-.8,.24,.5,.2)
    for t in np.linspace(.24,.93,14):
        h=.05*(1.2-t*.6)
        p=s.H(t);s.o.append(tube([p+V(.05,-.02,0),p+V(0,h,0),p+V(-.06,-.01,0)],[.03,.028,.004],'#b9b6a6',seg=6,k=1))
        for g in(-1,1):p=s.on(t,.05,g);s.o.append(ball((.032,.038,.016),'#c9c6b6',p,seg=7))
    s.mata(.13,.25,.035);s.sungut(.2,-.95,.07,2,'#d9d2c0',.013,.05,1.);return s
J('Sturgeon Baja',2,60,300,_stur)
J('Tuna Sirip Biru',2,120,400,lambda i,r:pelagis(i,r,'#14284a','#e6ebee','#3a5a86',[bar('#c9d4da',list(np.linspace(.3,.85,10)),.006,-.9,-.2,.05,kuat=.6)],H=.44,W=.8,ek=(.74,.38,.84),pn=.28,sab=.4,p2=.28,fc='#ffd12a',kep=.4))
J('Ikan Pedang',2,60,350,lambda i,r:paruh(i,r,'#4a4550','#d9d4d0','#3a3640',H=.31,L=1.35,pd=.62,x=(.95,-1.2)))
def _opah(i,r):
    return kakap(i,r,'#4a6a9a','#e8705a','#e02a2a',[blk('#d84a3a',.1,1,-1.2,-.3,kuat=.5,hv=.3),ttk('#f5f3f0',80,.03,.08,.95,-1,1,acak=.3)],H=.78,W=.34,x=(1.02,-.78),ek=(.56,.42,.6),pn=.42,pgr=(.3,.88),ppk=.12,rt=.8,dpr=(.52,.88),dpk=.5,mata=.09,kep=.4,sisik=0,mt=.05,dd=.6,pe=.1,ir='#e6b23a')
J('Opah Merah',2,30,130,_opah)
def _wrass(i,r):
    s=Ikan(i,r,'#6f5a3f','#e6d8bc','#5f4a34');s.badan([(0,.12,.12,.42),(.03,.18,.17,.55),(.12,.26,.2,.64),(.28,.27,.2,.56),(.42,.22,.17,.3),(.7,.14,.13,.16),(.92,.07,.07,.06),(1,.07,.07,.03)],1.1,-1.15,[lor('#46362a',3,.03,.12),lor('#a98f66',5,.12,.1,2,kuat=.7)],insang=0,kasar=.02,pk=.75);s.ekor(.32,.34,-.15);s.pg(.62,.85,.2,.4,.3);s.pg(.68,.85,.16,.4,.3,bw=1);s.dd(.36,-.1,.5,1.0,.4,.25);s.mata(.12,.62,.055,.2,'#c9a04a',.2)
    s.o.append(tube([(1.09,.06,z) if 0 else (1.12-.75*abs(z)**2.2,.05+.03*K(z*4),z) for z in np.linspace(-.52,.52,15)],.04,lt(s.A,-.65),seg=7,k=2));s.lampu(.08,.55,.05,'#f0dcae',.7)
    for j in range(26):
        z=(j/25-.5)*.96;x=1.13-.75*abs(z)**2.2;d=1 if j%2 else -1;s.o.append(tube([(x,.05,z),(x+.03,.05+d*.09,z)],[.016,.002],'#fff6e4',seg=5,k=1))
    for j in range(20):g=1 if j%2 else -1;p=s.on(.03+.45*j/20,-.05,g);s.o.append(tube([p,p+V(-.03,-.03,g*.1)],[.02,.004],lt(s.A,.15),seg=5,k=1))
    return s
J('Sungut Ganda',2,10,45,_wrass)
J('Hiu Biru',3,60,200,lambda i,r:hiuL(i,r,'#1f52a8','#f4f6f8',H=.26,x0=1.5,x1=-1.35,ps=1.05,pd=.4,mon=.1,mt=.06,ei='#16181c',W=.9,dt=(.42,.54)))
def _tikus(i,r):
    s=hiuL(i,r,'#4a4468','#f2f0f4',H=.33,x0=1.15,x1=-.75,ek=(.3,.3,.4),pd=.5,ps=.85,mt=.085,mon=.1,kep=.5);x,y,z=s.cen(1);q=[V(x-1.75*u,y+1.25*u**.75,0) for u in np.linspace(0,1,10)];s.o.append(fan([p+V(.05,.07*(1-u)+.012,0) for p,u in zip(q,np.linspace(0,1,10))],[p-V(.02+.02*S(u*PI),.05+.22*S(u*PI*.9)+.01,0) for p,u in zip(q,np.linspace(0,1,10))],s.A,lt(s.A,-.2),n=30,m=5,wave=.004,sc=0));return s
J('Hiu Tikus',3,80,300,_tikus)
def _gerg(i,r):
    s=hiuL(i,r,'#8a7f62','#f5f0e2',H=.26,x0=1.0,x1=-1.35,W=1.35,ps=.62,pd=.42,gg=0,mw=0,mon=.25,kep=.4,ek=(.7,.55,.35),dor2=.4,ins=0,mt=.045,dt=(.44,.58));G=[[(.92+1.15*u,.02+h*(.035-.015*u),g*(.13-.055*u)) for h,g in((1,-1),(1,1),(-1,1),(-1,-1))] for u in np.linspace(0,1,12)];s.o.append(surf(G,lambda P:mx('#8a7f62','#6a5f46',ss(1,2,P[:,0])),cv=True,cap=True))
    for j in range(17):
        u=(j+.7)/17.3
        for g in(-1,1):p=V(.92+1.15*u,.02,g*(.125-.055*u));s.o.append(tube([p,p+V(.02,0,g*.115)],[.02,.004],'#f7f0dc',seg=5,k=1))
    return s
J('Hiu Gergaji',3,100,350,_gerg)
def _penj(i,r):
    s=hiuL(i,r,'#5f5a50','#a59f90',T=[(0,.05,.1,.12),(.012,.12,.2,.2),(.05,.2,.27,.25),(.14,.32,.33,.34),(.3,.41,.38,.38),(.45,.4,.36,.36),(.62,.29,.27,.26),(.8,.14,.13,.12),(.92,.08,.08,.08),(1,.08,.07,.04)],x0=1.25,x1=-1.35,mw=0,gg=0,pd=.55,mt=.035,ek=(1.05,.6,.65),pola=[lor('#8a8474',3,.1,.2,kuat=.6)],kasar=.006)
    for t in(.225,.25,.275,.3,.325):
        for g in(-1,1):s.o.append(tube([s.on(t+.012*K(q*2),q,g,.006) for q in np.linspace(-.97,.9,12)],.012,'#2c2a26',seg=5,k=1))
    s.mulutbulat(1.17,-.1,.17,.2,0,c='#77715f');return s
J('Hiu Penjemur',3,600,2500,_penj)
mlon=lambda c,w,dx,dy:(lambda P,t,v,z:P+np.c_[dx*np.exp(-((t-c)/w)**2)*ss(-.1,.6,v),dy*np.exp(-((t-c-.02)/w)**2)*ss(-.1,.8,v),0*t])
def _bel(i,r):
    s=paus(i,r,'#d6dee3','#e8edf0',[(0,.1,.1,.1),(.02,.17,.17,.16),(.08,.28,.24,.24),(.16,.33,.3,.29),(.24,.32,.35,.33),(.42,.42,.42,.4),(.62,.33,.33,.32),(.82,.15,.16,.16),(1,.06,.06,.06)],(1.2,-1.3),[lor('#cfd8dc',3,.1,.2,kuat=.4)],(.72,.46),None,(.3,-.55,.5,.34),(.15,-.05,.035),C='#cfd8dd',mul=(.1,-.45,.1),benjol=mlon(.06,.05,.13,.07));s.o.append(tube([s.H(t)-V(0,.02,0) for t in(.5,.6,.7,.8)],[.02,.05,.045,.015],'#dbe2e5',seg=7));return s
J('Paus Beluga',3,400,1500,_bel)
def _pilot(i,r):
    s=paus(i,r,'#1d2026','#3a3d44',[(0,.12,.1,.13),(.02,.26,.17,.21),(.07,.36,.26,.28),(.16,.36,.33,.33),(.36,.4,.4,.38),(.58,.32,.33,.31),(.8,.16,.17,.16),(1,.06,.06,.05)],(1.25,-1.35),[oval('#8f959c',.3,-1,.14,.4,.8),blk('#6a7078',.44,.6,.3,.8,kuat=.4,mir=-.1)],(.8,.48),(.34,.52,.36,.9),(.27,-.55,.85,.26),(.14,-.05,.035),mul=(.11,-.35,.12),benjol=mlon(.04,.05,.13,.07));return s
J('Paus Pilot',3,500,2200,_pilot)
def _wob(i,r):
    s=hiuL(i,r,'#a5895c','#efe6cc',H=.24,x0=1.05,x1=-1.35,W=1.7,mon=.4,kep=.6,gg=0,mw=0,ps=.6,pd=.26,ek=(.3,.6,.25),mt=.045,ins=0,dt=(.56,.66),pola=[bar('#5a4530',[.3,.45,.6,.76,.9],.045,-.6,1.2,0,.08,.8),lor('#e6d9b0',6,.15,.08,kuat=.8),lor('#3f2f20',7,.22,.06,4,kuat=.8)],dor2=.24,pip=1.1)
    for j in range(22):
        g=1 if j%2 else -1;t=.012+.18*(j//2)/11;p=s.on(t,-.2,g);l=.09+.05*(j%3);s.o.append(tube([p,p+V(.06*(1-t*6),-.03,g*l*.6),p+V(.05*(1-t*6),-.07,g*l)],[.02,.016,.006],'#c9b07c',seg=5,k=1))
    return s
J('Hiu Berjanggut',3,30,110,_wob)
J('Hiu Putih Besar',4,900,3200,lambda i,r:hiuL(i,r,'#6c767e','#f8f8f6',H=.44,x0=1.35,x1=-1.35,pd=.62,ps=.95,ek=(.98,.55,.72),mt=.045,mon=.12,kep=.3,batas=(-.14,.0),gg=1.5,mu=(.07,.185),kasar=.004))
def _orka(i,r):
    T=[(0,.07,.08,.1),(.03,.17,.16,.2),(.1,.3,.28,.3),(.22,.4,.4,.4),(.4,.45,.43,.43),(.6,.34,.33,.33),(.8,.17,.17,.17),(1,.07,.07,.06)]
    return paus(i,r,'#14161c','#14161c',T,(1.3,-1.35),[blk('#f8f9f8',-.1,.42,-1.3,-.42,hv=.05,h=.02),blk('#f8f9f8',.4,.78,-1.3,-.72,hv=.05),oval('#f8f9f8',.64,-.42,.12,.17,mir=.22,h=.12),oval('#f8f9f8',.185,.22,.052,.2,mir=-.05,h=.15),oval('#8c949c',.52,.88,.1,.22,.75)],(.92,.5),(.4,.52,1.02,.35),(.29,-.6,.72,.44),(.135,.0,.032),mul=(.13,-.45,-.08),se='#14161c',back=.35).gigi(.02,.11,-.42,-.14,8,.035,.012)
J('Paus Orca',4,2000,6000,_orka)
# =============== PULAU KAWAH: merah, berduri, galak
J('Swanggi Merah',0,.2,1.5,lambda i,r:kakap(i,r,'#e0342e','#ff8a78','#d02a2c',H=.48,W=.44,x=(1.,-.85),ek=(.4,.36,.15),pn=.22,duri=9,mata=.15,kep=.25,mt=.1,ir='#c9201e',sisik=.4))
J('Kurisi Merah',0,.1,.8,lambda i,r:kakap(i,r,'#f08a90','#fff2ee','#f7c64a',[grs('#f7d04a',[-.35,-.05,.25],.045,.28,1)],H=.33,W=.52,ek=(.48,.42,.62),pn=.17,rt=.1,mata=.09,te='#f7c64a',x=(1.08,-1.)))
J('Serinding Merah',0,.02,.15,lambda i,r:kakap(i,r,'#e8503a','#ffb49a','#f0604a',[grs('#a81f22',[.55,.25,-.05,-.35],.06,.1,.98),oval('#2a1416',.95,.05,.03,.4)],H=.42,W=.5,x=(.95,-.9),ek=(.36,.34,.35),pn=.24,pgr=(.3,.46),dpr=(.6,.76),mata=.13,mt=.11,kep=.2,sisik=.1).pg(.56,.72,.24,.5,.3))
J('Anthias Api',0,.03,.2,lambda i,r:kakap(i,r,'#ff7a1f','#ffc06a','#ff5a8a',[grs('#b04ae0',[.12],.09,.08,.32,mir=.4,kuat=.8),blk('#ff4f7a',.6,1.1,kuat=.5)],H=.36,W=.45,x=(.98,-.9),ek=(.62,.6,.8),pn=.24,rt=.0,duri=8,mata=.09,sisik=.3).pg(.29,.32,.5,.3,.5,n=4,c='#ff5a8a'))
J('Tembang Tembaga',0,.05,.3,lambda i,r:pelagis(i,r,'#a8562c','#f7e6d2','#c9803f',[grs('#f0b45a',[.15],.09,.2,1)],H=.3,W=.42,ek=(.44,.36,.6),pn=.18,sab=.28,fl=0,pgr=(.42,.56),p2=.1,sisik=.7))
J('Kerong-kerong',0,.1,.9,lambda i,r:kakap(i,r,'#a89a88','#f4efe6','#8f8274',[grs('#3a2a24',[.72,.38,.02],.075,.12,1,mir=-.35)],H=.42,W=.52,ek=(.4,.36,.28),te='#3a2a24',pn=.22,duri=9,mata=.085,sisik=.3))
J('Lencam Merah',0,.4,3,lambda i,r:kakap(i,r,'#b0846a','#f2e4d4','#e0503a',[bar('#7f5a46',[.35,.5,.65,.8],.035,-.3,1.1,0,.05,.5),bar('#d0302a',[.24],.014,-.9,.3)],H=.45,W=.46,ek=(.44,.4,.4),pn=.2,duri=9,mata=.08,kep=-.02,mt=.07,sisik=.5,x=(1.12,-.95)))
def _kotak(i,r):
    s=Ikan(i,r,'#f7c81f','#ffe37a','#ffb52e');s.badan([(0,.05,.06,.05),(.05,.16,.17,.15),(.2,.38,.36,.36),(.45,.46,.42,.42),(.7,.4,.38,.36),(.85,.17,.17,.15),(1,.1,.1,.06)],.95,-.8,[rapi('#1d1a18',9,4,.24,.1,.92,-1.2)],insang=0,pk=.42,kilap=.2);s.ekor(.26,.42,-.18);s.pg(.68,.78,.2,.4,.4,rt=.2);s.pg(.68,.78,.18,.4,.4,bw=1,rt=.2);s.dd(.36,.0,.26,.8,.24,.3);s.mata(.2,.62,.085,.3,'#3f7fd0');s.o.append(tube([(.95+.02*K(q),.05*S(q)-.01,.05*K(q)) for q in np.linspace(0,2*PI,13)],.028,'#ffab3a',seg=6,k=1,round_=False));return s
J('Buntal Kotak',0,.1,.7,_kotak)
J('Ayam-ayam Karang',0,.1,.8,lambda i,r:kakap(i,r,'#c96a2f','#f0b87a','#e8a85a',[lor('#7a3518',4,.03,.1),jala('#ffd88a',5,8,.18,-1,.7)],H=.52,W=.28,x=(1.1,-.82),ek=(.32,.36,-.15),pn=.18,pgr=(.55,.92),dpr=(.55,.92),rt=.1,mata=.065,kep=-.2,sisik=0,mt=.04,dd=.2).pg(.24,.27,.42,.1,.5,n=4,duri=1))
J('Gobi Api',0,.01,.08,lambda i,r:kakap(i,r,'#fff3d8','#fffaf0','#ff5a2a',[blk('#ff4a1f',.5,1.2,gy=.05,h=.12),blk('#ffd23a',0,.14,.1,1.2,kuat=.6)],H=.24,W=.62,x=(1.05,-1.),ek=(.32,.36,-.15),pn=.2,rt=.0,pgr=(.42,.95),dpr=(.5,.95),mata=.075,kep=.5,sisik=0,pe=.4).pg(.27,.3,.85,.35,.5,n=4,c='#fff3d8',e='#ff5a2a'))
def _lepu(i,r):
    s=kakap(i,r,'#a5281f','#f0c9a8','#a5281f',[bar('#fff0dc',list(np.linspace(.05,.95,13)),.013,-1.1,1.1,.03,.05)],H=.36,W=.66,x=(1.05,-.95),ek=(.36,.4,-.2),pn=.12,pgr=(.6,.85),dpr=(.62,.8),mata=.075,kep=.35,mt=.12,sisik=0,dd=.1,ec='#c9604a');ST=lambda p:lambda P:mx('#a5281f','#fff0dc',ss(-.2,.2,S_(np.linalg.norm(P-p,axis=1)*38)))
    for j in range(12):t=.2+.4*j/11;p=s.H(t)-V(0,.03,0);h=.55+.3*S(j/11*PI);s.o+=[tube([p,p+V(-.05,h*.5,.02*(-1)**j),p+V(-.16,h,.05*(-1)**j)],[.022,.015,.004],ST(p),seg=5,k=3),fan([p+V(.01,0,0),p+V(-.05,0,0)],[p+V(-.07,h*.55,0),p+V(-.12,h*.3,0)],'#b8453a','#f7d9c0',n=4,m=3,wave=0)]
    for g in(-1,1):
        for j in range(11):a=-.95+2.0*j/10;p=s.on(.28,-.15,g,-.02);l=.95-.2*abs(a);d=V(-.55+.05*j,S(a)*.8,g*(.55+.35*K(a)));d/=np.linalg.norm(d);u=np.cross(d,(1,0,0));e=p+d*l;s.o+=[tube([p,p+d*l*.5+V(.04,0,0),e],[.02,.014,.004],ST(p),seg=5,k=3),fan([p+d*.1,p+d*l*.35,p+d*l*.95],[p+d*.1+V(-.05,0,0),p+d*l*.4+V(-.11,.02,0),p+d*l*.93+V(-.05,0,0)],'#c25a48','#ffe6d0',n=8,m=2,wave=.004)]
        p=s.on(.1,.85,g);s.o.append(tube([p,p+V(.03,.16,g*.04)],[.022,.005],'#a5281f',seg=5,k=1))
    return s
J('Lepu Ayam',1,.3,1.8,_lepu)
def _batu(i,r):
    s=Ikan(i,r,'#7a5140','#b88a6a','#8f4a35');s.badan([(0,.14,.14,.2),(.04,.27,.22,.3),(.15,.42,.32,.42),(.3,.44,.36,.42),(.5,.33,.3,.3),(.75,.18,.18,.16),(1,.12,.12,.06)],.95,-.9,[lor('#4a2c24',3,.02,.1),lor('#d8603a',4,.14,.08,2),lor('#d9c08a',7,.2,.08,5)],insang=0,kasar=.09,kilap=.1);s.ekor(.28,.34,-.15,e='#e0a070');s.pg(.2,.8,.22,.3,.3,duri=12,rt=.3,n=24);s.dd(.3,-.35,.52,.9,.5,.2,e='#e0a070',n=16);s.pg(.62,.82,.16,.3,.3,bw=1);s.mata(.13,.8,.05,.1,'#e0a03a')
    s.o.append(tube([(.98-.4*abs(z)**1.6,.08-.16*abs(z),z) for z in np.linspace(-.24,.24,9)],.035,'#2c1812',seg=6))
    for j in range(46):t=.03+.8*((j*.618)%1);g=1 if j%2 else -1;s.o.append(ball(.028+.022*(j%3),['#8a5a44','#b0553a','#5a3a2e'][j%3],s.on(t,-.4+1.35*((j*.37)%1),g,-.01),seg=7))
    return s
J('Lepu Batu',1,.4,2.4,_batu)
J('Moray Totol',1,2,12,lambda i,r:belut(i,r,'#f0dfa8','#fbf3d8','#e0c98a',[ttk('#2c1f1a',90,.05,.02,.98,-1,1,acak=.3)],H=.2,W=.7,am=.24,ir='#e8d8b0',ml=.085))
J('Moray Loreng',1,1,8,lambda i,r:belut(i,r,'#4a2420','#4a2420','#3a1c1a',[bar('#fbe9d2',list(np.linspace(.02,.98,26)),.006,-1.2,1.2,.0,.03)],H=.19,W=.75,am=.22,pn=.07,ir='#d9b060'))
J('Kakap Merah',1,2,14,lambda i,r:kakap(i,r,'#d8322c','#ffb0a0','#d8402f',H=.46,W=.52,ek=(.46,.4,.25),pn=.2,duri=10,mata=.075,kep=.1,sisik=.6,ir='#e02a22',x=(1.1,-.95),mt=.11))
J('Pelatuk Titan',1,2,9,lambda i,r:kakap(i,r,'#4f6a5a','#d9a860','#e08a3a',[jala('#23332c',7,9,.25,-.6,.75),blk('#f0b45a',.0,.2,-.6,0,kuat=.6),grs('#1d2420',[.05],.04,.02,.14)],H=.52,W=.42,x=(1.1,-.9),ek=(.38,.36,.04),te='#2c3a30',pn=.24,pgr=(.58,.9),dpr=(.62,.9),rt=.3,mata=.055,kep=.1,sisik=.3,mt=.045,dd=.24).pg(.34,.48,.26,.35,.2,c='#2c3a30',duri=3).gigi(.0,.02,-.3,.2,2,.05,.035,(.9,-.2,0)))
J('Kerapu Sunu',1,2,13,lambda i,r:kakap(i,r,'#c93a24','#f7a888','#b8321f',[ttk('#4fb8ff',90,.018,.03,.98,-.9,1,acak=.1,cincin='#5a1420')],H=.4,W=.62,x=(1.15,-.95),ek=(.38,.36,.08),te='#f7e6e0',pn=.17,rt=.15,duri=8,kep=.4,mata=.07,mt=.15,sisik=0,pe=.3))
J('Gurita Cincin',1,.05,.4,lambda i,r:gurita(i,r,'#e8b83a','#fff0b0','#d89a2a',L=.95,cincin='#2f8cff'))
J('Botana Api',1,.4,2.2,lambda i,r:kakap(i,r,'#20161c','#2f1f26','#20161c',[oval('#ff5a1f',.84,0,.1,.36,h=.35),blk(W_,.0,.08,-.7,-.2,kuat=.8),bar('#f7f0e0',[.25],.012,-.3,.4)],H=.56,W=.34,x=(.98,-.85),ek=(.44,.4,.35),ec='#ff6a22',te=W_,pn=.18,rt=.05,pgr=(.2,.93),dpr=(.48,.93),pe_='#ffb03a',mata=.07,kep=.35,sisik=0))
J('Kuda Laut Duri',1,.02,.25,lambda i,r:kudalaut(i,r,'#c23a2a','#ffb98a','#ff7a4a',1))
J('Barakuda Raksasa',2,20,60,lambda i,r:kakap(i,r,'#4a4a52','#e9e4de','#33323a',[bar('#26262e',list(np.linspace(.26,.92,19)),.01,.05,.95,.05,kuat=.8),ttk('#17171c',12,.035,.45,.92,-.6,-.15)],H=.19,W=.85,x=(1.5,-1.3),ek=(.5,.44,.62),pn=.2,pgr=(.4,.52),dpr=(.66,.78),mata=.065,kep=.12,mt=.17,pe=.42,sisik=.2,b=1.,pu=.45,ir='#e0a63a').pg(.67,.79,.21,.5,.3).gigi(.02,.15,-.38,-.1,9,.075,.015).gigi(.01,.13,-.5,-.25,8,.06,.014,(.1,1,0)))
J('Tuna Gigi Anjing',2,30,130,lambda i,r:pelagis(i,r,'#3a4a5a','#eceae6','#2f3a46',H=.37,W=.72,ek=(.68,.38,.8),pn=.24,sab=.42,p2=.26,p2c='#e8e6e0',mt=.09,kep=.25).gigi(.01,.09,-.4,-.1,7,.065,.015))
J('Wahoo Kilat',2,20,80,lambda i,r:pelagis(i,r,'#1f4a7a','#e9eef0','#24405f',[bar('#7fd0f0',list(np.linspace(.2,.92,17)),.011,-.7,.8,.02,.03,.8)],H=.22,W=.72,x=(1.45,-1.25),ek=(.58,.3,.82),pn=.16,pgr=(.2,.56),sab=.3,mt=.05,kep=.12))
J('Marlin Hitam',2,150,600,lambda i,r:paruh(i,r,'#1a2436','#cfd6dc','#1f2c44',H=.38,L=1.0,pd=.42,W=.75,x=(1.05,-1.25)))
def _benj(i,r):
    f=lambda P,t,v,z:P+np.c_[.1*np.exp(-((t-.05)/.05)**2)*ss(.1,.8,v),.2*np.exp(-((t-.09)/.06)**2)*ss(.2,.9,v),0*t]
    s=Ikan(i,r,'#4f7a72','#a9b8a0','#3f6a64');s.badan(pf(.54,.56,.95,.8,.32,.36),1.0,-.92,[blk('#e8a08a',-.1,.13,.2,1.2,kuat=.7),lor('#2f564f',3,.08,.15,kuat=.5)],sisik=.7,benjol=f);s.ekor(.42,.38,.02);s.pg(.26,.86,.16,.3,.3,rt=.1,n=24);s.pg(.6,.84,.15,.3,.3,bw=1);s.dd(.33,-.2,.46);s.mata(.17,.25,.05);s.mulut(.05,-.4,0);s.gigi(-.0+.002,.03,-.3,.3,2,.1,.065,(.8,-.3,0),'#f2f0dc');return s
J('Kakatua Benjol',2,20,75,_benj)
J('Hiu Macan',3,200,800,lambda i,r:hiuL(i,r,'#7f8a80','#f5f2e2',H=.4,mon=.28,kep=.55,W=.98,pola=[bar('#2f3a36',list(np.linspace(.2,.93,17)),.011,-.1,1.05,.0,.05,.85)],pd=.52,gg=1.2,mt=.055,mu=(.05,.15)))
J('Hiu Banteng',3,130,400,lambda i,r:hiuL(i,r,'#8a8684','#f7f3ee',H=.45,x0=1.2,x1=-1.2,mon=.2,kep=.55,W=.95,pd=.66,mt=.035,gg=1.2,te='#5a5654',mu=(.05,.15)))
J('Hiu Martil Raksasa',3,250,800,lambda i,r:martil(i,r,'#6a5a50','#f0e6dc',.38,1.15,.82))
def _koboi(i,r):
    s=hiuL(i,r,'#8f7358','#faf4ea',H=.36,ps=1.15,pd=.72,mt=.045,te=W_)
    return s
J('Hiu Koboi',3,70,180,_koboi)
J('Hiu Lemon',3,80,190,lambda i,r:hiuL(i,r,'#c9a94e','#fff8dc',H=.32,mon=.2,kep=.5,W=1.,pd=.5,dor2=.42,mt=.045))
J('Manta Hitam',3,400,1500,lambda i,r:pari(i,r,'#120f16','#1f1a22','#120f16','manta',[pbh('#4a2a30'),plr('#c9401f',3,.24)],1.),'ray')
J('Hiu Mako',3,80,400,lambda i,r:hiuL(i,r,'#24508a','#f7f8f8',H=.35,x0=1.45,x1=-1.3,mon=.06,kep=.12,pd=.5,ps=.65,ek=(.82,.42,.76),mt=.065,gg=1.3,batas=(-.12,.06),dor2=.08))
def _mega(i,r):
    s=hiuL(i,r,'#4a4244','#d9cabb',H=.54,x0=1.35,x1=-1.35,mon=.22,kep=.62,W=.95,pd=.72,ps=1.05,ek=(1.05,.58,.7),mt=.04,gg=1.6,mu=(.04,.19),ei='#e0481f',pola=[lor('#2c2628',3,.12,.12,kuat=.7),bar('#b87a68',[.36,.385,.41],.0035,.1,.55,.05),bar('#b87a68',[.66,.68],.003,-.1,.3,-.06)],kasar=.007);return s
J('Megalodon',4,5000,9999,_mega)
def _sperma(i,r):
    T=[(0,.3,.1,.2),(.01,.4,.16,.27),(.05,.46,.21,.33),(.18,.49,.27,.37),(.32,.47,.36,.4),(.5,.42,.4,.4),(.7,.27,.28,.26),(.88,.13,.13,.12),(1,.07,.07,.07)]
    ker=lambda s,k,t,v,z,P,no:k*(1-.28*ss(.1,.5,S_(P[:,1]*26+5*nz(P*V(.5,1,1),3,2)))*ss(.33,.42,t))[:,None]
    s=paus(i,r,'#4d474a','#6a6264',T,(1.4,-1.4),[ker,lor('#a59a98',4,.25,.08,kuat=.5),bar('#c9bdb8',[.07,.12,.16],.003,-.2,.7,.08,.1,.6)],(.98,.6),(.62,.74,.13,.9),(.36,-.55,.5,.38),(.27,-.45,.03),mul=None,pk=.72)
    s.o.append(tube([(.66,-.3,0),(.9,-.335,0),(1.12,-.33,0),(1.27,-.31,0)],[.075,.06,.045,.03],lambda P:mx('#4d474a','#e8d8cf',ss(-.33,-.28,P[:,1])),seg=12))
    for j in range(9):
        for g in(-1,1):p=V(.8+.052*j,-.295,g*(.045-.002*j));s.o.append(tube([p,p+V(0,.075,g*.008)],[.017,.004],'#fff6e6',seg=6,k=1))
    for t in(.78,.82,.86,.9):p=s.H(t);s.o.append(ball((.05,.035,.03),'#443e41',p,seg=8))
    s.o.append(ball((.06,.02,.03),'#2a2628',(1.3,.42,.08),seg=8));return s
J('Paus Sperma',4,4000,9999,_sperma)
# =============== PULAU BINTANG: laut dalam dan kutub
J('Lentera Laut',0,.01,.1,lambda i,r:kakap(i,r,'#34456f','#b9c6d8','#6f86b8',H=.34,W=.55,x=(.98,-.95),ek=(.4,.36,.55),pn=.2,pgr=(.4,.6),dpr=(.58,.8),mata=.13,kep=.5,mt=.13,ir='#5fa8d8',sisik=.4).pijar(11,-.72).pijar(6,-.2,.3,.9))
def _kapak(i,r):
    s=Ikan(i,r,'#5a6f88','#e6eff5','#a9c0d0');s.badan([(0,.1,.12,.06),(.05,.22,.28,.1),(.2,.32,.6,.15),(.38,.32,.72,.15),(.55,.24,.5,.1),(.7,.14,.2,.06),(.9,.09,.1,.04),(1,.09,.09,.03)],.85,-.85,[bar('#c9dae6',list(np.linspace(.2,.62,9)),.01,-1,.2,kuat=.6)],kilap=.9);s.ekor(.32,.3,.45);s.pg(.36,.5,.24,.4,.3);s.pg(.6,.85,.14,.3,.2,bw=1);s.dd(.32,.0,.34,.5,.22,.3);s.mata(.15,.55,.13,.35,'#8fe0ff',.15);s.mulut(.03,.2,.35);s.pijar(9,-.93,.16,.56,.026);return s
J('Kapak Perak',0,.01,.08,_kapak)
J('Es Bening',0,.3,2,lambda i,r:kakap(i,r,'#a9cfe0','#eefaff','#d6eefa',[bar('#7fa9c4',[.34,.5,.66,.82],.03,-.2,1,0,.08,.5)],H=.26,W=.8,x=(1.15,-1.05),ek=(.3,.36,-.05),pn=.24,pgr=(.27,.42),dpr=(.52,.9),rt=.2,mata=.09,kep=.2,mt=.18,sisik=0,em=.18,ir='#9fb8c4').pg(.48,.92,.2,.3,.2,rt=.3,n=22))
J('Cumi Kunang',0,.01,.1,lambda i,r:cumi(i,r,'#a83a5a','#ffc4c9','#ff8fa8',L=.75,sir=.42,tn=.8,titik=26,rad=.3))
J('Ubur Bulan',0,.2,2,lama('jelly','#a9c4ff','#f0f5ff','#c9b0ff'),'jelly')
def _gumpal(i,r):
    s=Ikan(i,r,'#e0a8a8','#f7d4cc','#d08f90');s.badan([(0,.3,.24,.28),(.03,.42,.34,.42),(.15,.5,.44,.52),(.32,.46,.46,.5),(.5,.32,.33,.34),(.75,.14,.15,.14),(1,.08,.08,.05)],.75,-.95,[lor('#c98486',2.5,.08,.2,kuat=.5)],insang=0,kilap=.4);s.ekor(.24,.3,-.2);s.pg(.5,.85,.13,.3,.2);s.dd(.36,-.3,.42,.9,.4,.15);s.o.append(ball((.14,.17,.13),'#e8b0ae',(.8,-.0,0),seg=16));s.mata(.13,.45,.075,.3,'#1d1a22',.35);s.o.append(tube([(.76-.55*abs(z)**2,-.17-.45*z*z,z) for z in np.linspace(-.32,.32,11)],.035,'#b86a70',seg=7));return s
J('Gumpal Laut',0,.5,4,_gumpal)
def _trip(i,r):
    s=kakap(i,r,'#7f86a0','#dfe2ec','#b9c0d8',[lor('#4f5672',5,.1,.1,kuat=.5)],H=.19,W=.75,x=(1.05,-1.),ek=(.3,.34,.4),pn=.26,pgr=(.38,.5),dpr=(.62,.72),mata=.03,kep=.3,mt=.14)
    for g in(-1,1):p=s.on(.4,-.8,g);s.o.append(tube([p,p+V(.1,-.5,g*.3),p+V(.16,-1.05,g*.48)],[.03,.02,.008],'#c9d0e6',seg=6));p=s.on(.26,.5,g);[s.o.append(tube([p,p+V(-.15,.3+.1*j,g*(.3+.1*j)),p+V(-.4,.5+.12*j,g*(.5+.12*j))],[.014,.01,.003],'#c9d0e6',seg=5)) for j in range(4)]
    p=s.cen(1);s.o.append(tube([p-V(.05,.08,0),p+V(-.2,-.6,0),p+V(-.22,-1.08,0)],[.03,.02,.008],'#c9d0e6',seg=6));return s
J('Tripod Dasar',0,.05,.5,_trip)
J('Buntut Tikus',0,.3,2.5,lambda i,r:belut(i,r,'#6a6f86','#c4c8d6','#565b74',T=[(0,.1,.06,.1),(.03,.2,.13,.18),(.1,.29,.25,.25),(.2,.3,.3,.24),(.4,.17,.18,.13),(.7,.07,.07,.05),(1,.012,.012,.01)],x=(1.,-1.7),am=.05,fr=5,pn=.08,pg=(.3,.98),mata=.1,mt=.08,ir='#6fd0e8',ml=.06,kasar=.01).pg(.17,.24,.36,.4,.4).dd(.2,-.1,.3))
J('Nautilus Malam',0,.3,1.5,lambda i,r:nautilus(i,r,'#a8432f','#fbf3e6','#e8b98f'))
J('Siput Palung',0,.05,.5,lambda i,r:belut(i,r,'#f0b8c4','#fff0f2','#f7d0da',T=[(0,.12,.12,.14),(.03,.2,.2,.22),(.12,.27,.3,.28),(.25,.27,.31,.26),(.5,.2,.2,.14),(.8,.1,.1,.05),(1,.03,.03,.02)],x=(.9,-1.35),am=.05,fr=5,pn=.13,pg=(.25,.985),mata=.045,mt=.08,ir='#1c1a22',ml=.05,em=.12).dd(.2,-.3,.36,.7,.42,.1))
def _pmc(i,r):
    s=Ikan(i,r,'#3a2c34','#5a4650','#4a3a44');s.badan([(0,.24,.3,.3),(.03,.38,.42,.4),(.15,.54,.54,.5),(.35,.55,.55,.48),(.58,.38,.4,.32),(.8,.18,.18,.14),(1,.11,.11,.06)],.85,-.85,[lor('#1f171d',4,.05,.12),blk('#120a0e',-.1,.045,-.75,.35,h=.01)],insang=0,kasar=.05,kilap=.1);s.ekor(.34,.38,-.2);s.pg(.68,.88,.22,.4,.3);s.pg(.7,.88,.2,.4,.3,bw=1);s.dd(.45,-.05,.26,.8,.24,.2);s.mata(.13,.62,.05,.3,'#c9e8f0')
    for j in range(22):
        q=2*PI*j/22;y=.36*S(q)-.06;z=.33*K(q);d=-1 if S(q)>0 else 1;s.o.append(tube([(.85-.0,y,z),(.93,y+d*.07,z*.95),(.92,y+d*(.17+.07*(j%3)),z*.9)],[.02,.014,.002],'#f2f0e0',seg=5,k=2))
    s.o.append(tube([(.845,.37*S(q)-.06,.34*K(q)) for q in np.linspace(0,2*PI,25)],.035,'#4a363f',seg=6,k=1,round_=False));return s.lampu(.1,.62,.085,'#8ff5ff',.75)
J('Pemancing Laut',1,1,8,_pmc)
J('Ular Palung',1,.1,1,lambda i,r:belut(i,r,'#2f4a6a','#8fb0c4','#3a5878',[rapi('#6fb0c8',30,4,.3,.1,.95,-1.,.4)],T=[(0,.1,.14,.08),(.03,.2,.2,.13),(.09,.23,.2,.14),(.2,.16,.16,.11),(.6,.13,.13,.09),(.9,.07,.07,.04),(1,.05,.05,.02)],x=(1.15,-1.45),am=.14,fr=5.5,pn=0,mata=.075,mt=.075,ir='#8fe0ff',ml=.09).gigi(.0,.075,-.35,-.1,5,.2,.014,(.12,-1,0)).gigi(-.0+.003,.07,-.6,-.4,5,.24,.015,(.1,1,0)).pijar(16,-.8,.12,.95,.016).ekor(.24,.24,.5,h=.05).pg(.18,.24,.22,.6,.4))
def _tar(i,r):
    s=Ikan(i,r,'#2c2430','#4a3c48','#3a3040');s.badan([(0,.2,.24,.18),(.04,.36,.36,.26),(.16,.5,.46,.32),(.34,.46,.42,.3),(.6,.28,.26,.18),(.85,.13,.13,.08),(1,.1,.1,.05)],.98,-.88,[lor('#4f4052',4,.08,.15,kuat=.6)],kasar=.03,kilap=.15);s.ekor(.36,.34,.35);s.pg(.32,.56,.24,.4,.25);s.pg(.68,.82,.13,.4,.3,bw=1);s.dd(.38,-.1,.36);s.mata(.13,.55,.045,.3,'#d8e0f0');s.mulutbulat(.97,-.07,.27,.2,14,.24,'#332838');return s
J('Gigi Taring',1,.2,2,_tar)
def _tab(i,r):
    s=kakap(i,r,'#3c4660','#77809a','#2f3850',H=.4,W=.62,x=(.95,-.95),ek=(.34,.34,.1),pn=.3,pgr=(.5,.72),dpr=(.62,.8),dpk=.8,mata=.03,kep=.2,mt=.05,dd=.5,sisik=.7)
    for g in(-1,1):s.o+=[tube([(.62,.12,g*.12),(.62,.3,g*.12)],[.1,.095],'#5a8a6a',seg=12,k=2),ball((.1,.07,.1),'#7dffa0',(.62,.32,g*.12),seg=14,em=.8)]
    s.o.append(tube([(.62+.33*K(q),.24+.0*S(q),.27*S(q)) for q in np.linspace(0,2*PI,25)],.012,'#cfeaf5',seg=5,k=1,round_=False));s.o+=[tube([(.62+.33*K(q),.24+.24*S(q),0) for q in np.linspace(0,PI,13)],.01,'#cfeaf5',seg=5,k=1),tube([(.62,.24+.24*S(q),.27*K(q)) for q in np.linspace(0,PI,13)],.01,'#cfeaf5',seg=5,k=1)];return s
J('Mata Tabung',1,.1,1,_tab)
J('Gurita Telinga',1,.5,6,lambda i,r:gurita(i,r,'#f0a04f','#ffe2b8','#ffc27a',telinga=1,selaput=1,L=.8))
def _pel(i,r):
    s=belut(i,r,'#26202c','#3f3444','#3a2f40',T=[(0,.05,.1,.08),(.015,.09,.34,.17),(.07,.12,.52,.25),(.15,.13,.44,.23),(.23,.12,.18,.14),(.35,.1,.11,.09),(.7,.05,.05,.04),(1,.012,.012,.01)],x=(1.25,-1.8),am=.2,fr=6,pn=.05,pg=(.28,.97),mata=.03,mt=.02,ir='#e0f0ff',ml=.15);s.o.append(ball(.05,'#ff7ad0',s.cen(.995),seg=10,em=1));return s
J('Belut Pelikan',1,.3,2,_pel)
def _nagal(i,r):
    s=belut(i,r,'#17151f','#241f2e','#2a2438',T=[(0,.1,.1,.09),(.03,.18,.17,.14),(.09,.2,.18,.15),(.2,.15,.15,.12),(.6,.13,.13,.1),(.9,.07,.07,.04),(1,.05,.05,.02)],x=(1.15,-1.5),am=.2,fr=6,pn=0,mata=.06,mt=.07,ir='#7fd0ff',ml=.1).pg(.76,.92,.24,.4,.3).pg(.76,.92,.24,.4,.3,bw=1).ekor(.26,.24,.5,h=.05).pijar(24,-.75,.1,.95,.017,'#5fb8ff').pijar(20,-.3,.12,.95,.012,'#ff5a7a').gigi(.0,.08,-.35,-.1,6,.11,.013).gigi(.004,.08,-.6,-.4,6,.11,.013,(.1,1,0));p=s.U(.05);s.o+=[tube([p,p+V(.1,-.35,0),p+V(.32,-.6,0),p+V(.6,-.62,0)],[.018,.014,.012,.01],'#3a3048',seg=6),ball((.09,.05,.05),'#ff5a7a',p+V(.66,-.62,0),seg=10,em=1)];return s
J('Naga Palung',1,.2,1.5,_nagal)
J('Cumi Vampir',1,.3,2,lambda i,r:gurita(i,r,'#8a1f2c','#c9485a','#3f0f1c',telinga=1,selaput=1,L=1.0))
J('Ubur Mahkota',1,1,9,lama('jelly','#d8242f','#ff9aa8','#ff5a3a','glow'),'jelly')
J('Hiu Lentera',1,.5,3,lambda i,r:hiuL(i,r,'#2a2834','#3a3648',C='#3a3648',H=.28,x0=1.15,x1=-1.15,mon=.25,kep=.5,W=1.,pd=.3,dor2=.3,ps=.5,ek=(.55,.5,.4),mt=.1,ei='#7dffb0',gg=0).pijar(16,-.8,.15,.9,.018,'#6fc8ff').pijar(9,-.45,.3,.7,.014,'#6fc8ff'))
def _oar(i,r):
    s=belut(i,r,'#c9d6e0','#eef4f8','#ff3a4a',[ttk('#3a4a6a',60,.02,.05,.97,-.9,1),bar('#8fa3b8',list(np.linspace(.08,.95,24)),.004,-1,1,.05,.03,.5)],T=[(0,.08,.09,.05),(.02,.17,.16,.08),(.06,.21,.2,.09),(.3,.2,.2,.085),(.7,.14,.14,.06),(1,.02,.02,.01)],x=(1.5,-2.3),am=.2,fr=9,pn=.13,pg=(.03,.99),mata=.06,mt=.03,ml=.03,dp=0,rt=.3,ir='#3a5a8a')
    for j in range(9):p=s.H(.012+.006*j)-V(0,.02,0);h=.75-.05*j;s.o+=[tube([p,p+V(-.12-.02*j,h*.6,0),p+V(-.42-.03*j,h,0)],[.014,.01,.007],'#ff3a4a',seg=5),ball((.04,.025,.01),'#ff6a7a',p+V(-.44-.03*j,h,0),seg=7)]
    for g in(-1,1):p=s.on(.07,-.8,g);s.o+=[tube([p,p+V(-.2,-.5,g*.12),p+V(-.55,-.85,g*.2)],[.013,.01,.007],'#ff3a4a',seg=5),ball((.06,.03,.012),'#ff6a7a',p+V(-.58,-.87,g*.2),seg=7)]
    return s
J('Raja Hering',2,60,250,_oar)
def _coel(i,r):
    s=kakap(i,r,'#2f4f7a','#5f7a9c','#2a456a',[lor('#dfe8f0',5,.2,.05,kuat=.85)],H=.42,W=.62,x=(1.1,-.8),ek=(.3,.2,-.2),pn=.32,pgr=(.32,.44),dpr=(.99,1),dpk=.05,mata=.08,kep=.35,mt=.13,sisik=.8,pe=.6,dd=.1,ir='#c9e06a')
    x=s.cen(1)[0];s.o.append(fan([(x+.1,.24,0),(x-.1,.12,0),(x-.42,.04,0),(x-.1,-.12,0),(x+.1,-.24,0)],[(x-.18,.52,0),(x-.42,.42,0),(x-.68,.05,0),(x-.42,-.42,0),(x-.18,-.52,0)],s.C,n=34,m=5));s.o.append(tube([(x+.1,0,0),(x-.3,0,0),(x-.5,0,0)],[.24,.1,.02],s.A,seg=10,flat=1))
    def lb(t,q,L,ang):
        for g in((-1,1) if ang else(0,)):
            p=s.on(t,q,g or 1,-.03) if g else(s.U(t) if q<0 else s.H(t));d=V(-.6,-.5 if q<0 else .6,g*ang);d/=np.linalg.norm(d);e=p+d*L*.55;s.o.append(tube([p,p+d*L*.3,e],[.08,.075,.045],s.A,seg=9));s.o.append(fan([p+d*L*.3+V(.07,0,0),e,p+d*L*.3-V(.07,0,0)],[p+d*L*.7+V(.16,0,0),p+d*L*1.1,p+d*L*.7-V(.2,0,0)],s.C,n=14,m=4,nrm=(0,0,1) if not g else(0,.6,g)))
    lb(.3,-.25,.6,.6);lb(.5,-.8,.5,.4);lb(.68,1,.5,0);lb(.72,-1,.5,0);return s
J('Coelacanth',2,40,110,_coel)
J('Cumi Raksasa',2,100,500,lambda i,r:cumi(i,r,'#a82f2a','#f0a08a','#8a2622',L=1.05,sir=.4,tn=1.5,rad=.3))
def _hantu(i,r):
    s=Ikan(i,r,'#77819c','#d3d8e6','#4a5370');s.badan([(0,.1,.1,.1),(.03,.2,.18,.18),(.12,.33,.3,.28),(.26,.34,.33,.27),(.5,.2,.2,.15),(.78,.08,.08,.05),(1,.02,.02,.012)],1.05,-1.75,[lambda s,k,t,v,z,P,no:mx_(k,hc('#33405e'),.8*np.max([np.exp(-((v-q-.25*S_(t*22+q*5))/.045)**2) for q in(.35,-.1)],0)*ss(.03,.06,t)*ss(.6,.4,t))],liuk=lambda t:(.06*S(t*6),0),insang=.2);s.pg(.24,.33,.52,.35,.4,duri=1);s.pg(.4,.82,.14,.3,.3,n=22);s.sabit(.26,-.25,.95,1.0,.5,.35,.35,e='#2f3850');s.dd(.52,-.7,.36,.5,.3);s.mata(.09,.35,.09,ir='#7dffc4').mulut(.035,-.7,-.4);return s
J('Hantu Laut',2,8,40,_hantu)
J('Layur Perak',2,3,15,lambda i,r:belut(i,r,'#b9c9d6','#f5fafd','#dfeaf2',T=[(0,.03,.05,.03),(.03,.1,.1,.05),(.09,.17,.15,.075),(.2,.18,.18,.075),(.6,.13,.13,.05),(1,.008,.008,.006)],x=(1.5,-1.95),am=.16,fr=7,pn=.12,pg=(.08,.93),rt=.6,mata=.06,mt=.065,ml=.06,dp=0,ir='#e8f0f5').gigi(.004,.05,-.4,-.15,5,.08,.012))
def _gob(i,r):
    s=hiuL(i,r,'#d89aa0','#f5d3cf',H=.3,x0=1.1,x1=-1.5,mon=.3,kep=.5,W=.75,pd=.24,ps=.42,ek=(.42,.75,.25),mt=.03,gg=0,mw=0,dor2=.24,pola=[lor('#b8707c',3,.08,.2,kuat=.5)]);s.o.append(fan([(1.12,.02,0),(.8,.24,0)],[(1.85,.17,0),(1.0,.27,0)],'#e0a8aa','#f0c4c0',n=9,m=6,wave=0,sc=0));s.o.append(tube([(.9,.12,0),(1.3,.12,0),(1.8,.165,0)],[.13,.075,.015],'#e0a8aa',seg=10));G=V(1.14,-.12,0)
    s.o.append(tube([(.78,-.1,0),(1.0,-.13,0),(1.2,-.14,0)],[.17,.13,.09],'#e8b0ae',seg=12));s.o.append(ball((.05,.08,.1),'#6a1822',(1.265,-.13,0),seg=12))
    for j in range(18):q=2*PI*j/18;s.o.append(tube([(1.26,-.13+.085*S(q),.1*K(q)),(1.36,-.13+.05*S(q),.08*K(q))],[.011,.002],'#fff8ea',seg=4,k=1))
    return s
J('Hiu Goblin',3,80,210,_gob)
J('Hiu Greenland',3,300,1000,lambda i,r:hiuL(i,r,'#6a6a70','#8f8f94',H=.37,x0=1.35,x1=-1.35,mon=.4,kep=.7,W=1.,pd=.2,dor2=.15,ps=.55,ek=(.75,.48,.45),mt=.03,ei='#cfe6e0',pola=[lor('#4f5058',3,.05,.15,kuat=.6),lor('#a9a9ae',7,.2,.1,4,kuat=.5)],kasar=.006))
J('Hiu Enam Insang',3,150,500,lambda i,r:hiuL(i,r,'#5f5648','#b0a48c',H=.35,x0=1.35,x1=-1.45,mon=.35,kep=.65,W=1.05,pd=.02,dor2=.3,ps=.6,ek=(.6,.85,.35),mt=.075,ei='#5ff0c0',ins=0,pola=[insangh((.19,.21,.23,.25,.27,.29),0,.6),grs('#8a7f6a',[.05],.03,.3,.98)]))
def _jumb(i,r):
    s=belut(i,r,'#4a3a34','#7a6458','#3f312c',T=[(0,.1,.1,.17),(.03,.15,.16,.23),(.1,.19,.2,.23),(.3,.17,.18,.16),(.7,.13,.13,.1),(1,.04,.04,.02)],x=(1.35,-1.85),am=.2,fr=6.5,pn=0,mata=.05,mt=.055,ir='#b8f0d0',ml=.1,kasar=.008);s.pg(.74,.86,.16,.7,.4);s.pg(.7,.86,.2,.5,.4,bw=1);x,y,z=s.cen(1);s.ekor(.12,.5,-.1,up=1.6);s.dd(.2,-.5,.3,.7,.3)
    for t in(.13,.147,.164,.181,.198,.215):
        for g in(-1,1):s.o.append(fan([s.on(t,q,g,-.01) for q in np.linspace(-.98,.6,7)],[s.on(t+.022,q,g,.045) for q in np.linspace(-.98,.6,7)],'#a83a3f','#e0707a',n=16,m=2,wave=.006,nrm=(1,0,0),sc=.4))
    s.gigi(.0,.08,-.25,-.05,9,.045,.012);return s
J('Hiu Berjumbai',3,30,110,_jumb)
def _mulb(i,r):
    s=hiuL(i,r,'#3a3a46','#c4c0c4',T=[(0,.2,.28,.33),(.02,.27,.34,.39),(.1,.37,.4,.42),(.22,.42,.4,.42),(.38,.43,.38,.4),(.55,.35,.31,.32),(.74,.2,.18,.18),(.9,.1,.09,.1),(1,.09,.08,.05)],x0=1.2,x1=-1.45,pd=.28,ps=.8,ek=(1.0,.7,.35),mt=.045,gg=0,mw=0,batas=(-.4,-.1),ei='#d8e6f0');s.mulutbulat(1.2,-.04,.2,.3,0,c='#dfe2ea');s.o.append(ball((.16,.07,.2),'#8a4a58',(1.13,-.15,0),seg=14));return s
J('Hiu Mulut Besar',3,300,1200,_mulb)
J('Cumi Kolosal',3,250,700,lambda i,r:cumi(i,r,'#c9402f','#ffb39a','#e0604a',L=.95,sir=.72,tn=1.25,rad=.44))
def _paruh(i,r):
    s=paus(i,r,'#5f6a7a','#aeb6c0',[(0,.05,.05,.05),(.05,.09,.08,.075),(.1,.13,.11,.11),(.16,.27,.18,.2),(.28,.34,.31,.29),(.46,.37,.36,.34),(.68,.24,.25,.22),(.88,.1,.11,.1),(1,.05,.05,.05)],(1.45,-1.4),[lor('#d8dee4',5,.26,.06,kuat=.7),bar('#e6ebef',[.35,.42,.5,.57,.63],.003,-.2,.9,.12,.05,.7)],(.8,.44),(.63,.71,.2,.8),(.3,-.55,.42,.22),(.2,.0,.03),mul=(.14,-.4,.2))
    for g in(-1,1):s.o.append(tube([s.on(.055,-.1,g),s.on(.055,.6,g,.01)+V(.01,.05,0)],[.022,.006],'#fff6e4',seg=6,k=1))
    return s
J('Paus Paruh',3,500,2000,_paruh)
def _biru(i,r):
    T=[(0,.03,.05,.12),(.02,.06,.12,.2),(.08,.12,.21,.28),(.2,.21,.33,.33),(.34,.27,.36,.33),(.52,.26,.27,.27),(.72,.17,.17,.17),(.9,.08,.08,.08),(1,.06,.06,.05)]
    return paus(i,r,'#4f7fa8','#a9c6d8',T,(1.85,-1.75),[alur(.4,38,-.15,.55),lor('#8fb8d2',7,.1,.12,kuat=.6,v0=-.4),lor('#3a648c',6,.16,.12,3,kuat=.55,v0=-.3)],(.98,.5),(.77,.82,.12,1.),(.32,-.5,.62,.2),(.185,-.1,.028),mul=(.2,.15,-.2),batas=(-.55,-.2),pk=.85)
J('Paus Biru',4,6000,9999,_biru)
def _narwal(i,r):
    T=[(0,.1,.1,.11),(.02,.18,.17,.18),(.08,.29,.25,.26),(.2,.33,.33,.32),(.42,.38,.4,.37),(.62,.3,.31,.29),(.82,.15,.16,.15),(1,.06,.06,.06)]
    s=paus(i,r,'#6d7788','#f0f3f5',T,(1.0,-1.35),[lor('#2c3240',6,.02,.08,kuat=.85,v0=-.2),lor('#2c3240',9,.12,.06,3,kuat=.8),lor('#eef2f4',5,.18,.06,7,kuat=.7)],(.78,.44),None,(.28,-.55,.42,.3),(.13,-.05,.032),mul=(.08,-.4,.0),batas=(-.4,.2));U=np.linspace(0,1,60);R=lambda u:.055*(1-u)+.008
    s.o.append(tube([(.95+1.65*u,.02+.06*u,0) for u in U],[R(u) for u in U],lambda P:mx('#fffaf0','#e0cda4',ss(1.2,.9,P[:,0])),seg=12,k=1))
    for f in(0,PI):s.o.append(tube([(.97+1.58*u,.02+.06*u+R(u)*.98*S(u*58+f),R(u)*.98*K(u*58+f)) for u in np.linspace(0,1,150)],[.016*(1-u)+.004 for u in np.linspace(0,1,150)],'#c9ae7c',seg=5,k=1))
    return s
J('Paus Narwal',4,600,1900,_narwal)
if __name__=='__main__':
    want=[34]*4;assert len(Q)==136,len(Q)
    for p in range(4):
        c=[sum(q[1]==r for q in Q[p*34:p*34+34]) for r in range(5)];assert c==[10,10,5,7,2],(p,c)
    old=[q[0] for q in FI.FL];assert len({*old,*[q[0] for q in Q]})==186
    a,b,k=map(int,sys.argv[1:4]);pil=sys.argv[4:] # potongan k dari b; opsional daftar nama
    reset();bad=[]
    for n,(nm,r,lo,hi,f,sh) in enumerate(Q):
        if pil and nm not in pil or not pil and not(a<=n<b and n%4==k):continue
        n0=set(bpy.data.objects)
        try:
            o=f(n+50,r)
            if isinstance(o,Ikan):o.fin()
        except Exception as e:
            import traceback;bad.append(nm);print('GAGAL',nm,traceback.format_exc()[-500:],flush=True)
            for q in set(bpy.data.objects)-n0:bpy.data.objects.remove(q)
    os.makedirs(OUT+'/laut',exist_ok=True);pickle.dump(DB,open(f'{OUT}/laut/{a}_{k}.pkl','wb'));print('selesai',len(DB),'gagal',bad)
