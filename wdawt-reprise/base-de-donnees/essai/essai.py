"""Remplit une base v0.1 avec la vraie API, migre vers v0.2.0, et compare."""
import asyncio, hashlib, os, subprocess, sys, json
BASE="essai"; URL=f"postgresql+asyncpg://wdawt@127.0.0.1:55432/{BASE}"
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),".travail"); V01=T+"/v01"; V02=T+"/v02"; ALEMBIC=T+"/venv/bin/alembic"
for l in open(f"{V01}/.env.example"):
    if "=" in l and not l.startswith("#"): k,v=l.strip().split("=",1); os.environ[k]=v
os.environ["DATABASE_URL"]=URL
def alembic(depot,*a):
    r=subprocess.run([ALEMBIC,*a],cwd=depot,env=os.environ,capture_output=True,text=True)
    if r.returncode: print(r.stdout,r.stderr); raise SystemExit("échec alembic "+" ".join(a))
    return r.stdout+r.stderr
import asyncpg
async def sql(q,*a,base=BASE):
    c=await asyncpg.connect(f"postgresql://wdawt@127.0.0.1:55432/{base}")
    try: return await c.fetch(q,*a)
    finally: await c.close()
V01_TABLES=["users","refresh_tokens","supplements","doses","restocks","notifications"]
COLS={}
async def empreinte():
    out={}
    for t in V01_TABLES:
        cols=COLS[t]
        r=await sql(f"select {','.join(cols)} from {t} order by {','.join(cols)}")
        out[t]=(len(r),hashlib.sha256(repr([tuple(x) for x in r]).encode()).hexdigest()[:16])
    return out
def api(depot):
    """Une app FastAPI du dépôt voulu, sur la vraie base, avec des images en mémoire."""
    code='''
import asyncio, json, os, sys
sys.path.insert(0, %r); os.chdir(%r)
import httpx
from dataclasses import replace
from src.config import load_settings
from tests.fakes.password_hasher import FakePasswordHasher
import src.container as k; k.Argon2PasswordHasher=FakePasswordHasher
from src.container import build_container
from src.entrypoints.api.app import create_app
async def main():
    c=build_container(load_settings(env_file=None))
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=create_app(c)),base_url="http://t") as a:
        async def ap(m,u,code=200,j=None,**k):
            r=await a.request(m,u if u.startswith("/health") else "/api/v1"+u,headers={"Authorization":"Bearer "+j} if j else {},**k)
            assert r.status_code==code,(m,u,r.status_code,r.text[:300]); return r.json() if r.content else None
        await %s(ap)
    await c.database.close()
%s
asyncio.run(main())
'''
    return code
def jouer(depot,nom,corps):
    r=subprocess.run([T+"/venv/bin/python","-c",api(depot)%(depot,depot,nom,corps)],env=os.environ,capture_output=True,text=True)
    if r.returncode: print(r.stdout[-2000:],r.stderr[-3000:]); raise SystemExit("échec "+nom)
    return r.stdout.strip()
REMPLIR='''
async def remplir(ap):
    sup=[("Magnésium",2,"capsule",1,7),("Créatine",5,"gram",1,7),("Whey",1,"scoop",1,4),("Vitamine D3",2,"drop",1,7),("Zinc",1,"tablet",1,7)]
    n=0
    for p in ("Camille","Theo","Sarah","Maxime"):
        j=(await ap("POST","/auth/register",201,json={"email":p+"@example.com","username":p,"password":"un long mot de passe"}))["access_token"]
        await ap("PATCH","/users/me",j=j,json={"restock_reminders_enabled":True})
        for nom,q,u,f,d in sup:
            s=await ap("POST","/supplements",201,j=j,json={"name":nom,"dose_amount":q,"dose_unit":u,"intakes_per_day":f,"days_per_week":d,"description":"é œ 漢 ligne\\nsuivante","purchase_url":"https://exemple.fr/x"}); n+=1
            await ap("POST","/supplements/%s/restocks"%s["id"],201,j=j,json={"purchased_on":"2026-11-0%d"%(1+n%9),"quantity":60.125})
            await ap("PATCH","/supplements/"+s["id"],j=j,json={"dose_amount":q+0.5})
    print(n,"compléments")
'''
VERIFIER='''
async def verifier(ap):
    print(await ap("GET","/health/ready"))
    j=(await ap("POST","/auth/login",json={"email":"camille@example.com","password":"un long mot de passe"}))["access_token"]
    m=await ap("GET","/users/me/supplements",j=j); print(len(m),"compléments lus,",m[0]["name"],m[0]["estimated_stock"],m[0]["runs_out_on"])
    s=await ap("POST","/supplements",201,j=j,json={"name":"Ajouté pendant la bascule","dose_amount":1,"dose_unit":"sachet","intakes_per_day":1})
    await ap("PATCH","/supplements/"+s["id"],j=j,json={"name":"Modifié"})
    r=await ap("POST","/supplements/%s/restocks"%s["id"],201,j=j,json={"purchased_on":"2026-12-01","quantity":10})
    await ap("DELETE","/restocks/"+r["id"],204,j=j)
    print("ajout, modification, achat, suppression : ok")
'''
async def main():
    await sql(f"drop database if exists {BASE}",base="postgres"); await sql(f"create database {BASE}",base="postgres")
    alembic(V01,"upgrade","head"); print("1. base v0.1 :",jouer(V01,"remplir",REMPLIR))
    # quelques notifications, comme en crée la tâche du jour
    await sql("insert into notifications select gen_random_uuid(), owner_id, id, name||' : pense à en racheter','Rupture estimée', now(), null from supplements")
    for t in V01_TABLES: COLS[t]=[r[0] for r in await sql("select column_name from information_schema.columns where table_name=$1 order by ordinal_position",t)]
    avant=await empreinte(); print("   empreintes :",avant)
    import time; d=time.time(); alembic(V02,"upgrade","5e7eb079283d"); a=time.time(); alembic(V02,"upgrade","head"); b=time.time()
    print(f"2. migrée : tables en {a-d:.1f} s, catalogue en {b-a:.1f} s"); apres=await empreinte()
    assert apres==avant,(avant,apres); print("   données v0.1 identiques, ligne par ligne")
    print("   aliments :",(await sql("select count(*), count(fiber) from foods"))[0])
    print("   v0.1 sur le nouveau schéma :",jouer(V01,"verifier",VERIFIER).replace("\\n"," | "))
    milieu=await empreinte()
    r=alembic(V02,"check"); print("   modèles et migrations :","aucune différence" if "No new upgrade operations" in r else r)
    alembic(V02,"downgrade","db99139cc158"); assert await empreinte()==milieu; print("3. retour arrière : données v0.1 identiques")
    print("   tables :",sorted(r[0] for r in await sql("select tablename from pg_tables where schemaname='public'")))
    alembic(V02,"upgrade","head"); assert await empreinte()==milieu; print("4. remontée : identiques,",(await sql("select count(*) from foods"))[0][0],"aliments")
asyncio.run(main())
