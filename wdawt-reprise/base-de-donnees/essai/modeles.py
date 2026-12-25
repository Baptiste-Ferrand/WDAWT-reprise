"""Compare les CHECK des modèles et des migrations, comme le test du dépôt."""
import asyncio, sys, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'.travail/v02')); sys.path.insert(0,'.')
from sqlalchemy import NullPool, text
from sqlalchemy.ext.asyncio import create_async_engine
from src.adapters.sqlalchemy.models import Base
Q=text("SELECT conname, pg_get_constraintdef(oid) FROM pg_constraint WHERE contype='c' AND connamespace=current_schema()::regnamespace ORDER BY conname")
async def m():
    e=create_async_engine('postgresql+asyncpg://wdawt@127.0.0.1:55432/essai',poolclass=NullPool)
    async with e.connect() as c:
        a=(await c.execute(Q)).all(); await c.execute(text('CREATE SCHEMA from_models')); await c.execute(text('SET LOCAL search_path TO from_models'))
        await c.run_sync(Base.metadata.create_all); b=(await c.execute(Q)).all()
    print(len(a),'contraintes CHECK, identiques :',a==b); [print(x) for x in set(a)^set(b)]
asyncio.run(m())
