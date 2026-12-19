from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from FstAPI.taskflow.app.api.routers.service import auth
from FstAPI.taskflow.app.api.routers.dependecy import get_db

router = APIRouter()

@router.post('/login')
async def login(connection = Depends(get_db), from_data: OAuth2PasswordRequestForm = Depends()):
        print(from_data.username, from_data.password)
        return await auth.login(connection, from_data.password, from_data.username)