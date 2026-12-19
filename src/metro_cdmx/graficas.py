"""Estilo común de las gráficas del proyecto."""
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt

# Paleta categórica en orden fijo (no reordenar: el orden está validado para
# daltonismo). Para una sola serie se usa siempre el primer color.
SERIES = ["#257de0", "#f47230", "#00b894", "#f2a600",
          "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]

TINTA = "#191919"          # texto principal
TINTA_SECUNDARIA = "#666666"  # ejes, leyendas, notas
REJILLA = "#e7e7e7"
EJE = "#c2c2c2"
SOMBRA = "#dcdcdc"         # periodos destacados (cierres)


def aplicar_estilo():
    """Configura matplotlib con un estilo sobrio: rejilla tenue y ejes discretos."""
    mpl.rcParams.update({
        "figure.dpi": 110,
        "savefig.dpi": 150,
        "savefig.bbox": "tight",
        "font.family": "sans-serif",
        "font.size": 10,
        "text.color": TINTA,
        "axes.labelcolor": TINTA_SECUNDARIA,
        "axes.edgecolor": EJE,
        "axes.titlesize": 12,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "axes.axisbelow": True,
        "grid.color": REJILLA,
        "grid.linewidth": 0.8,
        "xtick.color": TINTA_SECUNDARIA,
        "ytick.color": TINTA_SECUNDARIA,
        "legend.frameon": False,
        "lines.linewidth": 2,
        "axes.prop_cycle": mpl.cycler(color=SERIES),
    })


def miles(x, _pos=None):
    """Formato de eje en miles o millones: 1.2 M, 350 mil."""
    if abs(x) >= 1e6:
        return f"{x / 1e6:.1f} M"
    if abs(x) >= 1e5:
        return f"{x / 1e3:.0f} mil"
    if abs(x) >= 1e3:
        return f"{x / 1e3:.1f}".rstrip("0").rstrip(".") + " mil"
    return f"{x:.0f}"


def guardar(fig, nombre, carpeta="../reports/figures"):
    """Guarda la figura como PNG en la carpeta de figuras del proyecto."""
    ruta = Path(carpeta)
    ruta.mkdir(parents=True, exist_ok=True)
    fig.savefig(ruta / f"{nombre}.png")
    return ruta / f"{nombre}.png"
