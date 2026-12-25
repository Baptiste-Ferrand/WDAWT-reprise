"""Les règles du schéma tiennent dans PostgreSQL, et les totaux tombent juste."""
import asyncio, asyncpg
from datetime import time
from decimal import Decimal as D
from uuid import uuid4
async def main():
    c=await asyncpg.connect("postgresql://wdawt@127.0.0.1:55432/essai")
    async def refuse(nom,q,*a):
        t=c.transaction(); await t.start()
        try: await c.execute(q,*a); print("ACCEPTÉ ?!",nom)
        except asyncpg.PostgresError as e: print("refusé :",nom,"→",getattr(e,'constraint_name',None) or e)
        finally: await t.rollback()
    moi=await c.fetchval("select id from users where username='Camille'")
    sup={r['name']:r['id'] for r in await c.fetch("select id,name from supplements where owner_id=$1",moi)}
    al=lambda code: c.fetchval("select id from foods where ciqual_code=$1",code)
    riz,poulet,haricot=await al('9104'),await al('36018'),await al('20030')
    t=c.transaction(); await t.start()
    repas,jour,skyr=uuid4(),uuid4(),uuid4()
    await c.execute("insert into meals values($1,$2,'Poulet, riz et haricots verts',null,now(),now())",repas,moi)
    for k,(f,q) in enumerate(((riz,200),(poulet,150),(haricot,350)),1): await c.execute("insert into meal_foods values($1,$2,$3,$4)",repas,f,k,D(q))
    for k,(s,q) in enumerate(((sup['Créatine'],3),(sup['Magnésium'],2)),1): await c.execute("insert into meal_supplements values($1,$2,$3,$4)",repas,s,k,D(q))
    await c.execute("insert into foods values($1,$2,null,'Skyr nature',null,'skyr nature','gram',57,4,10,null,0.2,now(),now())",skyr,moi)
    await c.execute("insert into meal_foods values($1,$2,4,125.5)",repas,skyr)
    await c.execute("update supplements set energy_kcal=113,carbs=1.9,protein=24,fat=1 where id=$1",sup['Whey'])
    await c.execute("insert into meal_supplements values($1,$2,3,1)",repas,sup['Whey'])
    await c.execute("insert into diet_days values($1,$2,'Journée ON',null,1,now(),now())",jour,moi)
    for h in (time(12),time(20)): await c.execute("insert into diet_day_meals values($1,$2,$3)",jour,h,repas)
    print("un repas deux fois dans la journée : ok")
    r=await c.fetchrow("""with l as (select mf.quantity/100*f.energy_kcal k,mf.quantity/100*f.carbs g,mf.quantity/100*f.protein p,mf.quantity/100*f.fiber fi,mf.quantity/100*f.fat li from meal_foods mf join foods f on f.id=food_id where meal_id=$1
      union all select q*energy_kcal,q*carbs,q*protein,q*fiber,q*fat from (select s.*, ms.quantity/(case when dose_unit in('gram','milliliter') then 100 else 1 end) q from meal_supplements ms join supplements s on s.id=supplement_id where meal_id=$1) x)
      select sum(k) kcal,sum(g) gl,sum(p) pr,sum(fi) fi,sum(li) li from l""",repas); print("total exact :",{k:str(v.normalize()) for k,v in r.items()})
    att={'kcal':200*D('1.55')+150*D('1.41')+350*D('.294')+D('125.5')*D('.57')+113}; print("attendu kcal :",att['kcal'])
    await refuse("le même aliment deux fois","insert into meal_foods values($1,$2,9,10)",repas,riz)
    await refuse("quantité nulle","update meal_foods set quantity=0")
    await refuse("aliment sans propriétaire ni code","insert into foods values(gen_random_uuid(),null,null,'x',null,'x','gram',1,1,1,1,1,now(),now())")
    await refuse("aliment du catalogue et perso à la fois","insert into foods values(gen_random_uuid(),$1,'999999','x',null,'x','gram',1,1,1,1,1,now(),now())",moi)
    await refuse("valeur en kJ prise pour des kcal","update foods set energy_kcal=1540 where id=$1",skyr)
    await refuse("120 g de protéines pour 100 g","update foods set protein=120 where id=$1",skyr)
    await refuse("complément à moitié rempli","update supplements set protein=24 where id=$1",sup['Zinc'])
    await refuse("unité inconnue","update foods set unit='scoop' where id=$1",skyr)
    n=lambda t: c.fetchval(f"select count(*) from {t}")
    await c.execute("delete from supplements where id=$1",sup['Magnésium']); print("complément supprimé : lignes de repas",await n("meal_supplements"),"(3 → 2)")
    await c.execute("delete from foods where id=$1",skyr); print("aliment perso supprimé : lignes",await n("meal_foods"),"(4 → 3)")
    await c.execute("delete from users where id=$1",moi); print("compte supprimé :",{t:await n(t) for t in("meals","meal_foods","meal_supplements","diet_days","diet_day_meals")},"| catalogue",await n("foods"))
    await t.rollback()
    t=c.transaction(); await t.start()
    await c.execute("insert into meals values($1,$2,'r',null,now(),now())",repas,moi); await c.execute("insert into diet_days values($1,$2,'j',null,1,now(),now())",jour,moi); await c.execute("insert into diet_day_meals values($1,'08:00',$2)",jour,repas)
    await c.execute("delete from meals where id=$1",repas); print("repas supprimé : retiré de la journée",await n("diet_day_meals"),"| journée gardée",await n("diet_days")); await t.rollback()
    # ordre dans lequel PostgreSQL vide les tables d'un compte supprimé
    print("ordre :",[r[0] for r in await c.fetch("select tgconstrrelid::regclass::text from pg_trigger where tgrelid='users'::regclass and tgfoid='\"RI_FKey_cascade_del\"'::regproc order by tgname")])
    import time as T; d=T.time(); x=await c.fetch("select name from foods where search_text ~ '(^| )poulet' order by (search_text !~ '^poulet'), length(name) limit 20"); print("recherche « poulet » :",round((T.time()-d)*1000,1),"ms",[r[0] for r in x[:4]])
    print("taille du catalogue :",await c.fetchval("select pg_size_pretty(pg_total_relation_size('foods'))"))
    await c.close()
asyncio.run(main())
