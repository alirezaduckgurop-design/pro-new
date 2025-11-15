#غلیرضا قادری 
#پروژه:دفترچه تلفن

import uvicorn
from fastapi import FastAPI
from src.config import APP_TITLE, APP_DESCRIPTION, APP_VERSION
from src.db.database import engine, Base
from src.services.routers.contacts import router as contacts_router
from src.services.routers.stats import router as stats_router

app = FastAPI(title=APP_TITLE, description=APP_DESCRIPTION, version=APP_VERSION)

app.include_router(contacts_router)
app.include_router(stats_router)

@app.get("/health", tags=["System"])
async def health():
    return {"status": "ok"}

@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

if __name__ == "__main__":
    uvicorn.run("src.main:app", host="0.0.0.0", port=8000, reload=True)