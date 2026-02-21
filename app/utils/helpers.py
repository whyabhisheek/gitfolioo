import base64
from typing import Any


def encode_base64(content: str) -> str:
    return base64.b64encode(content.encode("utf-8")).decode("utf-8")


def decode_base64(content: str) -> str:
    return base64.b64decode(content.encode("utf-8")).decode("utf-8")


def safe_get(dictionary: dict[str, Any], *keys: str, default: Any = None) -> Any:
    for key in keys:
        if isinstance(dictionary, dict):
            dictionary = dictionary.get(key, default)
        else:
            return default
    return dictionary
