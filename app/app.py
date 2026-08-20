from fastapi import FastAPI, HTTPException
from app.schemas import PostCreate, PostResponse
from app.db import Post, create_db_tables, get_async_session
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager

@asynccontextmanager

app = FastAPI()

text_posts = {
    1: {
        "title": "New post",
        "content": "Cool test post"
    },
    2: {
        "title": "Learning FastAPI",
        "content": "Started learning FastAPI today. The decorator-based routing is surprisingly simple."
    },
    3: {
        "title": "My First API",
        "content": "Built my first GET endpoint and tested it using Swagger UI."
    },
    4: {
        "title": "Python Backend",
        "content": "Exploring how Python can be used to build production-ready backend APIs."
    },
    5: {
        "title": "Database Next",
        "content": "Next step is connecting FastAPI with PostgreSQL and learning SQLAlchemy."
    },
    6: {
        "title": "Why APIs Matter",
        "content": "APIs allow different applications and services to communicate with each other."
    },
    7: {
        "title": "Debugging Is Learning",
        "content": "Getting errors while coding is normal. Understanding why they happen is where the real learning happens."
    },
    8: {
        "title": "Weekend Project",
        "content": "Planning to build a small backend project to practice CRUD operations."
    },
    9: {
        "title": "Testing Special Characters",
        "content": "Testing punctuation, numbers 123, symbols ! @ #, and different sentence lengths."
    },
    10: {
        "title": "FastAPI Progress",
        "content": "Learning routes, path parameters, query parameters, request bodies, validation, and database integration."
    }
}

@app.get("/posts")
def get_all_posts(limit: int = None):
    if limit :
        return list(text_posts.values())[:limit]
    return text_posts

@app.get("/posts/{id}")
def get_post(id :int) -> PostResponse:
    if id not in text_posts:
        raise HTTPException(status_code=404, detail="Post not found")
    return text_posts.get(id)

@app.post("/posts") 
def create_post(post: PostCreate) -> PostResponse:
    new_post = {"title": post.title, "content": post.content}
    text_posts[max(text_posts.keys())+ 1] = new_post
    return new_post 