#!/usr/bin/env python3
"""Rakit versi Play Store dari folder ../game, hasilnya di ../publik."""
import base64,hashlib,json,os,re,shutil,sys
A=os.path.dirname(os.path.abspath(__file__));G=os.path.join(A,'..','game');P=os.path.join(A,'..','publik');os.makedirs(P,exist_ok=True)
rd=lambda f,m='r':open(os.path.join(G,f),m).read()
def ganti(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:90]);return s.replace(a,b)
b=rd('build.py');L=eval(re.search(r"for f in(\[[^\]]+\])",b).group(1));i=L.index('laut.js')
src={f:rd(f) for f in L}
m=src['main.js']
m=ganti(m,"const save=()=>{sv.last=Date.now();","const save=()=>{if(AWN&&AWN.beku)return;sv.last=Date.now();")
m=ganti(m,"catch(e){saveOk=false}};","catch(e){saveOk=false}if(AWN)awanKotor()};")
m=ganti(m,"if(D.ac=='out')return logout();if(D.ac){b.disabled=true;setTimeout(()=>{sv.acc='google';save();snd('win',1);toast('Google terkait (mode uji)');if(tab=='set')draw()},800);return}","if(D.ac=='out')return awKeluar();if(D.ac=='hapus')return awHapus();if(D.ac)return awKait(b);")
src['main.js']=m
o=src['online.js']
o=ganti(o,"'Google (mode uji)'","'Google'")
o=re.sub(r"function login\(k\)\{if\(lgB\)return;audio\(\);.*?setTimeout\(go,900\)\}",lambda _:"function login(k){return awMasuk(k)}",o,count=1,flags=re.S);assert 'awMasuk' in o
o=ganti(o,"if(P.sail)return toast('Sandar dulu di dermaga');unhold(1);micOff()","if(P.sail){toast('Sandar dulu di dermaga');return false}unhold(1);micOff()")
o=ganti(o,"const n=clean($('#nm').value,NMAX);if(n.length<2){$('#nme').textContent='Username minimal 2 huruf';return}if(kasar(n)){$('#nme').textContent='Username itu nggak boleh dipakai';return}sv.nick=n;save();$('#nm').blur();MK=0;titleUi();start()};","awKirimNama()};")
src['online.js']=o
s=src['setelan.js']
s=ganti(s,"sv.acc=='google'?'Belum tersambung ke Google beneran, nunggu game rilis':'Progres tersimpan di browser ini'","awJam()+(sv.acc=='google'?'':'. Kaitkan Google biar nggak ilang kalau ganti HP')")
s=ganti(s,"+row('auto','Balikin semua setelan'","+row('user','Aturan main dan privasi','Data apa yang disimpan dan apa yang nggak boleh','<span class=\"tauw\"><a class=\"tau\" href=\"aturan.html\" target=\"_blank\" rel=\"noopener\">Aturan</a><a class=\"tau\" href=\"privasi.html\" target=\"_blank\" rel=\"noopener\">Privasi</a></span>')+row('auto','Balikin semua setelan'")
s=ganti(s,"'Paling panjang 15 karakter, kelihatan sama pemain lain'","'2 sampai 15 karakter, nggak boleh kembar'")
s=ganti(s,"""'<button data-ac="out" class="rd2">Keluar</button>');""","""'<button data-ac="out" class="rd2">Keluar</button>')+row('user','Hapus akun','Progres dan username dihapus selamanya','<button data-ac="hapus" class="rd2">Hapus</button>');""")
s=ganti(s,"if(n.length<2){e.value=sv.nick;return toast('Username minimal 2 huruf')}if(kasar(n)){e.value=sv.nick;return toast('Username itu nggak boleh dipakai')}sv.nick=e.value=n;save();pubL();pubS();toast('Username diganti jadi '+n)","e.disabled=true;awNama(n).then(x=>{e.disabled=false;if(x){e.value=sv.nick;return toast(x,3)}sv.nick=e.value=n;save();pubL();pubS();toast('Username diganti jadi '+n)})")
src['setelan.js']=s
c=src['chat.js']
c=ganti(c,"const C=window.claude;","const C=window.claude||KRN;")
src['chat.js']=open(os.path.join(A,'mabar.js')).read()+'\n'+c
v=src['voice.js']
v=ganti(v,"'Akses kamu belum bisa kirim suara. Minta akses Contributor ke pemilik game'","'Suara ditolak server, coba buka ulang gamenya'")
v=ganti(v,"Mic belum diizinin. Kalau di aplikasi Claude, coba buka lewat browser","Mic belum diizinin. Nyalain izin mic buat situs ini di browser")
src['voice.js']=v
src['admin.js']=ganti(src['admin.js'],"Kalau nggak nyambung juga, buka gamenya dari claude.ai.","Kalau nggak nyambung juga, cek internet kamu.")
# berkas berat ditaruh terpisah, namanya pakai sidik isinya: selama isinya sama, HP nggak ngunduh ulang walau game-nya update
shutil.rmtree(os.path.join(P,'aset'),ignore_errors=True);os.makedirs(os.path.join(P,'aset'))
def aset(n,x,b):
    f=f'aset/{n}-{hashlib.sha1(b).hexdigest()[:10]}.{x}';open(os.path.join(P,f),'wb').write(b);return f
