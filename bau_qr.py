#!/usr/bin/env python3
"""Erzeugt beide Regal-Codes. Zusatzpaket: segno."""
from pathlib import Path
import segno

root = Path(__file__).resolve().parent
qr = segno.make("https://github.com/bitemedigital", error="h", micro=False, boost_error=False)
qr.save(root / "qr-regal.png", scale=16, border=4, dark="#000000", light="#ffffff")
qr.save(root / "qr-regal.svg", scale=16, border=4, dark="#000000", light="#ffffff", xmldecl=True)
print("PNG und SVG erzeugt: schwarz auf weiß, vier Module Ruhezone.")
