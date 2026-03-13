#!/usr/bin/env python3
"""Script para verificar usuarios en la base de datos."""

import asyncio
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from sqlalchemy.future import select
from app.infrastructure.persistence.models.user import UserModel

async def check_users():
    engine = create_async_engine('sqlite+aiosqlite:///./elearning.db', echo=False)
    AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
    
    async with AsyncSessionLocal() as session:
        result = await session.execute(select(UserModel))
        users = result.scalars().all()
        
        print(f'\n📊 Usuarios en la base de datos: {len(users)}\n')
        
        if len(users) == 0:
            print('⚠️  No hay usuarios en la base de datos!')
            print('💡 Ejecuta: python seed.py')
        else:
            for user in users:
                print(f'✅ Usuario: {user.username}')
                print(f'   Email: {user.email}')
                print(f'   ID: {user.id}\n')

if __name__ == "__main__":
    asyncio.run(check_users())
