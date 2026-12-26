from dataclasses import dataclass
from typing import Literal

@dataclass(frozen=True)
class Color:
    name: str
    value: str

def palette(mode: Literal["dark", "light"]) -> list[Color]:
    """Return the semantic colors for each appearance."""
    if mode == "dark":
        return [
            Color("surface", "#161616"),
            Color("foreground", "#F5F5F5"),
            Color("accent", "#91B4E0"),
        ]
    return [
        Color("surface", "#FFFFFF"),
        Color("foreground", "#262626"),
        Color("accent", "#245A9D"),
    ]

for color in palette("dark"):
    print(f"{color.name}: {color.value}")
