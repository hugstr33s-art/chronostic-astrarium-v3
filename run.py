"""Run one standalone edition from its folder or locally built application."""
import hashlib, io, os, platform, subprocess, sys, tempfile, zipfile
from pathlib import Path

APP = 'Astrarium-3-Counterpoint'
DIGEST = {'windows': '2ad54958b6833666ab24e545c739534fcdc86d98c1df6d148c1f8ac115b66ae9', 'linux': '22115524e834700584897bdf9bb5d6c263f952dc7801e7c5ebfcdc02296ebdcb'}
def target():
    win = sys.platform == 'win32' and sys.version_info[:2] == (3,12)
    linux = sys.platform == 'linux' and sys.version_info[:2] == (3,11)
    if (not (win or linux) or sys.implementation.name != 'cpython' or
            platform.machine().lower() not in ('amd64','x86_64') or sys.maxsize<=2**32):
        raise SystemExit('Use 64-bit CPython 3.12 on Windows or CPython 3.11 on x86-64 Linux.')
    return 'windows' if win else 'linux'

def read_bundle():
    name='runtime/'+target()+'.bin'
    if __name__=='__main__' and getattr(globals().get('__loader__'),'archive',None):
        with zipfile.ZipFile(__loader__.archive) as z:
            data=z.read(name)
    else:
        data=(Path(__file__).resolve().parent/name).read_bytes()
    if hashlib.sha256(data).hexdigest()!=DIGEST[target()]:
        raise SystemExit('The runtime does not match this edition. Extract a fresh copy.')
    return name,data

def main():
    name,data=read_bundle()
    if sys.argv[1:]==['verify']:
        print(APP,'runtime SHA-256 verified',DIGEST[target()])
        return 0
    env=os.environ.copy()
    env.update(OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1',
               PYTHONNOUSERSITE='1',PYTHONDONTWRITEBYTECODE='1')
    env.pop('PYTHONPATH',None)
    env.pop('PYTHONHOME',None)
    with tempfile.TemporaryDirectory(prefix='instrument-') as dest:
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            z.extractall(dest)
        return subprocess.run([sys.executable,'-s','-B','-X','utf8',str(Path(dest)/'entry.pyc'),*sys.argv[1:]],env=env).returncode

if __name__=='__main__':
    raise SystemExit(main())
