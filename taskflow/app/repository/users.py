import sqlite3
from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()


async def exists_id(conn, i) -> bool:
        cur = await conn.execute("""SELECT * FROM users
                                    WHERE id = ?""", (i,))
        return await cur.fetchone() is not None

async def exists_name(conn, name) -> bool:
        cur = await conn.execute("""SELECT * FROM users
                                    WHERE name = ?""", (name,))
        return await cur.fetchone() is not None

async def get(conn, i):
    cur = await conn.execute("""SELECT * FROM users
                                WHERE id = ?""", (i,))
    data = await cur.fetchone()
    output = {'id': data[0],
              'name': data[1],
              'is admin': data[3] == 1}
    return output

async def get_all(conn):
    cur = await conn.execute("""SELECT * FROM users""")
    return await cur.fetchall()

async def get_password(conn, name):
    cur = await conn.execute("""SELECT password
                                FROM users
                                WHERE name = ?""", (name,))
    return (await cur.fetchone())[0]

async def get_admins(conn):
    l = []
    async with conn.execute("""SELECT * FROM users
                                WHERE is_admin = 1""") as cur:
        rows = await cur.fetchall()
        for data in rows:
            output = {
                'id': data[0],
                'name': data[1],
                'is admin': data[3] == 1
            }
            l.append(output)
    return l

async def get_by_name(conn, name):
    try:
        cur = await conn.execute("""SELECT * FROM users
                                    WHERE name = ?""", (name,))
        data = await cur.fetchone()
        output = {'id' : data[0],
                  'name' : data[1],
                  'is admin' : data[3] == 1}
    except TypeError:
        output = {'detail' : 'Doesn`t exist'}
    return output

async def create(conn, password, name) -> dict:

        password = password_hash.hash(password)
        try:
            await conn.execute("""INSERT INTO users(name, password, is_admin) VALUES(?, ?, ?)""", (name, password, 0))
        except sqlite3.IntegrityError:
            return {'detail' : 'Name taken'}
        await conn.commit()
        if await exists_name(conn, name):
            return {'detail' : 'Added'}
        raise Exception('Creation error')

async def delete(conn, id):
    await conn.execute("""DELETE FROM users WHERE id = ?""", (id,))
    await conn.commit()
    await conn.execute("""DELETE FROM tasks WHERE owner_id = ?""", (id,))
    await conn.commit()

async def admin(conn, user_id):
    await conn.execute("""UPDATE users
                          SET is_admin = 1
                          WHERE id = ? AND is_admin = 0""", (user_id,))
    await conn.commit()
