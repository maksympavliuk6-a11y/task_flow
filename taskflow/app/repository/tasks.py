
async def count(conn, user_id):
    cur = await conn.execute("""SELECT COUNT(*) FROM tasks WHERE owner_id = ?""", (user_id,))
    return (await cur.fetchone())[0]



async def get(conn, user_id):
    if await count(conn, user_id) == 0:
        return ['No tasks here yet']

    cur = await conn.execute("""SELECT * FROM tasks WHERE owner_id = ?""", (user_id,))
    l = []
    for i in await cur.fetchall():
        l.append({'id' : i[0],
                  'title' : i[1],
                  'description' : i[2],
                  'complete' : i[3] > 0})
    return l

async def get_one(conn, task_id):
        cur = await conn.execute("""SELECT * FROM tasks WHERE id = ?""", (task_id,))
        data = await cur.fetchone()
        if data is None:
            return ['task not exists']
        return {'id' : data[0],
                'title' : data[1],
                'description' : data[2],
                'complete' : data[3],
                'owner_id' : data[4]}

async def add(conn, title: str, description: str, user_id: int):

        tasks = await count(conn, user_id)

        await conn.execute("""INSERT INTO tasks (title, description, complete, owner_id) VALUES (?, ?, ?, ?)""", (title, description, 0, user_id))
        await conn.commit()

async def delete(conn, task_id):
    await conn.execute("""DELETE FROM tasks WHERE id = ?""", (task_id,))
    await conn.commit()


async def ch(conn, task_id):
    await conn.execute("""UPDATE tasks
                          SET complete = CASE WHEN complete = 1 THEN 1 ELSE 0 END
                          WHERE id = ?""", (task_id,))
    await conn.commit()