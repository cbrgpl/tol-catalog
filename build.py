"""Собрать автономную библиотеку из art и демонстрационных GIF."""
import sys
import json
import re
import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ART = ROOT.parent / 'art'
OUT = ROOT / 'dist'
scenes = {p.stem[3:]: p for p in (ROOT / 'scenarios').glob('*.gif')}
items = []
used = set()


def media(path):
    name = path.relative_to(ROOT if path.is_relative_to(ROOT) else ART)
    dest = site / 'media' / name
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(path, dest)
    return dest.relative_to(site).as_posix()


def entry(card, group):
    folder = card.parent
    key = folder.name
    body = card.read_text()
    title = body.splitlines()[0].removeprefix('# ').strip()
    if group == 'abilities' and key.startswith('shot-'):
        group = 'shots'
    if group == 'abilities' and '../../units/' not in body and '../../buildings/' not in body:
        group = 'effects'
    role = re.search(r'^\| Роль \| ([^|]+)', body, re.M)
    description = role[1].strip() if role else ''
    if group in ('abilities', 'effects', 'shots', 'auras'):
        description = body.split('## Рисунок и движение')[1].strip().split('\n')[0]
    links = re.findall(r'\.\./\.\./(?:units|buildings)/([\w-]+)/', body)
    if group == 'shots':
        links = [tower for tower, shot in shots.items() if key == 'shot-' + shot['style']]
    pics = [folder / name for name in ('review/collection/master.png','master.png','icon.svg')]
    pics = [p for p in pics if p.exists()]
    if group in ('environment','textures'):
        variants = sorted(p for p in (folder / 'scene').glob('*.png') if not p.name.startswith('shadow-'))
        variants.sort(key=lambda p: p.stem not in ('master','base'))
        pics.extend(variants or sorted(folder.glob('*.png')))
    if not pics and (folder/'references/master.png').exists():
        pics.append(folder/'references/master.png')
    movies = sorted((folder/'gifs').glob('*.gif'),key=lambda p:(p.stem!='motion',p.stem!='idle',p.name))
    if group in ('abilities','effects','shots') and title in scenes:
        movies.insert(0,scenes[title])
        used.add(title)
    movies.extend(sorted(p for p in (folder/'animations/128').glob('*.png') if 'atlas' not in p.name))
    return dict(id=key,group=group,title=title,info=description,links=links,
                pics=list(map(media,pics)),movies=list(map(media,movies)),doc=media(card))


# Игровые состояния из clips.json и фазы боевых эффектов.
GAME_CLIPS = {
    'units': {'idle', 'move', 'attack', 'cast', 'death'},
    'buildings': {'idle', 'attack', 'activate', 'damage', 'spawn', 'destroy', 'ruin-destroy', 'restore'},
    'environment': {'idle', 'gust', 'strong-gust'},
}
EFFECT_PHASES = {'cast', 'projectile', 'impact', 'persistent', 'expire'}


def is_clip(group, path):
    file = Path(path)
    if file.suffix == '.png':
        return file.stem in EFFECT_PHASES
    return file.stem.removesuffix('-alt') in GAME_CLIPS.get(group, ())


def render(site, items):
    labels = {f.stem:json.loads(f.read_text()) for f in (ROOT/'i18n').glob('*.json')}
    assert len(labels)==9 and all(v.keys()==labels['ru'].keys() for v in labels.values())
    for item in items:
        item['movies'] = [path for path in item['movies']
                          if path.startswith('media/scenarios/') or is_clip(item['group'], path)]
        for path in [*item['pics'], *item['movies'], item['doc'], item.get('poster', item['doc'])]:
            if not (site/path).is_file():
                raise FileNotFoundError(path)
    (site/'data.js').write_text('const library = '+json.dumps(dict(items=items,labels=labels),ensure_ascii=False))
    for file in ('index.html','app.js','style.css'):
        shutil.copyfile(ROOT/file,site/file)
    shutil.copyfile(site/'index.html',site/'animations.html')


if sys.argv[1:] == ['--site-only']:
    render(OUT, json.loads((OUT/'items.json').read_text()))
    sys.exit()

from PIL import Image

shots = json.loads((ART / 'buildings/shots.json').read_text())
effects = json.loads((ART / 'effects/catalog.json').read_text())['assets']
with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
    site = Path(tmp) / "site"
    for group in ['units','buildings','environment','abilities','auras','icons','textures']:
        for card in sorted((ART/group).glob('*/description.md' if group!='icons' else 'abilities/*/description.md')):
            items.append(entry(card,group))
    items.append(dict(id='combat',group='effects',title=(ART/'effects/readme.md').read_text().splitlines()[0][2:],
                      info='',links=[],pics=[media(ART/'effects/field.png'),media(ART/'effects/sheet.png')],
                      movies=[media(ART/'effects/gifs/motion.gif')],doc=media(ART/'effects/readme.md')))
    assert used == scenes.keys() and len(used)==72
    assert all(any(i['id']==k and i['movies'] for i in items) for k in effects)
    for i in items:
        if not i['pics']:
            demo = next(a for a in items if a['group']=='abilities' and i['id'] in a['links'])
            i['movies'] = demo['movies'][:1]
        if i["movies"] and i["movies"][0].startswith("media/scenarios/"):
            with Image.open(site / i['movies'][0]) as frame:
                frame.seek(16)
                i['poster'] = i['group']+'-'+i['id']+'.png'
                frame.crop((0,60,576,262)).save(site / i['poster'])
    (site/'items.json').write_text(json.dumps(items, ensure_ascii=False, indent=2)+'\n')
    render(site, items)
    if OUT.exists():
        OUT.rename(Path(tmp) / 'previous')
    site.rename(OUT)
    print(len(items),sum(len(i['movies']) for i in items))
