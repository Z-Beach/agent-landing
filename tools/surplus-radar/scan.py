#!/usr/bin/env python3
"""AI Soup location-closure and surplus-hardware radar; Python stdlib only."""
import argparse, csv, datetime as dt, email.utils, html, re, urllib.parse, urllib.request
from pathlib import Path
import xml.etree.ElementTree as ET

QUERIES = [
 '"business closing" OR "facility closing" OR "plant closing" OR "warehouse closing"',
 '"location closure" OR "site closure" OR "permanent closure" OR "operations shutting down"',
 '"data center closure" OR "data center decommissioning" OR "server room decommissioning"',
 '"office closure" OR "campus closure" OR "lab closure" OR "research facility closure"',
 '"factory closure" OR "manufacturing plant closure" OR "distribution center closure"',
 '"company relocating" OR "facility relocation" OR "operations consolidation" OR "site consolidation"',
 '"IT asset disposition" OR ITAD OR "surplus IT equipment" OR "data center liquidation"',
 '"equipment auction" OR "business liquidation" OR "industrial auction" OR "government surplus computers"',
 '"WARN notice" closure OR relocation OR "mass layoff" site'
]
CLOSURE=re.compile(r'\b(close[sd]?|clos(?:ing|ure)|shut(?:s|ting)? down|ceas(?:e|es|ed) operations|wind(?:ing)? down|decommission(?:ed|ing)?|relocat(?:e|es|ed|ing)|consolidat(?:e|es|ed|ing)|liquidat(?:e|es|ed|ing)|layoff|WARN)\b',re.I)
HARDWARE=re.compile(r'\b(server|data cent(?:er|re)|ITAD|computer|technology|electronics|network|GPU|CPU|storage|manufactur|factory|lab|research|warehouse|distribution|office|campus|hospital|school|university|broadcast|studio|industrial|power plant|utility)\w*\b',re.I)
NOISE=re.compile(r'\b(clos(?:e|es|ed|ing) the deal|closing arguments|market close|close-up|close call|closed caption)\b',re.I)

def clean(s): return re.sub(r'\s+',' ',html.unescape(s or '')).strip()
def date(s):
 try:
  x=email.utils.parsedate_to_datetime(s)
  if x.tzinfo is None: x=x.replace(tzinfo=dt.timezone.utc)
  return x.astimezone(dt.timezone.utc)
 except Exception: return None

def search(q,region,timeout):
 url='https://news.google.com/rss/search?'+urllib.parse.urlencode({'q':q+' '+region,'hl':'en-US','gl':'US','ceid':'US:en'})
 req=urllib.request.Request(url,headers={'User-Agent':'AISoup-SurplusRadar/1.0'})
 with urllib.request.urlopen(req,timeout=timeout) as res: root=ET.fromstring(res.read())
 rows=[]
 for it in root.findall('./channel/item'):
  title=clean(it.findtext('title')); link=clean(it.findtext('link'))
  summary=clean(re.sub('<[^>]+>',' ',it.findtext('description') or ''))
  blob=title+' '+summary
  if not title or not link or NOISE.search(blob) or not CLOSURE.search(blob): continue
  pub=date(it.findtext('pubDate') or '')
  hw=bool(HARDWARE.search(blob))
  score=2+min(len(CLOSURE.findall(blob)),3)+(3 if hw else 0)
  if re.search(r'\b(data cent(?:er|re)|server|ITAD|GPU|computer|electronics|network|technology)\w*\b',blob,re.I): score+=2
  if re.search(r'\b(permanent|facility|plant|site|warehouse|campus|lab|factory)\b',blob,re.I): score+=1
  rows.append({'score':score,'hardware':'high' if hw else 'unknown','title':title,'publisher':clean(it.findtext('source')),'published':pub.isoformat() if pub else '', 'url':link,'snippet':summary[:650],'query':q})
 return rows

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--region',default='United States')
 p.add_argument('--days',type=int,default=45)
 p.add_argument('--limit',type=int,default=100)
 p.add_argument('--timeout',type=int,default=20)
 p.add_argument('--out',default='reports')
 p.add_argument('--query',action='append',default=[])
 a=p.parse_args(); now=dt.datetime.now(dt.timezone.utc); cutoff=now-dt.timedelta(days=a.days)
 found={}; errors=[]
 for q in QUERIES+a.query:
  try:
   for r in search(q,a.region,a.timeout):
    if r['published'] and dt.datetime.fromisoformat(r['published'])<cutoff: continue
    key=r['url'].split('&oc=')[0]
    if key not in found or r['score']>found[key]['score']: found[key]=r
  except Exception as e: errors.append(f'{q}: {type(e).__name__}: {e}')
 rows=sorted(found.values(),key=lambda r:(r['score'],r['published']),reverse=True)[:a.limit]
 out=Path(a.out); out.mkdir(parents=True,exist_ok=True); stamp=now.strftime('%Y%m%d-%H%M%S')
 lines=['# AI Soup — Location Closure & Surplus Radar','',f'- Run: {now.isoformat()}',f'- Region: {a.region}',f'- Lookback: {a.days} days',f'- Leads: {len(rows)}','- Discovery: Google News public RSS. This is a lead generator, not a complete closure registry.','- Verify primary sources; a closure does not prove equipment is available.','']
 for i,r in enumerate(rows,1):
  lines += [f'## {i}. {r["title"]}',f'- Score: {r["score"]}/11 | Hardware relevance: {r["hardware"]}',f'- Publisher: {r["publisher"] or "unknown"} | Published: {r["published"] or "unknown"}',f'- Source: {r["url"]}',f'- Snippet: {r["snippet"]}',f'- Search: {r["query"]}','']
 lines += ['## Follow-up checklist','- Confirm the exact physical site and whether it is closing, relocating, or only reducing staff.','- Find address, final operating date, owner/landlord, and disposal contractor.','- Search company + site + auction, liquidation, surplus, ITAD, decommissioning.','- Verify equipment categories, condition, data sanitization, pickup window, access, and transport cost.','- Keep unverified leads labelled as leads.','']
 if errors: lines += ['## Feed errors','Results may be incomplete:',*['- '+e for e in errors],'']
 report='\n'.join(lines)
 (out/'latest-location-closure-radar.md').write_text(report,encoding='utf-8')
 (out/f'location-closure-radar-{stamp}.md').write_text(report,encoding='utf-8')
 with (out/f'location-closure-radar-{stamp}.csv').open('w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=['score','hardware','title','publisher','published','url','snippet','query']); w.writeheader(); w.writerows(rows)
 print(report); print(f'\nSaved latest Markdown plus timestamped Markdown/CSV in {out}/')
 if errors: print(f'WARNING: {len(errors)} search feeds failed.')
if __name__=='__main__': main()
