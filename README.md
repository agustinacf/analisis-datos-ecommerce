# Análisis de Datos de E-Commerce (Olist)

![Python](https://img.shields.io/badge/Python-3670A0?style=flat&logo=python&logoColor=ffdd54)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=flat&logo=jupyter&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4479A1?style=flat&logo=postgresql&logoColor=white)

Análisis a partir del [dataset público de Olist en Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce). El objetivo es explorar, limpiar y transformar datos de comercio electrónico, integrarlos en una base de datos relacional y realizar análisis mediante Python, Pandas y PostgreSQL.

---

## Modelo de Datos

El conjunto de datos está compuesto por múltiples tablas relacionales vinculadas mediante claves de pedidos, clientes, productos y vendedores:

<p align="center">
  <img src="img/base-datos-relacional.png" alt="Esquema de base de datos relacional Olist" width="700">
</p>

---

## Proceso de Análisis

### Exploración, limpieza y carga de datos (Python, Pandas y PostgreSQL)
Se realizó una exploración de los datos para comprender la estructura de las tablas, identificar inconsistencias y detectar posibles problemas de calidad.
Este proceso se desarrolló en dos notebooks y un script de Python:
- [Exploración individual de tablas](notebook/exploracion-individual-tablas.ipynb): análisis de cada tabla por separado para conocer sus características, tipos de datos, valores faltantes y posibles inconsistencias.
- [Exploración de relaciones entre tablas](notebook/exploracion-relacion-tablas.ipynb): análisis de las relaciones entre las distintas tablas y de la estructura relacional del dataset.
- [Script de limpieza y carga](python/limpieza-datos.py): depuración de los datos y carga de las tablas procesadas en PostgreSQL.

### Consultas y modelado (SQL)
- Estructuración de las tablas limpias en un esquema relacional.
- (EN PROCESO) Desarrollo de consultas con `JOIN`, agregaciones y subconsultas para calcular métricas de facturación, ticket promedio, recurrencia de clientes y demoras logísticas.

### Visualización de datos (Python)
- [Notebook de visualización](notebook/visualizacion-datos.ipynb): generación de gráficos a partir de los datos limpios para analizar el comportamiento de ventas, pedidos y categorías.

---

## Estructura del Repositorio

```text
analisis-datos-ecommerce/
├── dataset/
│   ├── dataset-limpio/          # tablas procesadas listas para análisis y carga (9 CSV)
│   └── dataset-sin-limpiar/     # archivos originales de Olist (9 CSV)
├── img/
│   └── base-datos-relacional.png
├── notebook/
│   ├── exploracion-individual-tablas.ipynb
│   ├── exploracion-relacion-tablas.ipynb
│   └── visualizacion-datos.ipynb
├── python/
│   └── limpieza-datos.py        # script de limpieza y carga a PostgreSQL
├── .env.ejemplo                 # plantilla de variables de entorno para la base de datos
├── .gitignore
└── README.md
```
