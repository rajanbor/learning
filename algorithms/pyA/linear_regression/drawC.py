import importlib
import subprocess
import sys

# 1. Automatyczne sprawdzanie i instalacja zależności
def _ensure_packages(packages: list[str]) -> None:
    for pkg in packages:
        try:
            importlib.import_module(pkg)
        except ImportError:
            print(f"Pakiet '{pkg}' nie jest zainstalowany. Trwa instalacja...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", pkg])

_ensure_packages(["seaborn", "matplotlib", "pandas"])

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


# 2. Uniwersalna funkcja do wizualizacji
def plot_data(
    data: pd.DataFrame | dict,
    plot_type: str = "lineplot",
    title: str | None = None,
    xlabel: str | None = None,
    ylabel: str | None = None,
    figsize: tuple[int, int] = (10, 6),
    theme: str = "whitegrid",
    palette: str = "deep",
    save_path: str | None = None,
    **kwargs
) -> plt.Axes:
    """
    Uniwersalny wrapper na funkcje Seaborn.
    
    :param data: DataFrame lub słownik z danymi.
    :param plot_type: Dowolna nazwa funkcji z modułu seaborn (np. 'scatterplot', 'barplot', 'histplot', 'boxplot').
    :param title: Tytuł wykresu.
    :param xlabel: Etykieta osi X.
    :param ylabel: Etykieta osi Y.
    :param figsize: Wymiary okna wykresu w calach (szerokość, wysokość).
    :param theme: Styl seaborn (np. 'whitegrid', 'darkgrid', 'ticks').
    :param palette: Paleta kolorów (np. 'deep', 'muted', 'crest', 'viridis').
    :param save_path: Opcjonalna ścieżka zapisu pliku (np. 'wykres.png').
    :param kwargs: Dodatkowe parametry przekazywane bezpośrednio do funkcji Seaborn (np. x, y, hue).
    """
    # Sprawdzenie czy podany typ wykresu istnieje w seaborn
    plot_func = getattr(sns, plot_type, None)
    if plot_func is None or not callable(plot_func):
        available = [fn for fn in dir(sns) if fn.endswith("plot")]
        raise ValueError(
            f"Nieobsługiwany typ wykresu: '{plot_type}'. Dostępne m.in.: {', '.join(available[:8])}..."
        )

    # Konwersja na DataFrame, jeśli podano dict
    if not isinstance(data, pd.DataFrame):
        data = pd.DataFrame(data)

    # Konfiguracja stylu
    sns.set_theme(style=theme)
    fig, ax = plt.subplots(figsize=figsize)

    # Wywołanie funkcji z przekazaniem parametrów
    plot_func(data=data, ax=ax, palette=palette, **kwargs)

    # Tytuły i osie
    if title:
        ax.set_title(title, fontsize=14, pad=12, fontweight="bold")
    if xlabel:
        ax.set_xlabel(xlabel, fontsize=11)
    if ylabel:
        ax.set_ylabel(ylabel, fontsize=11)

    plt.tight_layout()

    # Zapis lub prezentacja
    if save_path:
        plt.savefig(save_path, dpi=300)
        print(f"Wykres zapisano do: {save_path}")
    
    plt.show()
    return ax


# ==========================================
# Przykłady wywołania
# ==========================================
# if __name__ == "__main__":
#     # Przykładowe dane
#     df_sprzedaz = pd.DataFrame({
#         "Miesiac": ["Sty", "Lut", "Mar", "Kwi", "Maj", "Cze"] * 2,
#         "Wartosc": [12, 19, 14, 25, 22, 30, 8, 15, 11, 20, 18, 24],
#         "Dzial": ["IT"] * 6 + ["Marketing"] * 6
#     })

#     # Przykład 1: Wykres słupkowy z grupowaniem (hue)
#     plot_data(
#         data=df_sprzedaz,
#         plot_type="barplot",
#         x="Miesiac",
#         y="Wartosc",
#         hue="Dzial",
#         title="Sprzedaż w podziale na działy",
#         xlabel="Miesiące",
#         ylabel="Wynik (tys. zł)",
#         palette="viridis"
#     )

#     # Przykład 2: Wykres punktowy (scatterplot)
#     df_pomiary = {
#         "Wiek": [22, 25, 29, 35, 42, 48, 55, 60],
#         "Wynik": [58, 62, 70, 71, 80, 78, 85, 90]
#     }

#     plot_data(
#         data=df_pomiary,
#         plot_type="scatterplot",
#         x="Wiek",
#         y="Wynik",
#         title="Korelacja wieku i wyniku",
#         s=100  # parametr przekazywany bezpośrednio do plt/sns (wielkość punktu)
#     )