from fastapi import FastAPI
from sqlalchemy import text
from sqlalchemy.exc import OperationalError

from FastApiTest.database import engine
from FastApiTest.routes.user_routes import router
import uvicorn

app = FastAPI(title="FastAPI Test Project")

# include routers
app.include_router(router, prefix="/users", tags=["Users"])

@app.get("/")
def root():
    return {"message": "Welcome to FastAPI Test"}
@app.on_event("startup")
def test_db_connection():
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))  # ✅ wrap with text()
        print("✅ SQLite connection successful!")
    except OperationalError as e:
        print("❌ Database connection failed:", e)

if __name__ == "__main__":
    uvicorn.run("FastApiTest.fastapi_main:app", host="127.0.0.1", port=8080, reload=True)
