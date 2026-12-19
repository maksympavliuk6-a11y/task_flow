from fastapi import APIRouter, Depends, status
from FstAPI.taskflow.app.service import users, tasks
from FstAPI.taskflow.app.api.routers.dependecy import get_db, current_admin_user

router = APIRouter()

@router.get('/admin/get_any')
async def get_any(id: int, connection = Depends(get_db), is_admin = Depends(current_admin_user)):
    return await users.get(connection, id)

@router.get('/admin/get_admins')
async def get_admins(connection = Depends(get_db), is_admin = Depends(current_admin_user)):
    return await users.admins(connection)

@router.delete('/admin/delete', status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(id: int, connection = Depends(get_db), is_admin = Depends(current_admin_user)):
    return await users.delete(connection, id)

@router.delete('/admin/delete_task', status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(task_id, connection = Depends(get_db), is_admin = Depends(current_admin_user)):
    return await tasks.delete_task(task_id, connection, user_id=None)

@router.post('/admin/add')
async def give(user_id, connection = Depends(get_db), is_admin = Depends(current_admin_user)):
    return await users.give_admin(connection, user_id)