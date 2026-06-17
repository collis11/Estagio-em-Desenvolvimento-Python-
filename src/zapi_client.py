"""
Módulo responsável por enviar mensagens via Z-API.
"""

import logging
import requests

from src.config import ZAPI_INSTANCE_ID, ZAPI_TOKEN, ZAPI_CLIENT_TOKEN

logger = logging.getLogger(__name__)

ZAPI_BASE_URL = (
    f"https://api.z-api.io/instances/{ZAPI_INSTANCE_ID}/token/{ZAPI_TOKEN}"
)
TIMEOUT_SECONDS = 15


def send_whatsapp_message(phone: str, message: str) -> bool:
    """
    Envia uma mensagem de texto via Z-API.

    Args:
        phone   : Número no formato internacional sem '+' (ex.: 5511999999999).
        message : Texto da mensagem a ser enviada.

    Returns:
        True se o envio foi aceito pela API, False caso contrário.
    """
    url = f"{ZAPI_BASE_URL}/send-text"
    headers = {
        "Content-Type": "application/json",
        "Client-Token": ZAPI_CLIENT_TOKEN,
    }
    payload = {
        "phone": phone,
        "message": message,
    }

    try:
        response = requests.post(
            url, json=payload, headers=headers, timeout=TIMEOUT_SECONDS
        )
        response.raise_for_status()
        data = response.json()

        # Z-API retorna {"zaapId": "...", "messageId": "..."} em caso de sucesso
        if data.get("zaapId") or data.get("messageId"):
            return True

        logger.warning(f"Resposta inesperada da Z-API para {phone}: {data}")
        return False

    except requests.exceptions.HTTPError as exc:
        logger.error(
            f"Erro HTTP ao enviar para {phone}: {exc.response.status_code} – {exc.response.text}"
        )
    except requests.exceptions.ConnectionError:
        logger.error(f"Erro de conexão ao tentar enviar para {phone}.")
    except requests.exceptions.Timeout:
        logger.error(f"Timeout ao enviar para {phone} (>{TIMEOUT_SECONDS}s).")
    except Exception as exc:
        logger.error(f"Erro inesperado ao enviar para {phone}: {exc}")

    return False