b64d=lambda f:base64.b64decode(rd(f))
LD,MB,AT=aset('irit','bin',b64d('lod.b64')),aset('model','bin',b64d('models.b64')),aset('kulit','webp',rd('atlas.webp','rb'))
src['laut.js']=re.sub(r"'(ikan/(\w+)\.txt)'",lambda m:"'"+aset('ikan-'+m[2],'bin',b64d(m[1]))+"'",src['laut.js']);assert src['laut.js'].count("'aset/ikan-")==5
g='\n'.join(src[f] for f in L)+'\n'+open(os.path.join(A,'awan.js')).read()+'\n'+open(os.path.join(A,'baru.js')).read()
g=g.replace('/*BUSANA*/',rd('busana.js')+rd('asesoris.js')).replace('__DEBUR__',rd('debur.json')).replace('__AWAN__',json.dumps({k:aset('langit-'+k,'webp',rd('langit/'+k+'.webp','rb')) for k in['cerah','kabut','senja','malam','hujan','badai']})).replace('__KRISTAL__',rd('kristal.json')).replace('__SPRITE__',rd('sprite.json'))
p=rd('page.html')
p=ganti(p,'<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>','<script src="three.min.js"></script><script src="firebase.js"></script><script src="firebase-config.js"></script>/*UJI*/')
p=re.sub(r'<meta name="claude:search"[^>]*>','',p)
# kartu waktu linknya dibagiin. Harus paling atas: WhatsApp cuma baca bagian awal halaman
A0='https://mancing-bae.web.app/';J='Mancing Bae';K='Game mancing 3D bareng teman. Gratis, langsung main di HP tanpa instal.'
p=ganti(p,'<meta charset="utf-8">',f'<meta charset="utf-8"><meta name="description" content="{K}"><link rel="canonical" href="{A0}"><meta property="og:type" content="website"><meta property="og:site_name" content="{J}"><meta property="og:title" content="{J}"><meta property="og:description" content="{K}"><meta property="og:url" content="{A0}"><meta property="og:image" content="{A0}bagikan.jpg"><meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="id_ID"><meta name="twitter:card" content="summary_large_image">')
p=ganti(p,'<small>Tombol Google masih mode uji, belum nyambung ke akun beneran.</small></div>','</div><small id="awt" role="status"></small>')
p=ganti(p,'<div id="title">','<div id="title"><p id="tln"><a href="aturan.html" target="_blank" rel="noopener">Aturan main</a><a href="privasi.html" target="_blank" rel="noopener">Privasi</a></p>')
p=ganti(p,'<div id="title">','<div id="awd" hidden role="alertdialog" aria-modal="true"></div><div id="title">')
p=p.replace('</style>',"""#tln{position:absolute;right:calc(16px + var(--sr));bottom:calc(8px + var(--sb));margin:0;font:16px/1.3 H,sans-serif;white-space:nowrap;text-shadow:0 1px 3px #04182c,0 0 8px #04182caa;z-index:3}#tln a{color:#fff;display:inline-block;padding:10px 9px}#pb .tauw{display:flex;gap:7px}#pb .tau{display:inline-flex;align-items:center;min-height:44px;padding:0 14px;background:#26385c;color:#fff8e6;border-radius:3px;text-decoration:none}#awd{position:absolute;inset:0;z-index:90;display:grid;place-items:center;background:#0b1626b0}#awd[hidden]{display:none}#awd>div{width:min(460px,86%);max-height:88%;overflow:auto;padding:18px 20px;background:#f3e6c4;color:#26385c;border:3px solid #26385c;border-radius:6px;box-shadow:0 0 0 4px #f3e6c4,0 12px 40px #0008}#awd b{display:block;font-size:21px;line-height:1.2}#awd p{margin:8px 0 16px;font-size:16px;line-height:1.4;color:#26385c}#awd nav{display:flex;gap:10px;justify-content:flex-end;flex-wrap:wrap}#awd button{min-height:46px;padding:0 16px;font:inherit;font-weight:700;color:#26385c;background:#fff8e6;border:2px solid #26385c;border-radius:5px}#awd .yl{background:#26385c;color:#fff8e6}#awd .rd2{background:#bf3a2b;color:#fff8e6}#awt:empty{display:none}#title button:disabled{opacity:.55}
</style>""",1)
p=p.replace('/*FONT*/',base64.b64encode(rd('font.woff2','rb')).decode()).replace('/*MODELS*/',rd('renang.js')+rd('muka.js')+rd('models.js')).replace('/*LOD*/',LD).replace('/*B64*/',MB).replace('/*UKUR*/',str(len(b64d('models.b64')))).replace('/*ATLAS*/',AT).replace('/*GAME*/',g)
p=ganti(p,'<style>',f'<link rel="preload" as="fetch" crossorigin href="{LD}"><link rel="preload" as="fetch" crossorigin href="{MB}"><link rel="preload" as="fetch" crossorigin href="{AT}"><style>')
w=lambda f,t:open(os.path.join(P,f),'w').write(t)
# nomor versi = sidik isi halaman, dipakai baru.js buat tahu ada pembaruan
V=hashlib.sha1(p.encode()).hexdigest()[:12];p=ganti(p,'/*UJI*/','/*UJI*/<script>window.VERSI="'+V+'"</script>');w('versi.json',json.dumps({'v':V}))
w('index.html',p.replace('/*UJI*/','').replace('/*TEST*/','').replace('/*GAMEB*/',''))
U=os.path.join(A,'uji');os.makedirs(U,exist_ok=True)
open(os.path.join(U,'uji.html'),'w').write(p.replace('/*UJI*/','<script>window.FBE=1</script>').replace('/*TEST*/','window.E=s=>eval(s);R.debug.checkShaderErrors=true;if(window.TANPATU=!/tutor/.test(location.hash))MINL.auto=1;').replace('/*GAMEB*/',''))
shutil.copy(os.path.join(A,'firebase-config.js'),P)
for f in['firebase.js','three.min.js']:shutil.copy(os.path.join(A,'pustaka',f),P)
for f in['manifest.webmanifest','ikon-192.png','ikon-512.png','bagikan.jpg','privasi.html','aturan.html']:shutil.copy(os.path.join(A,'pasang',f),P)
shutil.rmtree(os.path.join(P,'ikan'),ignore_errors=True)
for d in['suara','gambar']:shutil.rmtree(os.path.join(P,d),ignore_errors=True);shutil.copytree(os.path.join(G,d),os.path.join(P,d),dirs_exist_ok=True)
print('index',len(p)//1024,'KB')
