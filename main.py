from fastapi import FastAPI, Request, Depends
from sqlalchemy.orm import Session
from database import Base, engine, get_db
from models import RequestData
import uvicorn

# 🔧 Cria tabelas automaticamente no banco, se não existirem
Base.metadata.create_all(bind=engine)

# 🚀 Inicializa o app FastAPI
app = FastAPI(title="FastAPI + MySQL Monolito")

@app.post("/receber/")
async def receber_dados(request: Request, db: Session = Depends(get_db)):
    """
    Recebe JSON e salva no MySQL como texto.
    """
    data = await request.json()  # recebe o corpo JSON da requisição

    novo_registro = RequestData(endpoint=str(request.url))
    novo_registro.set_data(data)  # converte para JSON string

    db.add(novo_registro)
    db.commit()
    db.refresh(novo_registro)

    return {"status": "sucesso", "id": novo_registro.id}

# ✅ Roda com `python main.py`
if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
