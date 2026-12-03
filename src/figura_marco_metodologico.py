# -*- coding: utf-8 -*-
"""
Diagrama horizontal de los marcos metodologicos del trabajo, para una diapositiva
16:9. Tres marcos en paralelo, cada uno con su rol y sus elementos clave:
  - PICOC: formula la pregunta (sus 5 componentes).
  - PRISMA 2020: revision sistematica de literatura (fuentes, periodo, resultado).
  - CRISP-DM: desarrollo del proyecto (sus 6 fases).

Es un diagrama (cajas, texto); no lee datos. Paleta academica sobria.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

RAIZ = Path(__file__).resolve().parents[1]
FIGURAS_DIR = RAIZ / "reports" / "figures"
MEDIA_LATEX = Path(r"D:\Claude\Paper Latex\workspace\media")

GRIS = "#3A3A3A"
GRIS_CLARO = "#6E6E6E"

MARCOS = [
    {
        "nombre": "PICOC", "rol": "Formula la pregunta",
        "items": ["Población", "Intervención", "Comparación", "Resultado (Outcome)", "Contexto"],
        "borde": "#2E4053", "relleno": "#E7ECF1",
    },
    {
        "nombre": "PRISMA 2020", "rol": "Revisión sistemática",
        "items": ["Scopus y Web of Science", "Periodo 2021-2026",
                  "Cribado por título y resumen", "190 → 22 estudios"],
        "borde": "#3F6E63", "relleno": "#E6EEEB",
    },
    {
        "nombre": "CRISP-DM", "rol": "Desarrollo en 6 fases",
        "items": ["Comprensión del negocio", "Comprensión de los datos",
                  "Preparación de los datos", "Modelado", "Evaluación", "Despliegue"],
        "borde": "#9C4A33", "relleno": "#F2E8E4",
    },
]


def generar() -> Path:
    fig, ax = plt.subplots(figsize=(13.5, 5.8))
    ax.set_xlim(0, 12.6)
    ax.set_ylim(0, 6)
    ax.axis("off")

    w, h = 3.6, 4.95
    y = 0.45
    xs = [0.4 + i * (w + 0.5) for i in range(3)]
    c = [x + w / 2 for x in xs]

    for m, x, cx in zip(MARCOS, xs, c):
        ax.add_patch(FancyBboxPatch(
            (x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.10",
            linewidth=2.0, edgecolor=m["borde"], facecolor=m["relleno"], zorder=2))
        # nombre (grande, arriba)
        ax.text(cx, y + h - 0.5, m["nombre"], ha="center", va="center",
                fontsize=18, color=m["borde"], fontweight="bold")
        # rol (italica, debajo del nombre)
        ax.text(cx, y + h - 1.15, m["rol"], ha="center", va="center",
                fontsize=12, color=GRIS, style="italic")
        # items (vinetas, alineadas a la izquierda)
        xb = x + 0.42
        y0 = y + h - 1.9
        for k, it in enumerate(m["items"]):
            ax.text(xb, y0 - k * 0.47, "•  " + it, ha="left", va="center",
                    fontsize=11.5, color=GRIS)

    # flechas entre cajas (a media altura)
    ycad = y + h / 2
    for i in range(2):
        ax.add_patch(FancyArrowPatch(
            (xs[i] + w + 0.02, ycad), (xs[i + 1] - 0.02, ycad),
            arrowstyle="-|>", mutation_scale=20, linewidth=2.0,
            color=GRIS_CLARO, zorder=1))

    fig.tight_layout()
    FIGURAS_DIR.mkdir(parents=True, exist_ok=True)
    ruta = FIGURAS_DIR / "marco_metodologico.png"
    fig.savefig(ruta, dpi=150, bbox_inches="tight", facecolor="white")
    if MEDIA_LATEX.exists():
        fig.savefig(MEDIA_LATEX / "marco_metodologico.png", dpi=150,
                    bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("Generada:", ruta.name)
    return ruta


if __name__ == "__main__":
    generar()
