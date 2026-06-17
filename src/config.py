"""
Carrega e valida as variáveis de ambiente necessárias para o projeto.
"""

import os
from dotenv import load_dotenv

load_dotenv()


def _require(var: str) -> str:
    value = os.getenv(var, "").strip()
    if not value:
        raise EnvironmentError(
            f"Variável de ambiente obrigatória não definida: {var}\n"
            "Verifique seu arquivo .env ou as variáveis de ambiente do sistema."
        )
    return value


# ── Supabase ──────────────────────────────────────────────────────────────────
SUPABASE_URL: str = _require("SUPABASE_URL")
SUPABASE_KEY: str = _require("SUPABASE_KEY")

# Nome da tabela que contém os contatos (padrão: contacts)
SUPABASE_TABLE: str = os.getenv("SUPABASE_TABLE", "contacts")

# ── Z-API ─────────────────────────────────────────────────────────────────────
ZAPI_INSTANCE_ID: str = _require("ZAPI_INSTANCE_ID")
ZAPI_TOKEN: str = _require("ZAPI_TOKEN")
ZAPI_CLIENT_TOKEN: str = _require("ZAPI_CLIENT_TOKEN")

# ── Geral ─────────────────────────────────────────────────────────────────────
# Número máximo de contatos que serão processados por execução
MAX_CONTACTS: int = int(os.getenv("MAX_CONTACTS", "3"))
