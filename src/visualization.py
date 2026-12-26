"""Penyimpanan grafik. Semua grafik proyek disimpan ke results/figures/."""
from .data_preprocessing import ROOT

FIG = ROOT / "results" / "figures"


def simpan_gambar(fig, nama):
    FIG.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG / nama, dpi=150, bbox_inches="tight")
