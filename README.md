# b2bflow WhatsApp Sender

Projeto Python que lê contatos cadastrados no **Supabase** e envia, via **Z-API**, a mensagem personalizada:

> *"Olá, \<nome_contato\> tudo bem com você?"*

---

## Stack

| Serviço  | Plano usado |
|----------|-------------|
| Python 3.11+ | — |
| [Supabase](https://supabase.com) | Free |
| [Z-API](https://z-api.io) | Free |

---

## 1. Setup da tabela no Supabase

Acesse **SQL Editor** no seu projeto Supabase e execute:

```sql
create table contacts (
  id    bigint generated always as identity primary key,
  name  text not null,
  phone text not null   -- formato: 5511999999999 (DDI + DDD + número, sem + ou espaços)
);

-- Exemplos de contatos
insert into contacts (name, phone) values
  ('Maria Silva',  '5511911111111'),
  ('João Souza',   '5511922222222'),
  ('Ana Oliveira', '5511933333333');
```

> **Atenção:** o campo `phone` deve conter apenas dígitos no formato internacional (ex.: `5511999999999`).

---

## 2. Variáveis de ambiente

Copie o arquivo de exemplo e preencha com suas credenciais:

```bash
cp .env.example .env
```

| Variável | Onde encontrar |
|---|---|
| `SUPABASE_URL` | Supabase → seu projeto → **Settings → API → Project URL** |
| `SUPABASE_KEY` | Supabase → **Settings → API → anon public** |
| `SUPABASE_TABLE` | Nome da tabela (padrão: `contacts`) |
| `ZAPI_INSTANCE_ID` | [app.z-api.io](https://app.z-api.io) → sua instância → **Credenciais** |
| `ZAPI_TOKEN` | idem |
| `ZAPI_CLIENT_TOKEN` | idem |
| `MAX_CONTACTS` | Máximo de contatos por execução (padrão: `3`) |

---

## 3. Como rodar

```bash
# 1. Clone o repositório
git clone https://github.com/seu-usuario/b2bflow-whatsapp.git
cd b2bflow-whatsapp

# 2. Crie e ative o ambiente virtual
python -m venv .venv
source .venv/bin/activate        # Linux / macOS
# .venv\Scripts\activate         # Windows

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Configure as variáveis de ambiente
cp .env.example .env
# edite o .env com suas credenciais

# 5. Execute
python main.py
```

### Saída esperada

```
2025-01-01 12:00:00 [INFO] === b2bflow WhatsApp Sender iniciado ===
2025-01-01 12:00:01 [INFO] 3 contato(s) carregado(s) do Supabase.
2025-01-01 12:00:01 [INFO] Enviando para Maria Silva (5511911111111)...
2025-01-01 12:00:02 [INFO] ✅ Mensagem enviada para Maria Silva (5511911111111)
...
2025-01-01 12:00:04 [INFO] === Resumo ===
2025-01-01 12:00:04 [INFO] Enviadas com sucesso : 3
2025-01-01 12:00:04 [INFO] Falhas               : 0
2025-01-01 12:00:04 [INFO] === Finalizado ===
```

---

## Estrutura do projeto

```
b2bflow-whatsapp/
├── main.py              # Orquestra o fluxo principal
├── src/
│   ├── config.py        # Carrega e valida variáveis de ambiente
│   ├── supabase_client.py  # Busca contatos no Supabase
│   └── zapi_client.py   # Envia mensagens via Z-API
├── requirements.txt
├── .env.example
└── .gitignore
```

---

## Pré-requisitos da Z-API

- Instância criada e **WhatsApp conectado** (QR Code escaneado).
- Instância **ativa** (free tier exige atividade regular).
- Número de destino deve estar salvo na agenda ou ter conversado recentemente para evitar bloqueio.

---

## Licença

MIT
