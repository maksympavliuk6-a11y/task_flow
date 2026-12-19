import aiosqlite
from fastapi import HTTPException

import jwt
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends

from FstAPI.taskflow.app.api.routers.service.auth import SECRET_KEY, ALGORITHM
from FstAPI.taskflow.app.repository.users import get, exists_id


async def get_db():
    conn = await aiosqlite.connect('FstAPI/taskflow/app/repository/database.db')
    await conn.execute("""CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT,
                                                            name TEXT UNIQUE,
                                                            password TEXT,
                                                            is_admin INTEGER)""")
    await conn.commit()

    await conn.execute("""CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY AUTOINCREMENT,
                                                            title TEXT,
                                                            description TEXT,
                                                            complete INTEGER,
                                                            owner_id INTEGER,
                                                            FOREIGN KEY (owner_id)
                                                                REFERENCES users(id))""")
    await conn.commit()
    try:
        yield conn
    finally:
        await conn.close()

o2auth_scheme = OAuth2PasswordBearer(tokenUrl="/api/routers/login")

async def current_user(connection = Depends(get_db), token: str = Depends(o2auth_scheme)):
        try:
            payload = jwt.decode(token,
                                 SECRET_KEY,
                                 algorithms=ALGORITHM)
            print(payload)
            user_id =  int((await get(connection, payload['sub']))['id'])
            if not await exists_id(connection, user_id):
                raise HTTPException(status_code=404,
                                    detail='User not found')
            return user_id
        except (jwt.InvalidTokenError, ValueError):
            raise HTTPException(status_code=401,
                                detail='Invalid token')

async def current_admin_user(connection = Depends(get_db), user_id = Depends(current_user)):
        try:
            user = await get(connection, user_id)

            if not user['is admin']:
                raise HTTPException(status_code=403,
                                    detail='Forbidden for non-admin users')
            return user['id']
        except (jwt.InvalidTokenError, ValueError):
            raise HTTPException(status_code=401,
                                detail='Invalid token')
