from fastapi import FastAPI
from database import Base, engine
from crud import router as missions_router

# Створюємо таблиці
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Spy Cat Agency API")

# Підключаємо роутер для місій
app.include_router(missions_router)

@app.get("/")
def root():
    return {"message": "Welcome to Spy Cat Agency API"}