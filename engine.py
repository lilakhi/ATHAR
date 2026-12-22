from datetime import datetime,timedelta
from pathlib import Path
import json, math, os

NAMES=['Fajr','Dhuhr','Asr','Maghrib','Isha']
DEFAULT={'keys':0,'clicks':0,'claims':[],'enabled':False,'times':[]}
def level(x):
    # 500, 1000, 1500 ... per level
    n=(math.isqrt(1+4*(x//250))-1)//2
    return n+1,x-250*n*(n+1),500*(n+1)

def schedule(values):
    times=[datetime.strptime(v.strip(),'%H:%M').strftime('%H:%M') for v in values]
    if len(times)!=5 or sorted(set(times))!=times: raise ValueError
    return times

def window(now,times):
    day=now.replace(hour=0,minute=0,second=0,microsecond=0)
    starts=[day+timedelta(hours=int(v[:2]),minutes=int(v[3:])) for v in times]
    i=sum(t<=now for t in starts)-1
    start=starts[i] if i>=0 else starts[-1]-timedelta(days=1)
    end=starts[i+1] if i<4 else starts[0]+timedelta(days=1)
    return str(start.date())+' '+NAMES[i],start,end,NAMES[(i+1)%5]

class Game:
    def __init__(self,path):
        self.path=Path(path)
        self.d=json.loads(self.path.read_text()) if self.path.exists() else dict(DEFAULT,claims=[])
        self.reset()
    def reset(self):
        self.armed=False
        self.last=None
        self.elapsed=0
        self.before=None
        self.stamp=None
    def save(self):
        temp=self.path.with_suffix('.tmp')
        temp.write_text(json.dumps(self.d))
        os.replace(temp,self.path)
    @property
    def xp(self):
        return self.d['keys']+self.d['clicks']+25*len(self.d['claims'])
    def tick(self,now,clock,idle,keys,clicks):
        d=self.d
        d['keys']+=keys
        d['clicks']+=clicks
        if not d['enabled']: return
        name,start,end,nxt=window(now,d['times'])
        if self.last is not None and (clock-self.last>5 or abs((now-self.before).total_seconds()-(clock-self.last))>3):
            self.reset()
        if self.stamp!=name:
            self.elapsed=0
            self.stamp=name
        if idle<1 or keys or clicks:
            self.armed=True
        if self.armed and self.last is not None:
            self.elapsed=max(0,min(idle,(now-start).total_seconds(),self.elapsed+clock-self.last))
        self.before,self.last=now,clock
        if self.elapsed>=900 and name not in d['claims']:
            d['claims'].append(name)
            self.armed=False
            self.save()
            return True
