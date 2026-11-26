"""Crea Palma-presentacion.html: un solo archivo con fuentes e imágenes incluidas.

Uso (desde la carpeta presentacion/):  python3 build.py
"""
import base64
import pathlib
import re

here = pathlib.Path(__file__).parent
html = (here / "index.html").read_text(encoding="utf-8")
mime = {".woff2": "font/woff2", ".jpg": "image/jpeg", ".png": "image/png", ".webp": "image/webp"}


def to_data_uri(match):
    path = here / match.group(0)
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime[path.suffix]};base64,{data}"


out = re.sub(r"assets/[\w./-]+\.(?:woff2|jpg|png|webp)", to_data_uri, html)
target = here / "Palma-presentacion.html"
target.write_text(out, encoding="utf-8")
print(f"{target.name}: {target.stat().st_size / 1024:.0f} KB")
