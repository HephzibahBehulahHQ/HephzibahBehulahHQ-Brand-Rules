"""Stage only approved public website files, never migration evidence or source prompts."""
from pathlib import Path
import shutil,sys
ROOT=Path(__file__).resolve().parents[1]
def stage(destination):
 destination=Path(destination).resolve()
 if destination==ROOT or destination.is_relative_to(ROOT):
  raise ValueError('Stage outside the source repository')
 if destination.exists():
  raise ValueError('Destination must be new; no recursive removal is performed')
 destination.mkdir(parents=True)
 for folder in ('standards','assets'):
  shutil.copytree(ROOT/folder,destination/folder)
 for file in ('index.html','CNAME'):
  shutil.copy2(ROOT/file,destination/file)
 pages=list(destination.rglob('*.html'))
 expected=len(list((ROOT/'standards').rglob('index.html')))+1
 if len(pages)!=expected or expected<2:raise ValueError(f'Expected {expected} pages; got {len(pages)}')
 print(f'Staged {len(pages)} public pages; source snapshots, policies and migration records remain outside the artifact')
if __name__=='__main__':stage(sys.argv[1])
