import io
import base64
import matplotlib.pyplot as plt
import pandas as pd

def _fig_to_base64(plt):
    buf = io.BytesIO()
    plt.savefig(buf, format="png", bbox_inches="tight", dpi=160)
    plt.close()
    buf.seek(0)
    return base64.b64encode(buf.read()).decode("utf-8")

def graficar_frecuencia(df: pd.DataFrame, columna: str = "categoria", top_n: int = 10) -> str:
    """Genera un gráfico de barras con las categorías más frecuentes.
    Devuelve una cadena base64 del PNG para insertar en HTML."""
    conteo = df[columna].value_counts().head(top_n)
    plt.figure()
    conteo.plot(kind="bar")
    plt.title(f"Frecuencia de '{columna}' (top {top_n})")
    plt.xlabel(columna)
    plt.ylabel("Frecuencia")
    return _fig_to_base64(plt)

def graficar_tendencia(df: pd.DataFrame, fecha_col: str = "fecha", valor_col: str = "valor", rule: str = "W") -> str:
    """Agrega por periodo (rule=pandas offset alias) y grafica la tendencia del valor.
    Devuelve base64 PNG."""
    tmp = df.copy()
    tmp[fecha_col] = pd.to_datetime(tmp[fecha_col])
    serie = tmp.set_index(fecha_col)[valor_col].resample(rule).sum()
    plt.figure()
    serie.plot(marker="o")
    plt.title(f"Tendencia de '{valor_col}' por periodo ({rule})")
    plt.xlabel("Periodo")
    plt.ylabel(valor_col)
    return _fig_to_base64(plt)
