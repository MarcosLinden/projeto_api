from fastapi import FastAPI
from tarefas_api.router_tarefas import router as tarefas_router
from tarefas_api.router_usuarios import router as usuarios_router

app = FastAPI(title='API de Gerenciamento de Tarefas')



app.include_router(tarefas_router)
app.include_router(usuarios_router)

@app.get('/')
def home():
    return {"status" : "API rodando"}