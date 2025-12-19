"""Utility functions for the GetMailer SDK."""

import asyncio
import time
from typing import Any, Callable, Dict, Optional, TypeVar, Union

T = TypeVar("T")


def to_camel_case(snake_str: str) -> str:
    """Convert snake_case to camelCase."""
    components = snake_str.split("_")
    return components[0] + "".join(x.title() for x in components[1:])


def to_snake_case(camel_str: str) -> str:
    """Convert camelCase to snake_case."""
    result = []
    for i, char in enumerate(camel_str):
        if char.isupper() and i > 0:
            result.append("_")
        result.append(char.lower())
    return "".join(result)


def dict_to_camel_case(data: Dict[str, Any]) -> Dict[str, Any]:
    """Convert dictionary keys from snake_case to camelCase."""
    result: Dict[str, Any] = {}
    for key, value in data.items():
        camel_key = to_camel_case(key)
        if isinstance(value, dict):
            result[camel_key] = dict_to_camel_case(value)
        elif isinstance(value, list):
            result[camel_key] = [
                dict_to_camel_case(item) if isinstance(item, dict) else item
                for item in value
            ]
        else:
            result[camel_key] = value
    return result


def dict_to_snake_case(data: Dict[str, Any]) -> Dict[str, Any]:
    """Convert dictionary keys from camelCase to snake_case."""
    result: Dict[str, Any] = {}
    for key, value in data.items():
        snake_key = to_snake_case(key)
        if isinstance(value, dict):
            result[snake_key] = dict_to_snake_case(value)
        elif isinstance(value, list):
            result[snake_key] = [
                dict_to_snake_case(item) if isinstance(item, dict) else item
                for item in value
            ]
        else:
            result[snake_key] = value
    return result


def normalize_list_field(value: Union[str, list[str]]) -> list[str]:
    """Normalize a field that can be a string or list of strings."""
    if isinstance(value, str):
        return [value]
    return value


def sleep(seconds: float) -> None:
    """Sleep for a given number of seconds."""
    time.sleep(seconds)


async def async_sleep(seconds: float) -> None:
    """Async sleep for a given number of seconds."""
    await asyncio.sleep(seconds)


def remove_none_values(data: Dict[str, Any]) -> Dict[str, Any]:
    """Remove None values from a dictionary."""
    return {k: v for k, v in data.items() if v is not None}
