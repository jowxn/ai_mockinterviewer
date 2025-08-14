from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from interview_chain import build_chain

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/interview")
async def interview(request: Request):
    data = await request.json()
    user_input = data.get("question", "")

    chain = build_chain()
    result = chain.invoke({"question": user_input})

    return {"response": result}