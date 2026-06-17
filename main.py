"""
b2bflow WhatsApp Sender
Lê contatos do Supabase e envia mensagens via Z-API.
"""

import logging
import sys

from src.supabase_client import fetch_contacts
from src.zapi_client import send_whatsapp_message
from src.config import MAX_CONTACTS

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)],
)
logger = logging.getLogger(__name__)


def build_message(name: str) -> str:
    return f"Olá, {name} tudo bem com você?"


def main() -> None:
    logger.info("=== b2bflow WhatsApp Sender iniciado ===")

    contacts = fetch_contacts(limit=MAX_CONTACTS)
    if not contacts:
        logger.warning("Nenhum contato encontrado no Supabase. Encerrando.")
        return

    logger.info(f"{len(contacts)} contato(s) carregado(s) do Supabase.")

    success_count = 0
    error_count = 0

    for contact in contacts:
        name = contact.get("name", "").strip()
        phone = contact.get("phone", "").strip()

        if not name or not phone:
            logger.warning(f"Contato inválido (dados incompletos): {contact}")
            error_count += 1
            continue

        message = build_message(name)
        logger.info(f"Enviando para {name} ({phone})...")

        sent = send_whatsapp_message(phone=phone, message=message)
        if sent:
            logger.info(f"✅ Mensagem enviada para {name} ({phone})")
            success_count += 1
        else:
            logger.error(f"❌ Falha ao enviar para {name} ({phone})")
            error_count += 1

    logger.info("=== Resumo ===")
    logger.info(f"Enviadas com sucesso : {success_count}")
    logger.info(f"Falhas               : {error_count}")
    logger.info("=== Finalizado ===")


if __name__ == "__main__":
    main()
