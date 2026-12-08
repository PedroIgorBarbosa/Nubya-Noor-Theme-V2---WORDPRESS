#!/usr/bin/env python3
"""Verifica contraste WCAG de cores hex sRGB opacas, sem dependências externas."""
import argparse
import re


def luminance(color):
    if not re.fullmatch(r"#?[0-9a-fA-F]{6}", color):
        raise ValueError(f"Cor inválida: {color!r}. Use RRGGBB ou #RRGGBB.")
    rgb = color.lstrip("#")
    srgb = [int(rgb[i:i+2], 16) / 255 for i in (0, 2, 4)]
    linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in srgb]
    return sum(a * b for a, b in zip(linear, (0.2126, 0.7152, 0.0722)))


def contrast(a, b):
    lo, hi = sorted((luminance(a), luminance(b)))
    return (hi + 0.05) / (lo + 0.05)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("foreground")
    p.add_argument("background")
    p.add_argument("--minimum", type=float, default=4.5)
    a = p.parse_args()
    if not 1 <= a.minimum <= 21:
        p.error("--minimum deve estar entre 1 e 21")
    try:
        ratio = contrast(a.foreground, a.background)
    except ValueError as e:
        p.error(str(e))
    print(f"{a.foreground} / {a.background}: {ratio:.4f}:1 | mínimo {a.minimum:g}:1 | {'PASSOU' if ratio >= a.minimum else 'FALHOU'}")
    return 0 if ratio >= a.minimum else 1


if __name__ == "__main__":
    raise SystemExit(main())
