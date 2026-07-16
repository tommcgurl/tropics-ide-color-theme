"""Python — Tropics theme preview"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from enum import Enum, auto
from pathlib import Path
from typing import Any, Iterator, Optional


class Variant(Enum):
    """Theme variant inspired by tropical scenery."""

    LIGHT = auto()
    DARK = auto()

    def __str__(self) -> str:
        return f"tropics-{self.name.lower()}"


@dataclass(frozen=True)
class ColorPalette:
    """Colors drawn from palm canopy and sunset skies."""

    sky: str = "#3BA4C4"
    palm: str = "#2D6A4F"
    sunset: str = "#FF8C61"

    def as_dict(self) -> dict[str, str]:
        return {"sky": self.sky, "palm": self.palm, "sunset": self.sunset}


@dataclass
class ThemeConfig:
    theme: Variant = Variant.LIGHT
    palette: ColorPalette = field(default_factory=ColorPalette)

    @classmethod
    def from_file(cls, path: Path) -> ThemeConfig:
        """Load config from a JSON file."""
        data: dict[str, Any] = json.loads(path.read_text())
        variant = Variant[data["theme"].upper()]
        palette = ColorPalette(**data.get("palette", {}))
        return cls(theme=variant, palette=palette)


class ThemeManager:
    """Manages active theme state and color resolution."""

    def __init__(self, config: ThemeConfig) -> None:
        self._config = config
        self._cache: dict[str, str] = {}

    @property
    def variant(self) -> Variant:
        return self._config.theme

    @variant.setter
    def variant(self, value: Variant) -> None:
        self._config.theme = value
        self._cache.clear()

    def resolve(self, key: str) -> Optional[str]:
        if key not in self._cache:
            colors = self._config.palette.as_dict()
            if key not in colors:
                return None
            self._cache[key] = colors[key]
        return self._cache[key]

    def __iter__(self) -> Iterator[tuple[str, str]]:
        for name, value in self._config.palette.as_dict().items():
            yield name, value


def greet(name: str, *, excited: bool = False) -> str:
    """Return a tropical greeting."""
    prefix = "Wow" if excited else "Hello"
    return f"{prefix}, {name}! Welcome to the tropics."


# f-strings, comprehensions, pattern matching (3.10+)
if __name__ == "__main__":
    manager = ThemeManager(ThemeConfig())
    manager.variant = Variant.DARK

    colors = [f"{k}={v}" for k, v in manager]
    print(", ".join(colors))

    message = greet("developer", excited=True)
    print(message)

    # Pattern matching
    match manager.variant:
        case Variant.LIGHT:
            print("Sun-drenched palms")
        case Variant.DARK:
            print("Sunset silhouettes")

    # None, True, False, numbers
    threshold: float = 0.85
    enabled = True
    result = None
