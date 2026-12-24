import json,hashlib,re,glob,os
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
i=Image.open('/home/user/missions42/icone.png').convert('RGB')
for s in(180,192,512):i.resize((s,s),Image.LANCZOS).save(f'icone{s}.png')
l=Image.open('/home/user/missions42/coyote_logo.png').convert('RGB').resize((720,720),Image.LANCZOS);l.save('coyote.jpg',quality=90)
json.dump(dict(name='Missions 42',short_name='Missions 42',start_url='./',scope='./',display='fullscreen',background_color='#0a0b0d',theme_color='#0a0b0d',icons=[dict(src=f'icone{s}.png',sizes=f'{s}x{s}',type='image/png') for s in(192,512)]),open('manifest.json','w'))
h=lambda f:hashlib.sha256(open(f,'rb').read()).hexdigest()[:10]
F={f:[h(f),os.path.getsize(f)] for f in sorted(glob.glob('*.bin'))}
P={}
for f in F:P.setdefault(re.match(r'[a-z]+',f)[0],[]).append(f)
s=open('modele.html').read().replace('/*FICHIERS*/',json.dumps(F)).replace('/*PAQUETS*/',json.dumps(P));open('index.html','w').write(s)
v=hashlib.sha256((s+h('godot.js')).encode()).hexdigest()[:10];open('sw.js','w').write(open('modele_sw.js').read().replace('VERSION',v));open('.nojekyll','w').close()
print(v,round(sum(x[1] for x in F.values())/1e6),'Mo',list(P))
