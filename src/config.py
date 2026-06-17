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

SUPABASE_URL: str = _require("SUPABASE_URL")
SUPABASE_KEY: str = _require("SUPABASE_KEY")

SUPABASE_TABLE: str = os.getenv("SUPABASE_TABLE", "contacts")

ZAPI_INSTANCE_ID: str = _require("ZAPI_INSTANCE_ID")
ZAPI_TOKEN: str = _require("ZAPI_TOKEN")
ZAPI_CLIENT_TOKEN: str = _require("ZAPI_CLIENT_TOKEN")

MAX_CONTACTS: int = int(os.getenv("MAX_CONTACTS", "3"))
