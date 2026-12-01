"""Read the full R5 inventory using only the Python standard library."""
from pathlib import Path
import argparse,gzip,json
ROOT=Path(__file__).resolve().parents[1]

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--gloss');p.add_argument('--kind',choices=('sentence','word','compositional'))
 p.add_argument('--source',choices=('rtmw','dwpose','mediapipe'));p.add_argument('--signer')
 p.add_argument('--record-index',type=int);p.add_argument('--include-unused',action='store_true')
 p.add_argument('--limit',type=int,default=20);p.add_argument('--json',action='store_true')
 args=p.parse_args();count=0
 with gzip.open(ROOT/'training/eligible_records.jsonl.gz','rt',encoding='utf-8') as rows:
  for line in rows:
   r=json.loads(line)
   if not args.include_unused and r['used_draw_count']==0:continue
   if args.gloss and args.gloss not in r['glosses']:continue
   if args.kind and r['corpus']!=args.kind:continue
   if args.source and r['source']!=args.source:continue
   if args.signer and r['signer_id']!=args.signer:continue
   if args.record_index and r['record_index']!=args.record_index:continue
   if args.json:print(json.dumps(r,ensure_ascii=False))
   else:print(r['record_index'],r['source'],r['corpus'],r['sample_id'],' → '.join(r['glosses']),'draws='+str(r['used_draw_count']),sep='\t')
   count+=1
   if args.limit>0 and count>=args.limit:break
if __name__=='__main__':main()
