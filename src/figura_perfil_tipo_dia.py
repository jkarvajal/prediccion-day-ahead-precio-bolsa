# -*- coding: utf-8 -*-
"""
Genera la figura del perfil horario promedio del precio de bolsa segun el tipo
de dia (habil, sabado, domingo, festivo), capitulo 2. Sustenta la afirmacion de
que los dias habiles muestran el perfil mas pronunciado y los domingos y
festivos uno mas bajo y aplanado.

Datos: data/outputs/eda_perfil_horario_por_tipo_dia.csv, el output del Bloque 13
("Perfil horario por tipo de dia") de notebooks/02_eda.ipynb. No se recalcula aqui;
solo se grafica el resultado ya producido por el codigo del EDA.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import pandas as pd

from config import (COLOR_PRIMARIO, COLOR_SECUNDARIO, COLOR_RESALTADO,
                    COLOR_CUATERNARIO, BANDA_PICO)

RAIZ = Path(__file__).resolve().parents[1]
PERFIL_CSV = RAIZ / "data" / "outputs" / "eda_perfil_horario_por_tipo_dia.csv"
FIGURAS_DIR = RAIZ / "reports" / "figures"
MEDIA_LATEX = Path(r"D:\Claude\Paper Latex\workspace\media")

PICO_INI, PICO_FIN = 17.5, 21.5

# Color + estilo de linea + marcador por tipo de dia, para distinguirlos tambien
# sin color (accesibilidad para daltonismo): habil es linea punteada sin marcador
# y domingo usa la misma linea punteada con marcador cuadrado.
ESTILOS = {
    "habil":   ("Hábil",   COLOR_PRIMARIO,    ":",   2.6, ""),
    "sabado":  ("Sábado",  COLOR_SECUNDARIO,  "-",   2.0, "o"),
    "domingo": ("Domingo", COLOR_RESALTADO,   ":",   2.0, "s"),
    "festivo": ("Festivo", COLOR_CUATERNARIO, "-.",  2.0, "o"),
}


def generar() -> Path:
    df = pd.read_csv(PERFIL_CSV)
    perfil = df.pivot(index="tipo_dia", columns="hora", values="precio_promedio")
    horas = list(range(24))

    fig, ax = plt.subplots(figsize=(10, 4.8))
    ax.axvspan(PICO_INI, PICO_FIN, color=BANDA_PICO, alpha=0.15, zorder=0)

    for tipo, (etiqueta, color, estilo, grosor, marcador) in ESTILOS.items():
        if tipo in perfil.index:
            y = [perfil.loc[tipo, h] for h in range(24)]
            ax.plot(horas, y, color=color, lw=grosor, ls=estilo, marker=marcador,
                    ms=4, label=etiqueta, zorder=3)

    ax.set_xticks(range(0, 24, 2))
    ax.set_xlabel("Hora del día")
    ax.set_ylabel("Precio de bolsa ($/kWh)")
    ax.set_title("Perfil horario promedio del precio por tipo de día")
    ax.grid(alpha=0.3)

    handles, labels = ax.get_legend_handles_labels()
    handles.append(mpatches.Patch(color=BANDA_PICO, alpha=0.15))
    labels.append("Franja pico (18 a 21 h)")
    ax.legend(handles, labels, fontsize=8.5, ncol=3, loc="upper left")

    fig.tight_layout()
    FIGURAS_DIR.mkdir(parents=True, exist_ok=True)
    ruta = FIGURAS_DIR / "cap2_perfil_tipo_dia.png"
    fig.savefig(ruta, dpi=150, bbox_inches="tight", facecolor="white")
    if MEDIA_LATEX.exists():
        fig.savefig(MEDIA_LATEX / "cap2_perfil_tipo_dia.png",
                    dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("Generada:", ruta)
    return ruta


if __name__ == "__main__":
    generar()
