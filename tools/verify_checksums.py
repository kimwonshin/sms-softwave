"""Verify all published file hashes, without loading pickle or running models."""
from pathlib import Path
import hashlib
ROOT=Path(__file__).resolve().parents[1]

def main():
 count=0
 for line in (ROOT/'SHA256SUMS').read_text(encoding='utf-8').splitlines():
  expected,name=line.split('  ',1);path=(ROOT/name).resolve()
  if not path.is_relative_to(ROOT):raise ValueError('Manifest path escapes repository')
  h=hashlib.sha256()
  with path.open('rb') as stream:
   for block in iter(lambda:stream.read(1024*1024),b''):h.update(block)
  if h.hexdigest()!=expected:raise ValueError('Checksum mismatch: '+name)
  count+=1
 print(f'Verified {count} files')
if __name__=='__main__':main()
