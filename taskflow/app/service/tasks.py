from fastapi import HTTPException
from FstAPI.taskflow.app.models import TaskCreation
from FstAPI.taskflow.app.repository.tasks import count, add, get, get_one, delete, ch


async def get_tasks(conn, user_id):
    return {'found' : await count(conn, user_id),
            'tasks' : await get(conn, user_id),}

async def create_task(tc: TaskCreation, conn, user_id):
    c = await count(conn, user_id)

    await add(conn, tc.title, tc.description, user_id)

    if await count(conn, user_id) == c:
        return {'detail' : 'Something went wrong.'}
    return {'detail' : 'Added'}

async def delete_task(task_id, conn, user_id):
    task = await get_one(conn, task_id)
    if type(task) == list:
        raise HTTPException(status_code=404, detail='Task not found')

    if task['owner_id'] != user_id and user_id is not None:
        raise HTTPException(status_code=403, detail='Task with this id does not belong to you')

    await delete(conn, task['id'])

async def get_1(task_id, conn, user_id):
    task = await get_one(conn, task_id)

    if type(task) == list:
        raise HTTPException(status_code=404, detail='Task not found')

    if task['owner_id'] != user_id:
        raise HTTPException(status_code=403, detail='Task with this id does not belong to you')

    return task

async def change(task_id, conn, user_id):
    task = await get_one(conn, task_id)

    if task['owner_id'] != user_id:
        raise HTTPException(status_code=403, detail='Task with this id does not belong to you')

    await ch(conn, task['id'])
    return await get_one(conn, task['id'])