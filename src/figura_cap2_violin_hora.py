# -*- coding: utf-8 -*-
"""
Distribucion del precio de bolsa por hora del dia (diagrama de violin), figura
alternativa del capitulo 2 para comparar con el diagrama de caja. Muestra la
forma completa de la distribucion (densidad) por hora, con la mediana marcada.
Como en el boxplot, se excluyen los valores atipicos extremos (por encima del
percentil 99 del conjunto) para no distorsionar la escala.

Datos: data/processed/features_day_ahead.csv (columnas h00..h23), la misma
fuente que consume el boxplot. Paleta Okabe-Ito (config.py).
"""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from config import (PROCESSED_DIR, FIGURES_DIR, MEDIA_LATEX_DIR,
                    COLOR_PRIMARIO, COLOR_RESALTADO, BANDA_PICO)

HOUR_COLS = [f"h{h:02d}" for h in range(24)]
PICO_INI, PICO_FIN = 17.5, 21.5


def generar():
    df = pd.read_csv(PROCESSED_DIR / "features_day_ahead.csv", usecols=HOUR_COLS)
    datos = [df[c].dropna().to_numpy() for c in HOUR_COLS]

    # Se recorta la cola extrema (percentil 99 del conjunto) para que el cuerpo
    # de los violines sea legible, igual que el boxplot sin valores atipicos.
    cap = float(np.percentile(np.concatenate(datos), 99))
    datos = [d[d <= cap] for d in datos]

    fig, ax = plt.subplots(figsize=(11, 5))
    ax.axvspan(PICO_INI, PICO_FIN, color=BANDA_PICO, alpha=0.15, zorder=0,
               label="Horas pico (18 a 21 h)")

    vp = ax.violinplot(datos, positions=list(range(24)), widths=0.85,
                       showmeans=False, showmedians=True, showextrema=False)
    for cuerpo in vp["bodies"]:
        cuerpo.set(facecolor=COLOR_PRIMARIO, alpha=0.45, edgecolor=COLOR_PRIMARIO,
                   linewidth=0.9)
        cuerpo.set_zorder(3)
    vp["cmedians"].set(color=COLOR_RESALTADO, linewidth=1.8, zorder=4)

    ax.set_ylim(0, cap)
    ax.set_xticks(range(0, 24, 2))
    ax.set_xticklabels(range(0, 24, 2))
    ax.set_xlim(-0.8, 23.8)
    ax.set_xlabel("Hora del día")
    ax.set_ylabel("Precio de bolsa ($/kWh)")
    ax.set_title("Distribución del precio por hora del día (violín)")
    ax.grid(axis="y", alpha=0.3)
    ax.legend(loc="upper left", fontsize=9)
    fig.tight_layout()

    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    ruta = FIGURES_DIR / "cap2_violin_hora.png"
    fig.savefig(ruta, dpi=150, bbox_inches="tight", facecolor="white")
    if MEDIA_LATEX_DIR.exists():
        fig.savefig(MEDIA_LATEX_DIR / "cap2_violin_hora.png", dpi=150,
                    bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("Generada:", ruta.name)
    return ruta


if __name__ == "__main__":
    generar()
