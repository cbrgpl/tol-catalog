const $ = selector => document.querySelector(selector)
const gallery = location.pathname.endsWith('animations.html')
const params = new URLSearchParams(location.search)
const lang = Object.hasOwn(library.labels, params.get('lang')) ? params.get('lang') : 'ru'
const t = library.labels[lang]
const dialog = $('dialog')
const groups = ['all','units','buildings','environment','abilities','effects','shots','auras','icons','textures']
if (gallery) {
  for (const item of library.items) {
    item.movies = item.movies.filter(path => !path.startsWith('media/scenarios/'))
  }
}
const source = library.items.filter(item => !gallery || item.movies.length)
if (!gallery) groups.splice(1,0,'scenarios')
let group = !gallery && location.hash==='#scenarios' ? 'scenarios' : 'all', visible, current
function matches(item,key) {
  if (key==='scenarios') return item.group!=='buildings' && item.movies[0]?.startsWith('media/scenarios/')
  return key==='all' || item.group===key
}
const button = (parent, label, click) => {
  const el = document.createElement('button')
  el.textContent = label
  el.onclick = click
  parent.append(el)
  return el
}
document.documentElement.lang = lang
document.title = t[gallery ? 'gallery':'catalog'] + ' · ' + t.brand
$('#brand').textContent = t.brand
document.querySelectorAll('nav a').forEach((link,i) => {
  link.textContent = i ? t.gallery : t.catalog
  link.search = location.search
  if (Boolean(i) === gallery) link.setAttribute('aria-current','page')
})
for (const code of Object.keys(library.labels)) $('#lang').add(new Option(code.toUpperCase(),code,false,code===lang))
$('#lang').ariaLabel = t.language
$('#lang').onchange = e => location.search = '?lang='+e.target.value
$('input').ariaLabel = $('input').placeholder = t.search
$('input').oninput = render
for (const key of groups) {
  const count = source.filter(i => matches(i,key)).length
  if (!count) continue
  const b = button($('aside'), t[key], () => {group=key;location.hash=key==='scenarios'?'scenarios':'';render();window.scrollTo(0,0)})
  b.dataset.group = key
  b.append(Object.assign(document.createElement('span'),{textContent:count}))
}
function render() {
  const term = $('input').value.trim().toLowerCase()
  visible = source.filter(i => matches(i,group) &&
    [i.title,i.id,...i.links].join(' ').toLowerCase().includes(term))
  document.querySelectorAll('aside button').forEach(b => b.setAttribute('aria-pressed', b.dataset.group===group))
  $('h1').textContent = (group==='all'?t[gallery?'gallery':'catalog']:t[group])+' · '+visible.length
  $('#empty').textContent = visible.length?'':t.empty
  $('#grid').replaceChildren()
  for (const item of visible) {
    const card = button($('#grid'),item.title,()=>openItem(item))
    const poster = group==='scenarios' ? item.poster : item.pics[0] || item.poster
    const img = Object.assign(new Image(),{loading:'lazy',alt:'',src:poster})
    const preview = document.createElement('div')
    preview.append(img)
    card.prepend(preview)
    const caption = document.createElement('small')
    caption.textContent = !item.pics.length?t.scenario:t[item.group]
    card.append(caption)
    if (item.movies.length) {
      const badge = document.createElement('span')
      badge.textContent = '▶ '+item.movies.length
      preview.append(badge)
      if (gallery && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
        card.onmouseenter = () => img.src=item.movies[0]
        card.onmouseleave = () => img.src=poster
      }
    }
  }
}
function openItem(item) {
  current=item
  $('h2').textContent=item.title
  $('#code').textContent=t[item.group]+' / '+item.id
  $('#doc').href=item.doc
  $('#clips').replaceChildren()
  const files=gallery ? item.movies : group==='scenarios' ? [...item.movies,...item.pics] : [...item.pics,...item.movies]
  for (const path of files) {
    const name=path.split('/').pop().split('.')[0]
    const scene=path.startsWith('media/scenarios/')
    const label=scene?t.scenario:['master','icon'].includes(name)?t.image:
      Object.hasOwn(t,name.replace('-alt',''))?t[name.replace('-alt','')]+(name.endsWith('-alt')?' B':''):name
    const b=button($('#clips'),label,()=>{
      $('#art').src=path
      $('#art').alt=item.title
      $('#info').textContent=[scene?t.note:'',item.info].filter(Boolean).join(' ')
      $('#download').href=path
      $('#download').download=item.id+'-'+path.split('/').pop()
      for (const el of $('#clips').children) el.setAttribute('aria-pressed',el===b)
    })
  }
  $('#clips').firstChild.click()
  $('#links').replaceChildren()
  for(const other of source) {
    if (other!==item && (item.links.includes(other.id)||other.links.includes(item.id)||other.id===item.id))
      button($('#links'),t[other.group]+' · '+other.title,()=>openItem(other))
  }
  if(!dialog.open) dialog.showModal()
  dialog.scrollTop=0
  $('#close').focus({preventScroll:true})
}
for(const id of ['prev','next','close']) $('#'+id).ariaLabel=t[id]
$('#download').textContent=t.download
$('#doc').textContent=t.doc
$('#close').onclick=()=>dialog.close()
dialog.onclose=()=>$('#art').removeAttribute('src')
function move(delta) {
  const list=visible.includes(current)?visible:source
  openItem(list[(list.indexOf(current)+delta+list.length)%list.length])
}
$('#prev').onclick=()=>move(-1)
$('#next').onclick=()=>move(1)
dialog.onkeydown=e=>{
  if(e.key==='ArrowRight') move(1)
  if(e.key==='ArrowLeft') move(-1)
}
render()
