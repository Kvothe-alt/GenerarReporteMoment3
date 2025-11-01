# Reporte de Análisis (Python + Matplotlib + HTML)

Este proyecto genera un **reporte HTML autocontenido** con gráficos y una tabla interactiva.

## Estructura
```
proyecto_reporte/
├─ data/
│  └─ ejemplo_datos_limpios.csv
├─ assets/
│  └─ estilos.css
└─ src/
   ├─ visualizacion.py
   └─ generar_reporte.py
```

## Requisitos
- Python 3.9+
- pandas, matplotlib

Instala dependencias:
```bash
pip install pandas matplotlib
```

## Cómo ejecutar
Ejemplo usando el dataset de ejemplo:
```bash
cd src
python generar_reporte.py --csv ../data/ejemplo_datos_limpios.csv --out ../reporte.html --css ../assets/estilos.css
```

El archivo `reporte.html` quedará en la raíz del proyecto. Ábrelo en tu navegador.

## Módulo de visualización
- `graficar_frecuencia(df, columna='categoria', top_n=10)`: gráfico de barras de categorías más frecuentes.
- `graficar_tendencia(df, fecha_col='fecha', valor_col='valor', rule='W')`: tendencia semanal/mensual/etc.

## Mejora del Reporte
- Hoja de estilo en `assets/estilos.css`.
- Soporte para **DataTables** vía CDN (ordenar, buscar, paginar). Si no hay internet, se activa un buscador básico local.

## Git Flow sugerido
1. Crea rama: `git checkout -b feature/reporte-visual`
2. Desarrolla y commitea los cambios (src, assets, README, etc.).
3. Sube la rama: `git push origin feature/reporte-visual`
4. Crea un Pull Request hacia `develop`.
5. Tras revisión, **merge** a `develop`.

## Resultados / Análisis Visual (ejemplo)
- La categoría 'A' aparece más frecuentemente.
- La suma de `valor` muestra una tendencia creciente con picos semanales.

> Adapta esta sección con hallazgos reales de tu dataset.
