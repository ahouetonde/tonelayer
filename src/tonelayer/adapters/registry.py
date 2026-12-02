"""Central language adapter registry (built-in, dynamic, and pip entry_points plugins)."""

from __future__ import annotations

from importlib import metadata
from typing import Type

from tonelayer.adapters.base import LanguageAdapter

ENTRY_POINT_GROUP = "tonelayer.adapters"

_ADAPTERS: dict[str, Type[LanguageAdapter]] = {}
_ALIASES: dict[str, str] = {}
_DISCOVERED = False


def register_adapter(adapter_cls: Type[LanguageAdapter]) -> Type[LanguageAdapter]:
    """Register a language adapter class (also usable as a decorator)."""
    if not issubclass(adapter_cls, LanguageAdapter):
        raise TypeError(f"{adapter_cls!r} must subclass LanguageAdapter.")
    code = adapter_cls.lang_code.strip().lower()
    if not code:
        raise ValueError(f"{adapter_cls.__name__} must define a non-empty lang_code.")

    _ADAPTERS[code] = adapter_cls
    _ALIASES[code] = code
    for alias in getattr(adapter_cls, "aliases", ()):
        _ALIASES[alias.strip().lower()] = code
    return adapter_cls


def _discover_adapters() -> None:
    """Load built-in adapters and third-party plugins declared via entry_points."""
    global _DISCOVERED
    if _DISCOVERED:
        return
    _DISCOVERED = True

    from tonelayer.adapters.fon import FonAdapter

    register_adapter(FonAdapter)

    try:
        eps = metadata.entry_points(group=ENTRY_POINT_GROUP)
    except TypeError:  # pragma: no cover
        eps = metadata.entry_points().get(ENTRY_POINT_GROUP, ())  # type: ignore[assignment]

    for ep in eps:
        if ep.name.lower() in _ADAPTERS:
            continue
        try:
            loaded = ep.load()
            if isinstance(loaded, type) and issubclass(loaded, LanguageAdapter):
                register_adapter(loaded)
        except Exception:
            continue


def get_adapter(lang: str) -> LanguageAdapter:
    """Instantiate the adapter matching a language code or alias."""
    _discover_adapters()
    key = lang.strip().lower()
    canonical_code = _ALIASES.get(key)
    if canonical_code is None or canonical_code not in _ADAPTERS:
        available = ", ".join(sorted(_ADAPTERS))
        raise KeyError(
            f"Unsupported language '{lang}'. Available adapters: {available}"
        )
    return _ADAPTERS[canonical_code]()


def list_adapters() -> list[dict[str, object]]:
    """Return metadata for all registered language adapters."""
    _discover_adapters()
    items: list[dict[str, object]] = []
    for code in sorted(_ADAPTERS):
        cls = _ADAPTERS[code]
        items.append(
            {
                "lang_code": cls.lang_code,
                "lang_name": cls.lang_name,
                "aliases": list(cls.aliases),
                "tones": dict(cls.tone_names),
                "varieties": list(cls.varieties),
                "rules": len(cls.rules),
            }
        )
    return items
