import matplotlib.pyplot as plt
import pandas as pd
from scipy.stats import linregress


def draw_plot():
    # Leer datos desde el archivo
    df = pd.read_csv("epa-sea-level.csv")

    # Crear diagrama de dispersión
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.scatter(df["Year"], df["CSIRO Adjusted Sea Level"])

    # Primera línea de mejor encaje (1880 hasta 2050)
    res_all = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    x_all = pd.Series(range(1880, 2051))
    y_all = res_all.intercept + res_all.slope * x_all
    ax.plot(x_all, y_all, "r", label="Fit: 1880-2050")

    # Segunda línea de mejor encaje (desde el año 2000 hasta 2050)
    df_2000 = df[df["Year"] >= 2000]
    res_2000 = linregress(df_2000["Year"], df_2000["CSIRO Adjusted Sea Level"])
    x_2000 = pd.Series(range(2000, 2051))
    y_2000 = res_2000.intercept + res_2000.slope * x_2000
    ax.plot(x_2000, y_2000, "g", label="Fit: 2000-2050")

    # Etiquetas y título
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.set_title("Rise in Sea Level")

    # Guardar y devolver la figura
    plt.savefig("sea_level_plot.png")
    return plt.gca()