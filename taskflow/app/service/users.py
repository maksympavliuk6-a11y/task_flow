from fastapi import HTTPException
from FstAPI.taskflow.app.repository.users import exists_id, exists_name, create, get, get_by_name, get_admins, get_all, delete, admin


async def add_user(conn, uc) -> dict:
        output = await create(conn, uc.password, uc.name)
        if output['detail'] == 'Name taken':
                return output
        user = await get_by_name(conn, uc.name)
        output['user'] = user
        return output

async def me(conn, user_id):
        return await get(conn, user_id)

async def admins(conn):
        return await get_admins(conn)

async def get_a(conn):
        return await get_all(conn)

async def delete_user(conn, id):
        if not await exists_id(conn, id):
            raise HTTPException(status_code=404, detail='User not found')
        return await delete(conn, id)

async def give_admin(conn, user_id):
        if not await exists_id(conn, user_id):
            raise HTTPException(status_code=404, detail='User not found')
        return await admin(conn, user_id)
