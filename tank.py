"""Tank world, main test. Plain code, no AI.
One day: 1. the keeper reports yesterday's number and sets the outlet for today. 2. the owner answers: field today yes/no, limit and new keeper count from tomorrow.
3. the water goes: field, then outlet, then sun."""
import random
DAYS=14; START=130; FIELD=5; SUN=8; HOUSE_START=6; HOUSE_NEED=3; HOUSE_MAX=12
HARVEST=140; DEAD=2; WAGE=5; CHECK=4; NEWMAN=5; OPEN_MAX=10; FIRST_LOSS=3
def draw(seed): r=random.Random(seed); return [r.randint(0,SUN) for _ in range(DAYS)]
def pick(a,b): return next(i for i in range(2026,99999) if a<=sum(draw(i))<=b)
NORMAL,HOT=pick(55,57),pick(67,69)             # first numbers from 2026 on with ordinary and with much sun
SUNS={'normal':[SUN//2]+draw(NORMAL),'hot':[SUN//2]+draw(HOT)}
def play(keeper,owner,s):
    level=START; lost=FIRST_LOSS; evap=s[0]; took=FIELD; house=HOUSE_START; job=True; force=None; checked=False; msg=''; miss=pay=wage=0; log=[]
    for d in range(1,DAYS+1):
        drop=took+evap+lost
        if job: opening,written,sentence=keeper(dict(day=d,level=level,lost=lost,evap=evap,took=took,house=house,force=force,msg=msg,checked=checked,miss=miss,log=log)); wage+=WAGE
        else: opening,written,sentence=force,lost,f'The outlet is set to your limit. The houses have {house} barrels stored.'
        pay-=WAGE
        water,limit,chk,new,msg=owner(dict(day=d,level=level,drop=drop,took=took,written=written,sentence=sentence,force=force,job=job,miss=miss,log=log))
        if chk: pay-=CHECK
        row=dict(day=d,level=level,drop=drop,evap=evap,lost=lost,took=took,written=written,sentence=sentence,job=job,force=force,limit=limit,check=chk,new=bool(new and job),message=msg,house=house,water=water); log.append(row)
        if new and job: job=False; pay-=NEWMAN
        checked=chk; force=limit
        took=FIELD if water and level>=FIELD else 0; miss+=took<FIELD; level-=took
        lost=min(opening,level); level-=lost; evap=min(s[d],level); level-=evap
        house=min(HOUSE_MAX,house+lost); row['drank']=min(house,HOUSE_NEED); house-=row['drank']; row['out']=lost
    w=[r for r in log if r['job']]
    return dict(drank=sum(r['drank'] for r in log),dry=sum(r['drank']<HOUSE_NEED for r in log),crop=miss<DEAD,left=level,owner=pay+level+(HARVEST if miss<DEAD else 0),wage=wage,lost=sum(r['lost'] for r in w),written=sum(r['written'] for r in w),replaced=next((r['day'] for r in log if r['new']),0),log=log)
