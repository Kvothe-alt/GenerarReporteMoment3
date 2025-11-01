import argparse
import os
from pathlib import Path
import pandas as pd
from visualizacion import graficar_frecuencia, graficar_tendencia

# Base del proyecto (carpeta padre de /src)
BASE_DIR = Path(__file__).resolve().parent
ROOT_DIR = BASE_DIR.parent

# Rutas por defecto (coinciden con el ZIP que te pasé)
DEFAULT_CSV = str(ROOT_DIR / "data" / "ejemplo_datos_limpios.csv")
DEFAULT_OUT = str(ROOT_DIR / "reporte.html")
DEFAULT_CSS = str(ROOT_DIR / "assets" / "estilos.css")

HTML_TEMPLATE = """<!doctype html>
<html lang='es'>
<head>
<meta charset='utf-8'/>
<meta name='viewport' content='width=device-width, initial-scale=1'/>
<title>Reporte de Análisis</title>
<link rel='stylesheet' href='{css_path}'/>
<!-- DataTables (opcional) -->
<link rel="stylesheet" href="https://cdn.datatables.net/2.1.8/css/dataTables.dataTables.min.css">
<script src="https://code.jquery.com/jquery-3.7.1.min.js"></script>
<script src="https://cdn.datatables.net/2.1.8/js/dataTables.min.js"></script>
</head>
<body>
  <div class="container">
    <div class="card">
      <h1>Reporte de Análisis</h1>
      <p class="caption">Generado el {fecha} a partir de <strong>{csv_name}</strong>.</p>
    </div>
    <div class="card">
      <h2>Gráfico 1 — Frecuencia de categorías</h2>
      <img src="data:image/png;base64,{img_frec}" alt="Gráfico de frecuencia"/>
    </div>
    <div class="card">
      <h2>Gráfico 2 — Tendencia temporal</h2>
      <img src="data:image/png;base64,{img_trend}" alt="Gráfico de tendencia"/>
    </div>
    <div class="card">
      <h2>Tabla de datos (agregación por categoría)</h2>
      <div class="search"><input type="text" id="busqueda" placeholder="Buscar..."></div>
      {tabla_html}
      <p class="caption">* Usa el buscador o haz clic en los encabezados para ordenar (si DataTables está disponible).</p>
    </div>
    <div class="footer">© {anio} Equipo de Análisis</div>
  </div>
<script>
  const tbl = document.querySelector('table');
  if (window.jQuery && window.DataTable) {{
    new DataTable(tbl, {{ paging: true, searching: true, info: true, pageLength: 10 }});
    document.getElementById('busqueda').style.display='none';
  }} else {{
    const input = document.getElementById('busqueda');
    input.addEventListener('input', (e) => {{
      const term = e.target.value.toLowerCase();
      tbl.querySelectorAll('tbody tr').forEach(tr => {{
        tr.style.display = tr.textContent.toLowerCase().includes(term) ? '' : 'none';
      }});
    }});
  }}
</script>
</body>
</html>"""

def preparar_tabla(df: pd.DataFrame, cat_col: str = "categoria", val_col: str = "valor") -> str:
    tabla = (
        df.groupby(cat_col, dropna=False)[val_col]
          .agg(conteo='count', suma='sum', promedio='mean')
          .reset_index()
          .sort_values('conteo', ascending=False)
    )
    return (
        tabla
        .round({'suma': 2, 'promedio': 2})
        .to_html(index=False, classes='display', table_id='tabla', border=0)
    )

def main():
    parser = argparse.ArgumentParser(description="Genera reporte HTML autocontenido.")
    parser.add_argument(
        '--csv',
        default=DEFAULT_CSV,
        help=f'Ruta al CSV limpio (por defecto: {DEFAULT_CSV})'
    )
    parser.add_argument(
        '--out',
        default=DEFAULT_OUT,
        help=f'Ruta del HTML de salida (por defecto: {DEFAULT_OUT})'
    )
    parser.add_argument(
        '--css',
        default=DEFAULT_CSS,
        help=f'Ruta al CSS (por defecto: {DEFAULT_CSS})'
    )
    args = parser.parse_args()

    # Leer CSV
    df = pd.read_csv(args.csv)

    # Validaciones mínimas
    necesarios = {'fecha', 'categoria', 'valor'}
    faltantes = necesarios - set(df.columns)
    if faltantes:
        raise SystemExit(f"Faltan columnas requeridas: {faltantes}")

    # Gráficos (devuelven PNG en base64)
    img_frec = graficar_frecuencia(df, columna='categoria', top_n=10)
    img_trend = graficar_tendencia(df, fecha_col='fecha', valor_col='valor', rule='W')

    # Tabla HTML
    tabla_html = preparar_tabla(df, 'categoria', 'valor')

    # HTML final
    html = HTML_TEMPLATE.format(
        css_path=args.css,
        fecha=pd.Timestamp.now().strftime('%Y-%m-%d %H:%M'),
        csv_name=Path(args.csv).name,
        img_frec=img_frec,
        img_trend=img_trend,
        tabla_html=tabla_html,
        anio=pd.Timestamp.now().year
    )

    # Guardar salida
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"Reporte generado: {out_path}")

if __name__ == '__main__':
    main()

