"""Assemble an offline application for the current platform. No sibling checkout or compiler required."""
from pathlib import Path
import zipfile
import run

base=Path(__file__).resolve().parent
name,data=run.read_bundle()
dest=Path.cwd()/(run.APP+'-'+run.target()+'.pyz')
if dest.exists():raise SystemExit('The application already exists. Choose a clean output folder.')
with zipfile.ZipFile(dest,'x') as z:
    z.write(base/'run.py','__main__.py')
    z.writestr(name,data)
    z.write(base/'NOTICE.txt','NOTICE.txt')
print('Created',dest)
