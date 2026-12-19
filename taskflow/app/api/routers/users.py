from fastapi import APIRouter, Depends
from FstAPI.taskflow.app.api.routers.dependecy import get_db, current_user
from FstAPI.taskflow.app.models import UserCreation
from FstAPI.taskflow.app.service import users

router = APIRouter()

@router.put('/users/add')
async def add_user(uc: UserCreation, connection = Depends(get_db)):
        return await users.add_user(connection, uc)


@router.get('/users/get')
async def get(connection = Depends(get_db), user_id = Depends(current_user)):
        return await users.me(connection, user_id)

@router.get('/users/get_aatst')
async def get_all(connection = Depends(get_db)):
        return await users.get_a(connection)