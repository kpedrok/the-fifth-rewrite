"""Layout shared by the renderer, script, score, guide, and recorder."""

from pathlib import Path

VIDEO = Path(__file__).resolve().parents[1]
REPO = VIDEO.parent
WORK = REPO / "build" / "video"
OUT = REPO / "dist"
FONTS = REPO / "node_modules" / "@expo-google-fonts"


def font_path(stem):
    family, name = stem.split("/")
    variant = name.split("_", 1)[1]
    font = FONTS / family / variant / (name + ".ttf")
    if not font.is_file():
        raise FileNotFoundError(
            f"Missing {font.name}. Run npm ci --ignore-scripts at the repository root."
        )
    return str(font)
