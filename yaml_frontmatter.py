"""Extract simple YAML front matter from Markdown."""
from __future__ import annotations
import argparse,json,sys
from pathlib import Path
from typing import TextIO
__version__="0.1.0"
def extract(source: TextIO)->dict[str,str]:
 lines=source.read().splitlines()
 if not lines or lines[0] != '---': return {}
 data={}
 for number,line in enumerate(lines[1:],2):
  if line == '---': return dict(sorted(data.items()))
  if ':' not in line: raise ValueError(f'line {number}: expected key: value')
  key,value=line.split(':',1); key=key.strip(); value=value.strip()
  if not key or key in data: raise ValueError(f'line {number}: invalid or duplicate key')
  data[key]=value
 raise ValueError('unterminated front matter')
def main(argv=None,stdin=None,stdout=None,stderr=None):
 p=argparse.ArgumentParser(prog='yaml-frontmatter');p.add_argument('input',nargs='?',default='-');p.add_argument('--format',choices=('text','json'),default='text');p.add_argument('--version',action='version',version=f'%(prog)s {__version__}');a=p.parse_args(argv);out=stdout or sys.stdout;err=stderr or sys.stderr;f=None
 try:
  f=stdin or sys.stdin if a.input=='-' else Path(a.input).open(encoding='utf-8'); data=extract(f)
 except (OSError,UnicodeError,ValueError) as e: print(f'error: {e}',file=err);return 2
 finally:
  if a.input!='-' and f: f.close()
 print(json.dumps(data,sort_keys=True) if a.format=='json' else '\n'.join(f'{k}: {v}' for k,v in data.items()),file=out);return 0
if __name__=='__main__':raise SystemExit(main())
