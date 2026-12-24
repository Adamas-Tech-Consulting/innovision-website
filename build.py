"""Build index.html and recap.html from their .src files.

Inlines the Innovision wordmark SVG. recap.src.html also gets the theme CSS from src.html.
"""
from pathlib import Path

root = Path(__file__).parent
svg = (root / "assets/innovision-wordmark.svg").read_text().strip()
svg = svg.replace('role="img" aria-label="Innovision"', 'aria-hidden="true"')

event = (root / "src.html").read_text()
theme = event.split("<style>", 1)[1].split("</style>", 1)[0].strip()
recap = (root / "recap.src.html").read_text().replace("{{THEME_CSS}}", theme)

(root / "index.html").write_text(event.replace("{{WORDMARK}}", svg))
(root / "recap.html").write_text(recap.replace("{{WORDMARK}}", svg))
print("built")
