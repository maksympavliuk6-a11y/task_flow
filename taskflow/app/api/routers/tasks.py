from fastapi import APIRouter, Depends, status
from FstAPI.taskflow.app.api.routers.dependecy import current_user, get_db
from FstAPI.taskflow.app.models import TaskCreation
from FstAPI.taskflow.app.service import tasks

router = APIRouter()


@router.put("/task/create")
async def create(tc: TaskCreation, connection = Depends(get_db), user_id = Depends(current_user)):
        return await tasks.create_task(tc, connection, user_id)

@router.get("/task/get")
async def get(connection = Depends(get_db), user_id = Depends(current_user)):
    return await tasks.get_tasks(connection, user_id)

@router.delete("/task/delete", status_code=status.HTTP_204_NO_CONTENT)
async def delete(task_id, connection = Depends(get_db), user_id = Depends(current_user)):
         return await tasks.delete_task(task_id, connection, user_id)

@router.get("/task/{task_id}")
async def get_1(task_id, connection = Depends(get_db), user_id = Depends(current_user)):
    return await tasks.get_1(task_id, connection, user_id)

@router.post("/task/change")
async def change(task_id, connection = Depends(get_db), user_id = Depends(current_user)):
    return tasks.change(task_id, connection, user_id)