# API Cálculo de ICMS 🧾

API simples em Python (FastAPI) para calcular ICMS por estado de origem do cliente.

---

## ⚙️ Instalação

```bash
pip install -r requirements.txt
```

---

## ▶️ Rodar a API

```bash
uvicorn main:app --reload --port 8000
```

Acesse em: http://localhost:8000

Documentação automática: http://localhost:8000/docs

---

## 📬 Exemplo de requisição (Postman ou N8N)

**POST** `http://localhost:8000/calcular-icms`

**Body (JSON):**
```json
{
  "nome_cliente": "João Silva",
  "origem_cliente": "SP",
  "numero_nota_fiscal": "NF-2024-001",
  "valor_total_nota": 5000.00,
  "quantidade_itens": 10
}
```

**Resposta:**
```json
{
  "nome_cliente": "João Silva",
  "origem_cliente": "SP",
  "numero_nota_fiscal": "NF-2024-001",
  "valor_total_nota": 5000.0,
  "quantidade_itens": 10,
  "aliquota_icms_percentual": "18%",
  "valor_icms_reais": 900.0,
  "gerado_em": "2026-05-08T14:40:20.123456"
}
```

---

## 📁 Arquivos gerados

Os JSONs são salvos automaticamente na pasta `notas_geradas/` no mesmo diretório da aplicação.

---

## 🗺️ Tabela de alíquotas

| Estado         | Alíquota |
|----------------|----------|
| SP             | 18%      |
| MS, PR, RS, RJ, SC | 12% |
| Demais estados | 7%       |
