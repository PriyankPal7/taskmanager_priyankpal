# taskmanager_priyankpal
taskmanager project for zippee
1. First a User should Register, with username and password with POST Method at url: http://127.0.0.1:8000/api/register/    

2. username and password should be in the format like  {"username": "newuser", "password": "newpassword"} .

3. Login or Registered user should get JWT Token with method POST at url: http://127.0.0.1:8000/api/token/ and in body pass your {"username": "newuser", "password": "newpassword"} , you will get access token. Copy or save that token for Future.

4. JWT Token is valid for some time only. It gets expired in some time, If request doesnot work , means token is expird. Then you have to take the token again.

5. Add JWT Token in Authorization in Bearer Token and hit http://localhost:8000/api/tasks/ with POST method and in body send {"title": "Sample Task", "description": "Do something"} to create task. To UPDATE AND DELETE hit same api ending with id of that instance with method PUT AND DELETE, http://localhost:8000/api/tasks/{id}/

6. REST API is authenticated with JWT Token.
7. Taskmanager project is ready.
