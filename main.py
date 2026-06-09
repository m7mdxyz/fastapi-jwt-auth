import uvicorn
from fastapi import FastAPI, Body, Depends, Request, HTTPException, UploadFile, File
from app.model import PostSchema, UserSchema, UserLoginSchema
from app.auth.jwt_handler import signJWT, decodeJWT
from app.auth.jwt_bearer import jwtBearer, adminBearer
import time
import os
import uuid


posts = [
    {
        "id": 1,
        "title": "Penguins 🐧",
        "content": "Penguins are a group of aquatic flightless birds."
    },
    {
        "id": 2,
        "title": "Dogs 🐶",
        "content": "Dogs are domesticated mammals, not natural wild animals."
    },
    {
        "id": 3,
        "title": "Cats 🐱",
        "content": "Cats are small, carnivorous mammals that are often kept as pets."
    }
]

users = []

app = FastAPI()


ip_requests = {}

@app.middleware("http")
async def rate_limit_middleware(request: Request, call_next):
    client_ip = request.client.host
    current_time = time.time()
    
    # Initialize or clean up old requests for the IP
    if client_ip not in ip_requests:
        ip_requests[client_ip] = []
    ip_requests[client_ip] = [t for t in ip_requests[client_ip] if current_time - t < 60]
    
    # Rate Limit: Max 10 requests per minute
    if len(ip_requests[client_ip]) >= 10:
        raise HTTPException(status_code=429, detail="Too Many Requests")
    
    # Record the current request timestamp
    ip_requests[client_ip].append(current_time)
    
    # Proceed to the next middleware or route
    response = await call_next(request)
    return response


#1 Get - for testing
@app.get("/", tags=["test"])
def greet():
    return {"Hello":"World"}


#2 Get Posts
@app.get("/posts", tags=["posts"])
def get_posts():
    return {"data": posts}


#3 Get single post by id
@app.get("/posts/{id}", tags=["posts"], summary="Get a single post by id")
def get_post(id: int):
    if id < 1 or id > len(posts):
        return {"message": "Invalid id"}
    for post in posts:
        if post["id"] == id:
            return {"data": post}
    return {"message": "Post not found"}


#4 Post a blog post [A handler for creating a new post]
@app.post("/posts", dependencies=[Depends(jwtBearer())], tags=["posts"])
def add_post(post: PostSchema):
    post.id = len(posts) + 1
    posts.append(post.model_dump())
    return {"Info": "Post added!"}


#5 User registration
@app.post("/user/signup", tags=["user"])
def user_signup(user: UserSchema = Body(default=None)):
    users.append(user)
    return signJWT(user.email, user.is_admin)


def check_user(data: UserLoginSchema):
    for user in users:
        if user.email == data.email and user.password == data.password:
            return user
    return None


@app.post("/user/login", tags=["user"])
def user_login(user: UserLoginSchema = Body(default=None)):
    matched = check_user(user)
    if matched:
        return signJWT(matched.email, matched.is_admin)
    return {"message": "Invalid email or password"}


@app.get("/users", dependencies=[Depends(adminBearer())], tags=["admin"])
def get_users():
    return {"data": [u.model_dump(exclude={"password"}) for u in users]}


@app.post("/user/avatar", tags=["user"])
async def upload_avatar(file: UploadFile = File(...), token: str = Depends(jwtBearer())):
    payload = decodeJWT(token)
    user_email = payload["user_id"]

    user = next((u for u in users if u.email == user_email), None)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if file.content_type not in ["image/jpeg", "image/png"]:
        raise HTTPException(status_code=400, detail="Only JPEG or PNG allowed!")

    # Delete old avatar file if one already exists
    if user.avatar:
        old_path = f"avatars/{user.avatar}"
        if os.path.exists(old_path):
            os.remove(old_path)

    _, ext = os.path.splitext(file.filename)
    safe_filename = f"{uuid.uuid4().hex}{ext}"
    file_location = f"avatars/{safe_filename}"
    with open(file_location, "wb") as f:
        f.write(await file.read())

    user.avatar = safe_filename
    return {"detail": "Avatar uploaded!", "avatar_name": safe_filename}

