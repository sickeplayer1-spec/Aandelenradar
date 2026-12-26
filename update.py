import json, urllib.request, urllib.parse, xml.etree.ElementTree as ET, re, html, datetime, pathlib, time
from zoneinfo import ZoneInfo
ROOT=pathlib.Path(__file__).resolve().parent
stocks=json.loads((ROOT/'watchlist.json').read_text(encoding='utf-8'))
now=datetime.datetime.now(datetime.timezone.utc)
items=[]
for s in stocks:
    query='"'+s['name']+'" stock when:7d'
    url='https://news.google.com/rss/search?'+urllib.parse.urlencode({'q':query,'hl':'en-US','gl':'US','ceid':'US:en'})
    try:
        req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 (compatible; StockRadar/1.0)'})
        with urllib.request.urlopen(req,timeout=18) as res: xml=res.read()
        root=ET.fromstring(xml)
        for entry in root.findall('./channel/item')[:12]:
            title=entry.findtext('title','').strip();link=entry.findtext('link','').strip();pub=entry.findtext('pubDate','')
            desc=re.sub('<[^>]*>',' ',entry.findtext('description',''))
            desc=html.unescape(re.sub(r'\s+',' ',desc)).strip()[:320]
            if not title or not link:continue
            items.append(dict(company=s['name'],ticker=s['ticker'],sector=s['sector'],title=title,url=link,date=pub,summary=desc))
    except Exception as e:print('RSS niet beschikbaar voor',s['ticker'],str(e)[:100])
    time.sleep(.15)
seen=set();unique=[]
for x in items:
    key=re.sub(r'[^a-z0-9]','',x['title'].lower())[:110]
    if key in seen:continue
    seen.add(key);unique.append(x)
from email.utils import parsedate_to_datetime
def date(x):
    try:return parsedate_to_datetime(x['date']).timestamp()
    except:return 0
unique.sort(key=date,reverse=True)
output={'updated_at':now.isoformat(),'timezone':'Europe/Amsterdam','items':unique[:180],'errors_possible':True}
(ROOT/'news.json').write_text(json.dumps(output,ensure_ascii=False,indent=2),encoding='utf-8')
print('Berichten:',len(unique))
