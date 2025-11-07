from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import os

app = FastAPI()

app.add_middleware(
      CORSMiddleware,
      allow_origins=["*"],
      allow_credentials=False,
      allow_methods=["*"],
      allow_headers=["*"],
)

# @app.get('/')
# async def read_root():
#     return {"Hello": "World"}

# @app.get("/user/{id}")
# async def read_user(id: str):
#     return {"id": id}

# @app.get("/user")
# async def read_user():
#     return {"name": "LOVE"}

# @app.get("/food/{food}")
# async def read_food(food: str):
#     if food == "burger":
#         a = "🍔🍔"
#     elif food == "fries":
#         a = "🍟🍟"
#     else:
#         a = "😒😒"
#     return {"msg": a + "が注文されました"}

@app.get("/food/burger")
async def read_food(what: str = Query(max_length=8)):
    if what == "cheese":
           e = "🍔🍔"
    else:
            e = "🌭🌭"
    return {"msg": e + "が注文されました"}

if __name__ == "__main__":
      port = int(os.environ.get("PORT", 8000))
      uvicorn.run(app, host="0.0.0.0", port=port)