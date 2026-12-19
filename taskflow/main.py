from fastapi import FastAPI, Request
import time
import os
from starlette.staticfiles import StaticFiles

from FstAPI.taskflow.app.api.routers.auth import router as auth_router
from FstAPI.taskflow.app.api.routers.users import router as users_router
from FstAPI.taskflow.app.api.routers.admin import router as admin_router
from FstAPI.taskflow.app.api.routers.tasks import router as tasks_router


app = FastAPI()

@app.middleware('http')
async def count_time(request: Request, call_next):
    start = time.time()

    response = await call_next(request)

    print(time.time() - start)

    return response

app.include_router(auth_router, prefix='/api/routers', tags=['login'])
app.include_router(users_router, prefix='/api/routers', tags=['users'])
app.include_router(tasks_router, prefix='/api/routers', tags=['tasks'])
app.include_router(admin_router, prefix='/api/routers', tags=['admin'])


path = os.path.join(os.path.dirname(__file__), 'static')
app.mount('/static', StaticFiles(directory=path), name='static')
