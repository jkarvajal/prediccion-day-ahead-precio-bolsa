# -*- coding: utf-8 -*-
"""
Persistencia diaria del precio de bolsa: diagrama de dispersion del precio de
cada hora frente al de esa misma hora del dia anterior (capitulo 2, subseccion
de estructura temporal). La nube se agrupa sobre la diagonal (hoy = ayer), lo
que ilustra la fuerte memoria de corto plazo (correlacion cercana a 0,95) y por
que la persistencia diaria es una linea base dificil de superar.

Datos: data/processed/features_day_ahead.csv (FECHA + h00..h23), la misma fuente
que las demas figuras del capitulo. Paleta academica (azul pizarra + ladrillo).
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
DATOS = RAIZ / "data" / "processed" / "features_day_ahead.csv"
FIGURAS_DIR = RAIZ / "reports" / "figures"
MEDIA_LATEX = Path(r"D:\Claude\Paper Latex\workspace\media")

AZUL = "#2E4053"
LADRILLO = "#9C4A33"
HOUR_COLS = [f"h{h:02d}" for h in range(24)]


def generar() -> Path:
    df = pd.read_csv(DATOS, usecols=["FECHA"] + HOUR_COLS)
    df["FECHA"] = pd.to_datetime(df["FECHA"])
    df = df.sort_values("FECHA").reset_index(drop=True)

    # Pares (misma hora el dia anterior, misma hora hoy) para dias consecutivos.
    consecutivo = df["FECHA"].diff().dt.days.to_numpy() == 1
    ayer, hoy = [], []
    arr = df[HOUR_COLS].to_numpy()
    for i in range(1, len(df)):
        if consecutivo[i]:
            ayer.append(arr[i - 1])
            hoy.append(arr[i])
    ayer = np.concatenate(ayer)
    hoy = np.concatenate(hoy)
    msk = ~(np.isnan(ayer) | np.isnan(hoy))
    ayer, hoy = ayer[msk], hoy[msk]
    r = float(np.corrcoef(ayer, hoy)[0, 1])

    cap = float(np.percentile(np.concatenate([ayer, hoy]), 99))

    # Submuestra para una nube legible y un archivo liviano.
    rng = np.random.default_rng(7)
    n = len(ayer)
    idx = rng.choice(n, size=min(20000, n), replace=False)

    fig, ax = plt.subplots(figsize=(6.4, 6.4))
    ax.scatter(ayer[idx], hoy[idx], s=6, alpha=0.08, color=AZUL,
               edgecolors="none", zorder=2)
    ax.plot([0, cap], [0, cap], ls="--", lw=1.8, color=LADRILLO, zorder=3,
            label="hoy = ayer")

    ax.set_xlim(0, cap)
    ax.set_ylim(0, cap)
    ax.set_aspect("equal")
    ax.set_xlabel("Precio de una hora el día anterior ($/kWh)")
    ax.set_ylabel("Precio de la misma hora hoy ($/kWh)")
    ax.set_title("Persistencia diaria: precio de hoy frente al de ayer")
    ax.grid(alpha=0.3)
    ax.text(0.04, 0.94, f"correlación = {r:.2f}", transform=ax.transAxes,
            fontsize=11, fontweight="bold", color=AZUL, va="top")
    ax.legend(loc="lower right", fontsize=9)
    fig.tight_layout()

    FIGURAS_DIR.mkdir(parents=True, exist_ok=True)
    ruta = FIGURAS_DIR / "cap2_persistencia_hoy_ayer.png"
    fig.savefig(ruta, dpi=150, bbox_inches="tight", facecolor="white")
    if MEDIA_LATEX.exists():
        fig.savefig(MEDIA_LATEX / "cap2_persistencia_hoy_ayer.png", dpi=150,
                    bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("Generada:", ruta.name, "| r =", round(r, 3), "| cap =", round(cap, 1))
    return ruta


if __name__ == "__main__":
    generar()
