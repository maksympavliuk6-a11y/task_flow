# A tasks management app`s backend with JWT authorization, Dependency Injection, data validation using pydantic models, database operating with aiosqlite and roles(admin/user)

## Project structure:
    Below main "taskflow" folder there is a "main" file, "static" folder(space for a fronted which is empty) and "app" folder where all features take place and work together:
      -api(endopints, dependecy, authorization, authtentication table creation if not exists)
      -service(data processing)
      -repository(updating database and fetching data from there, giving it to other "layers")
      -models.py(pydantic models' spot, data validation)
## JWT authorization:
    Takes place in api\routers\service\auth.py where token is created whith HS256 algorithm after finding a user. Afterwards, the token is returned to routers\auth.py where is a endpoint responsible for loggining in.
## Dependency Injection:
    Dependency injection remains in routers/dependency.py. Database connection(get_db), Authentication(current_user) and Authorization(current_admin_user, checks whether a user is admin and has access for a targeted endpoint) of this project rely on this file.
    The current_admin_user() has the injected current_user() which means the function first authenticates a user, than checks his role and decides whether to raise 403 Error "Forbidden" or execute the endpoint.
## Data validation:
    Models are stored in app\moddels.py. There are two classes: UserCreation and TaskCreation(they both might speak for themselves). These several models control lentgh of all the string values while creating user or task(tasks' description is an exception).
## Admin/non-admin:
    In users table, there's a "is_admin" which can either 1(admin) or 0(non-admin). In repository\users.py the value is examined and numbers are transformed into a bulean type value. Admin users can see tasks for other users', delete both users or tasks,
    get a list of all admins and ascend non-admin users.
## Database operating:
    The aiosqlite library commits all the database manipulations. Database connection is created by dependency and creates tasks and users tables if they weren't yet. I prefer aqiosqlite thanks for it's simple simplicity.
