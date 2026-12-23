"""Run one repeat in a dedicated KSP sandbox. Without --fly, only verify files."""
from pathlib import Path
import argparse, sys, time, json, hashlib, secrets, shutil
sys.path.insert(0,str(Path(__file__).resolve().parent))
import landing
root=Path(__file__).resolve().parents[2]
expected='a94d4c50410407d16a94e97f531edf4e79b9d4174c9b9f0435c311fed5422e57'
class Trial:
    def __init__(self,sc,num):
        self.sc=sc
        self.prefix='Repeat'+secrets.token_hex(6)
        self.folder=Path.cwd()/'repeats'/self.prefix
        self.folder.mkdir(parents=True)
        self.meta=dict(run=num,threshold={9:2500,10:3000,11:3500}[num],source_sha256=expected)
    def log(self):
        (self.folder/'events.json').write_text(json.dumps(self.meta,indent=2),encoding='utf8')
    def phase(self,label):
        self.meta['phase']=label
        self.log()
        print(label,flush=True)
    def shot(self,label):
        try:self.sc.screenshot(self.prefix+'-'+label+'.png')
        except Exception as e:self.meta.setdefault('warnings',[]).append(str(e))
    def status(self,*args):print(*args,flush=True)
    def save(self,label):self.sc.save(self.prefix+label)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('number',type=int,choices=[9,10,11])
    parser.add_argument('--fly',type=Path,metavar='DEDICATED_SAVE_FOLDER')
    args=parser.parse_args()
    src=root/'ksp'/'saves'/f'run-{args.number:03}.sfs'
    if hashlib.sha256(src.read_bytes()).hexdigest()!=expected:raise ValueError('wrong state')
    print(src.name,'SHA256 OK')
    if not args.fly:return
    import krpc
    folder=args.fly.resolve()
    if folder.parent.name.lower()!='saves' or 'Mode = SANDBOX' not in (folder/'persistent.sfs').read_text(encoding='utf-8-sig'):
        raise ValueError('dedicated sandbox required')
    c=krpc.connect(name='Luna repeat',address='127.0.0.1',timeout=8,stall_timeout=180)
    try:
        sc=c.space_center
        if not sc.can_save or sc.active_vessel.situation.name not in ('pre_launch','landed'):
            raise RuntimeError('start with a stationary craft on the pad')
        job=Trial(sc,args.number)
        backup=job.prefix+'Backup'
        sc.save(backup)
        for _ in range(60):
            if (folder/(backup+'.sfs')).exists():break
            time.sleep(.05)
        else:raise RuntimeError('active save folder mismatch')
        with (folder/(job.prefix+'.sfs')).open('xb') as f:f.write(src.read_bytes())
        if c.krpc.paused:c.krpc.paused=False
        sc.load(job.prefix)
        time.sleep(1)
        if c.krpc.paused:c.krpc.paused=False
        try:landing.land(job)
        except BaseException as e:
            job.meta['failure']=repr(e)
            job.log()
            raise
        finally:
            try:
                sc.active_vessel.control.throttle=0
                sc.active_vessel.auto_pilot.engaged=False
            finally:c.krpc.paused=True
    finally:c.close()
if __name__=='__main__':main()
