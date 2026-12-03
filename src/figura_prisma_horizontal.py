# -*- coding: utf-8 -*-
"""
Diagrama de flujo PRISMA 2020 en disposicion HORIZONTAL, para una diapositiva
16:9. Reproduce los CINCO niveles del flujo principal del diagrama vertical
(diagrama_prisma.png), de izquierda a derecha:

  1. Registros identificados (190: Scopus 137 + WoS 53)
  2. Tras eliminar duplicados (184)         [- 6 duplicados]
  3. Cribados por titulo y resumen (184)     [- 25 excluidos]
  4. Evaluados a texto completo (159)        [- 139 no incluidos]
  5. Incluidos en la sintesis (22)           [+ 2 otras fuentes / bola de nieve]

Las exclusiones cuelgan hacia abajo (gris); las otras fuentes entran hacia
arriba (verde) en Incluidos. Es un diagrama (cajas, flechas, texto); no lee datos.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

RAIZ = Path(__file__).resolve().parents[1]
FIGURAS_DIR = RAIZ / "reports" / "figures"
MEDIA_LATEX = Path(r"D:\Claude\Paper Latex\workspace\media")

AZUL_B = "#2E5F8A"
AZUL_F = "#DCE9F5"
VERDE_B = "#4E8A5B"
VERDE_F = "#CDE8CD"
GRIS_B = "#8A8A8A"
GRIS_F = "#EFEFEF"
GRIS = "#3A3A3A"
GRIS_CLARO = "#7A7A7A"

# 5 niveles del flujo principal.
FASES = [
    {"etapa": "", "texto": "Registros\nidentificados: 190\n(Scopus 137 · WoS 53)",
     "borde": AZUL_B, "relleno": AZUL_F},
    {"etapa": "", "texto": "Tras eliminar\nduplicados: 184",
     "borde": AZUL_B, "relleno": AZUL_F},
    {"etapa": "Cribado", "texto": "Cribados por título\ny resumen: 184",
     "borde": AZUL_B, "relleno": AZUL_F},
    {"etapa": "Elegibilidad", "texto": "Evaluados a texto\ncompleto: 159",
     "borde": AZUL_B, "relleno": AZUL_F},
    {"etapa": "Incluidos", "texto": "Incluidos en la\nsíntesis: 22\n(20 bases + 2)",
     "borde": VERDE_B, "relleno": VERDE_F},
]

# Exclusiones (gris, hacia abajo) bajo las cajas 1, 2, 3.
EXCL = {
    1: "Duplicados\neliminados: 6",
    2: "Registros\nexcluidos: 25",
    3: "No incluidos: 139\n(menor pertinencia,\nredundancia)",
}


def _caja(ax, x, y, w, h, borde, relleno, lw=1.8):
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
        linewidth=lw, edgecolor=borde, facecolor=relleno, zorder=3))


def generar() -> Path:
    fig, ax = plt.subplots(figsize=(13.5, 5.2))
    ax.set_xlim(0, 13.4)
    ax.set_ylim(0, 6.2)
    ax.axis("off")

    w, h = 2.2, 1.9
    gap = 0.45
    y = 2.9
    xs = [0.3 + i * (w + gap) for i in range(5)]
    c = [x + w / 2 for x in xs]

    for fase, x, cx in zip(FASES, xs, c):
        _caja(ax, x, y, w, h, fase["borde"], fase["relleno"])
        if fase["etapa"]:
            ax.text(cx, y + h + 0.3, fase["etapa"].upper(), ha="center", va="center",
                    fontsize=10.5, color=fase["borde"], fontweight="bold")
        ax.text(cx, y + h / 2, fase["texto"], ha="center", va="center",
                fontsize=10.8, color=GRIS, linespacing=1.35)

    # Identificación abarca las cajas 1 y 2: etiqueta sobre su punto medio.
    ax.text((c[0] + c[1]) / 2, y + h + 0.3, "IDENTIFICACIÓN", ha="center", va="center",
            fontsize=10.5, color=AZUL_B, fontweight="bold")

    # flechas horizontales entre fases
    ycad = y + h / 2
    for i in range(4):
        ax.add_patch(FancyArrowPatch(
            (xs[i] + w + 0.02, ycad), (xs[i + 1] - 0.02, ycad),
            arrowstyle="-|>", mutation_scale=18, linewidth=1.9,
            color=GRIS_CLARO, zorder=2))

    # exclusiones (gris, hacia abajo) bajo cajas 1,2,3
    we, he, ye = 2.35, 1.25, 0.55
    for i, txt in EXCL.items():
        cx = c[i]
        _caja(ax, cx - we / 2, ye, we, he, GRIS_B, GRIS_F, lw=1.4)
        ax.text(cx, ye + he / 2, txt, ha="center", va="center",
                fontsize=9.8, color=GRIS, linespacing=1.25)
        ax.add_patch(FancyArrowPatch(
            (cx, y - 0.02), (cx, ye + he + 0.02),
            arrowstyle="-|>", mutation_scale=14, linewidth=1.5,
            color=GRIS_B, zorder=2))

    # otras fuentes (verde, hacia arriba) bajo caja 5 -> entra en Incluidos
    cx = c[4]
    _caja(ax, cx - we / 2, ye, we, he, VERDE_B, VERDE_F, lw=1.5)
    ax.text(cx, ye + he / 2, "Otras fuentes /\nbola de nieve: 2", ha="center", va="center",
            fontsize=9.8, color=VERDE_B, linespacing=1.25)
    ax.add_patch(FancyArrowPatch(
        (cx, ye + he + 0.02), (cx, y - 0.02),
        arrowstyle="-|>", mutation_scale=14, linewidth=1.6,
        color=VERDE_B, zorder=2))

    ax.text(6.7, 5.95, "Flujo de selección de literatura (PRISMA 2020): Scopus y Web of Science, 2021-2026",
            ha="center", va="center", fontsize=11, color=GRIS_CLARO, style="italic")

    fig.tight_layout()
    FIGURAS_DIR.mkdir(parents=True, exist_ok=True)
    ruta = FIGURAS_DIR / "prisma_horizontal.png"
    fig.savefig(ruta, dpi=150, bbox_inches="tight", facecolor="white")
    if MEDIA_LATEX.exists():
        fig.savefig(MEDIA_LATEX / "prisma_horizontal.png", dpi=150,
                    bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("Generada:", ruta.name)
    return ruta


if __name__ == "__main__":
    generar()
