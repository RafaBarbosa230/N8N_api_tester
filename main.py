from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
import json
import os
 
app = FastAPI(
    title="API Receptora - Notas Fiscais",
    description="Recebe o JSON processado pelo N8N e salva localmente",
    version="1.0.0"
)
 
# --------------------------------------------------------------------------- #
# Schema — espelha exatamente o que o N8N envia
# --------------------------------------------------------------------------- #
class NotaFiscalProcessada(BaseModel):
    nome_cliente: str
    origem_cliente: str
    numero_nota_fiscal: str
    valor_total_nota: float
    quantidade_itens: int
    aliquota_icms_percentual: str
    valor_icms_reais: float
 
# --------------------------------------------------------------------------- #
# Endpoints
# --------------------------------------------------------------------------- #
@app.get("/", tags=["Health"])
def health_check():
    return {"status": "ok", "message": "API receptora rodando!"}
 
 
@app.post("/receber-nota", tags=["Notas"])
def receber_nota(payload: NotaFiscalProcessada):
    pasta = os.path.join(os.path.dirname(__file__), "notas_geradas")
    os.makedirs(pasta, exist_ok=True)
 
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    nome_arquivo = f"nota_{payload.numero_nota_fiscal}_{timestamp}.json".replace("/", "-")
    caminho = os.path.join(pasta, nome_arquivo)
 
    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(payload.model_dump(), f, ensure_ascii=False, indent=2)
 
    print(f"[INFO] Arquivo salvo em: {caminho}")
 
    return {
        "status": "sucesso",
        "mensagem": "Nota fiscal recebida e salva com sucesso.",
        "arquivo": nome_arquivo
    }