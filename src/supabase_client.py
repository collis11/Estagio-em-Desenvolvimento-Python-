import logging
from typing import Optional

from supabase import create_client, Client

from src.config import SUPABASE_URL, SUPABASE_KEY, SUPABASE_TABLE

logger = logging.getLogger(__name__)

_client: Optional[Client] = None

def _get_client() -> Client:    
    global _client
    if _client is None:
        _client = create_client(SUPABASE_URL, SUPABASE_KEY)
        logger.debug("Cliente Supabase inicializado.")
    return _client


def fetch_contacts(limit: int = 3) -> list[dict]:
    
    try:
        client = _get_client()
        response = (
            client.table(SUPABASE_TABLE)
            .select("name, phone")
            .limit(limit)
            .execute()
        )
        contacts: list[dict] = response.data or []
        logger.debug(f"Supabase retornou {len(contacts)} contato(s).")
        return contacts
    except Exception as exc:
        logger.error(f"Erro ao buscar contatos no Supabase: {exc}")
        return []
