from pwdlib import PasswordHash
from FstAPI.taskflow.app.repository.users import get_by_name, exists_name, get_password
import jwt
from time import time
from fastapi import HTTPException

password_hash = PasswordHash.recommended()

ALGORITHM = 'HS256'
SECRET_KEY = '1398e589d97faef2bd196396b5c5922750befd867331aa2424896a3972c4ebae'

async def verify_password(conn, password, username) -> bool:
        hashed = await get_password(conn, username)
        return password_hash.verify(password, hashed)

async def create_access_token(conn, username):
        user = await get_by_name(conn, username)
        print(time())
        payload = {'sub' : str(user['id']),
                   'exp' : time() + 86400,
                   'role' : user['is admin']}
        print(payload)

        token = jwt.encode(payload,
                           SECRET_KEY,
                           algorithm=ALGORITHM)

        return token


async def login(conn, password, username):

    if not await exists_name(conn, username):
        raise HTTPException(status_code=404,
                            detail='User not found')

    if await verify_password(conn, password, username):
        return {'access_token' : await create_access_token(conn, username),
                'token-type' : 'bearer'}
    else:
        raise HTTPException(status_code=401,
                            detail='Authorization failed')