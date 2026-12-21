"""Generate a separate ShopSieg preview without touching production files."""
from pathlib import Path
import csv, json, hashlib, argparse, re
from html import escape
from urllib.parse import urlsplit
here=Path(__file__).resolve().parent
root=here.parent
parser=argparse.ArgumentParser()
parser.add_argument('--originals',action='store_true',help='Use private originals in a local copy only')
args=parser.parse_args()
products=json.loads((here/'products.json').read_text(encoding='utf8'))
html=(root/'index.html').read_text(encoding='utf8')
seen=set()
links=set()
def check(ok,key):
    if not ok: raise ValueError('Ungültiger Eintrag '+str(key))
for p in products:
    k=p['offerId']
    check(k.isdigit() and k not in seen and p['description'].strip(),k)
    seen.add(k)
    cat=p['categoryId']
    check(cat in ('technik','business','fitness','lifestyle','reisen','werkzeug'),k)
    check(p['locale']=='de' and p['currency']=='EUR' and p['cartConversionPct']>=5 and p['eurPerCart']>=1,k)
    check(0<=p['refundPct']<=100 and 0<p['commissionPct']<=100 and p['publish'] is False,k)
    check(p['image']==cat+'.jpg' and p['rights'] and p['checkedOn'],k)
    v=p['verification']
    check(v['partnerStatus']=='Genehmigt' and v['accountLinkMatches'] and p['productId'].isdigit(),k)
    stage=v['attributionStage']
    check(stage in ('none','checkout','registration'),k)
    check(v['checkoutAffiliateId']==('shopsieg0c945' if stage=='checkout' else None),k)
    check(v['registrationLinkAffiliateId']==('shopsieg0c945' if stage=='registration' else None),k)
    url=p['affiliateUrl']
    check(p['status']=='aktiv' and url not in links,k)
    links.add(url)
    u=urlsplit(url)
    sales=urlsplit(p['salesUrl'])
    check(u.scheme=='https' and not u.username and not u.query and (
        (u.netloc=='www.digistore24.com' and u.path=='/redir/'+p['productId']+'/shopsieg0c945/' and not u.fragment)
        or (u.netloc==sales.netloc and u.path.rstrip('/')==sales.path.rstrip('/') and u.fragment=='aff=shopsieg0c945')),k)
    if p.get('privateAsset') and args.originals:
        asset=p['privateAsset']
        check(re.fullmatch('original/'+k+r'\.(jpg|png)',asset['file']),k)
        check(hashlib.sha256((root/asset['file']).read_bytes()).hexdigest()==asset['sha256'],k)
def card(p):
    original=args.originals and p.get('privateAsset')
    name=escape(p['name'])
    href=escape(p['affiliateUrl'],quote=True)
    label='Zum Angebot →'
    content=f'<h4>{name}</h4><p>{escape(p["description"])}</p>'
    if original:
        content=f'<a href="{href}" target="_blank" rel="sponsored noopener noreferrer"><img src="{original["file"]}" alt="{name}" style="width:100%;height:auto"></a>'+content
    return (f'<article class="ss-amazon-card" data-ds24="{p["offerId"]}">'+content+
        f'<a class="secondary-btn" href="{href}" target="_blank" rel="sponsored noopener noreferrer">{label}</a>'
        '<span class="ss-card-ad">Werbung · Digistore24</span></article>')
for cat in dict.fromkeys(p['categoryId'] for p in products):
    group=[p for p in products if p['categoryId']==cat]
    anchor='id="produkte-'+cat+'"'
    check(html.count(anchor)==1,cat)
    start=html.index(anchor)
    end=html.index('</section>',start)
    visual='' if 'ss-category-visual' in html[start:end] else f'<figure class="ss-category-visual"><img src="{cat}.jpg" alt="Symbolbild zum Themenbereich" loading="lazy"><figcaption>Symbolbild zum Themenbereich</figcaption></figure>'
    block='<h3>'+escape(group[0]['category'])+' · Digistore24</h3>'+visual+'<div class="ss-amazon-grid">'+''.join(map(card,group))+'</div>'
    html=html[:end]+block+html[end:]
html=html.replace('</head>','<meta name="robots" content="noindex,nofollow"></head>',1)
html=html.replace('<main>', '<main><p>Entwicklungsvorschau · Werbung · Persönliche Provisionslinks</p>',1)
out=root/('digistore24-privat.html' if args.originals else 'digistore24-vorschau.html')
out.write_text(html.rstrip('\n')+'\n\n',encoding='utf8')
fields={'offerId':'ID','name':'Produkt','category':'Kategorie','description':'Beschreibung','commissionPct':'Provision %','cartConversionPct':'Cart %','eurPerCart':'EUR je Cart','refundPct':'Storno %','netPerSaleEur':'Netto je Verkauf EUR','status':'Status','affiliateUrl':'Persönlicher Provisionslink','rights':'Bildstatus','rightsNotes':'Nutzungsregeln','partnerUrl':'Partnerseite','salesUrl':'Verkaufsseite','marketplaceUrl':'Marktplatz','billing':'Modell','conditions':'Bedingungen','releaseNote':'Prüfpunkt','checkedOn':'Letzte Prüfung','productId':'Produkt-ID im Konto','accountProduct':'Bestätigte Variante',
    'salesPageObservation':'Preisbeobachtung, kein Livepreis','marketplaceMetricsOn':'Historische Marktplatzwerte vom',
    'assetStatus':'Dateiprüfung','requestedOn':'Angefragt am'}
extra={'partnerStatus':'Partnerschaft','destination':'Zielseite ohne Tracking','evidence':'Kennung',
       'path':'Beobachteter Kaufweg','presentInMainIndex':'Im geprüften main-Index'}
with (here/'ShopSieg_20.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f,delimiter=';')
    w.writerow([*fields.values(),*extra.values(),'Anfragethemen','Bild im privaten Paket','Medienquellen'])
    for p in products:
        w.writerow([str(p[k]).replace('.',',') if isinstance(p[k],float) else p[k] for k in fields]
            +[p['verification'][k] for k in extra]+[', '.join(p['requestedTopics']),p.get('privateAsset',{}).get('file',''),' | '.join(p['mediaSources'])])
print(out.name,len(products),len(links))
