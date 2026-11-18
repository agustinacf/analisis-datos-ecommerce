import pandas as pd

import os
from dotenv import load_dotenv
from sqlalchemy import create_engine

###
# LECTURA DE ARCHIVOS
ruta = "dataset/dataset-sin-limpiar/"

customers = pd.read_csv(ruta + "olist_customers_dataset.csv")
geolocation = pd.read_csv(ruta + "olist_geolocation_dataset.csv")
order_items = pd.read_csv(ruta + "olist_order_items_dataset.csv")
order_payments = pd.read_csv(ruta + "olist_order_payments_dataset.csv")
order_reviews = pd.read_csv(ruta + "olist_order_reviews_dataset.csv")
orders = pd.read_csv(ruta + "olist_orders_dataset.csv")
products = pd.read_csv(ruta + "olist_products_dataset.csv")
sellers = pd.read_csv(ruta + "olist_sellers_dataset.csv")
category_name_translation = pd.read_csv(ruta + "product_category_name_translation.csv")


###
# LIMPIEZA DE TABLA CUSTOMERS

# pasaje de columnas a string
cus_columnas_a_transformar = [
    "customer_id",
    "customer_unique_id",
    "customer_city",
    "customer_state"
]

customers[cus_columnas_a_transformar] = customers[cus_columnas_a_transformar].astype("string")


###
# LIMPIEZA DE TABLA GEOLOCATION

# eliminación de registros duplicados
geolocation = geolocation.drop_duplicates()


# pasaje de columnas a string
geo_columnas_a_transformar = [
    "geolocation_city",
    "geolocation_state"
]

geolocation[geo_columnas_a_transformar] = geolocation[geo_columnas_a_transformar].astype("string")


###
# LIMPIEZA DE TABLA ORDER_ITEMS

# pasaje de columnas a string
oi_columnas_a_transformar = [
    "order_id",
    "product_id",
    "seller_id"
]

order_items[oi_columnas_a_transformar] = order_items[oi_columnas_a_transformar].astype("string")

# pasaje de columnas a datetime

order_items["shipping_limit_date"] = order_items["shipping_limit_date"].apply(pd.to_datetime)


###
# LIMPIEZA DE TABLA ORDER_PAYMENTS
op_columnas_a_transformar = [
    "order_id",
    "payment_type"
]

order_payments[op_columnas_a_transformar] = order_payments[op_columnas_a_transformar].astype("string")


###
# LIMPIEZA DE TABLA ORDER_REVIEWS

# pasaje de columnas a string
or_columnas_a_string = [
    "review_id",
    "order_id",
    "review_comment_title",
    "review_comment_message"
]

order_reviews[or_columnas_a_string] = order_reviews[or_columnas_a_string].astype("string")


# pasaje de columnas a datetime
or_columnas_a_datetime = [
    "review_creation_date",
    "review_answer_timestamp"
]

order_reviews[or_columnas_a_datetime] = order_reviews[or_columnas_a_datetime].apply(pd.to_datetime)


###
# LIMPIEZA DE TABLA ORDERS

# pasaje de columnas a string
o_columnas_a_string = [
    "order_id",
    "customer_id"
]

orders[o_columnas_a_string] = orders[o_columnas_a_string].astype("string")


# pasaje de columnas a datetime
o_columnas_a_datetime = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

orders[o_columnas_a_datetime] = orders[o_columnas_a_datetime].apply(pd.to_datetime)


# pasaje de columnas a categorical
estados = [
    "delivered",
    "invoiced",
    "shipped",
    "processing",
    "unavailable",
    "canceled",
    "created",
    "approved"
]

orders["order_status"] = pd.Categorical(
    orders["order_status"],
    categories = estados
)


# eliminación de registros donde el pago se hizo luego de que el paquete le haya llegado al transportista
condicion = (
    orders["order_purchase_timestamp"] > orders["order_delivered_carrier_date"]
)

orders = orders[~condicion]


# eliminación de registros donde el pago fue aprobado luego de que el pedido le haya llegado al transportista
condicion = (
    orders["order_approved_at"] > orders["order_delivered_carrier_date"]
)

orders = orders[~condicion]


# eliminación de registros donde el pago se aprobó luego de que le haya llegado el pedido al cliente
condicion = (
    orders["order_approved_at"] > orders["order_delivered_customer_date"]
)

orders = orders[~condicion]


# eliminación de registros donde el paquete le llegó al cliente antes de que fuese entregado al transportista
condicion = (
    orders["order_delivered_carrier_date"] > orders["order_delivered_customer_date"]
)

orders = orders[~condicion]


# eliminacion de registros donde la orden tiene estado "delivered" pero el pago no fue aprobado
condicion = (
    (orders["order_status"] == "delivered") & (orders["order_approved_at"].isnull())
)

orders = orders[~condicion]


# eliminación de registros donde la orden con estado "delivered" nunca llegó al transportista
condicion = (
    (orders["order_status"] == "delivered") & (orders["order_delivered_carrier_date"].isnull())
)

orders = orders[~condicion]


# eliminación de registros donde la orden tiene estado "delivered" pero nunca le llegó al cliente
condicion = (
    (orders["order_status"] == "delivered") & (orders["order_delivered_customer_date"].isnull())
)

orders = orders[~condicion]


###
# LIMPIEZA DE LA TABLA PRODUCTS

# corrección de error ortográfico en nombre de columna
products = products.rename(columns = {"product_name_lenght" : "product_name_length", "product_description_lenght" : "product_description_length"})


# pasaje de columnas a string
pro_columnas_a_string = [
    "product_id",
    "product_category_name"
]

products[pro_columnas_a_string] = products[pro_columnas_a_string].astype("string")


# eliminación de registro con todos sus campos nulos
indice_registro_a_borrar = products[products["product_id"] == "5eb564652db742ff8f28759cd8d2652a"].index

products = products.drop(indice_registro_a_borrar)


# eliminación de registros con únicamente campos product_category_name, product_name_length, product_description_lenght y product_photos_qty nulos 
products = products.dropna(subset = ["product_name_length"])


###
# EXPORTACION DEL DATASET LIMPIO
ruta = "dataset/dataset-limpio/"

customers.to_csv(ruta + "olist_customers_dataset.csv", index=False)
geolocation.to_csv(ruta + "olist_geolocation_dataset.csv", index=False)
order_items.to_csv(ruta + "olist_order_items_dataset.csv", index=False)
order_payments.to_csv(ruta + "olist_order_payments_dataset.csv", index=False)
order_reviews.to_csv(ruta + "olist_order_reviews_dataset.csv", index=False)
orders.to_csv(ruta + "olist_orders_dataset.csv", index=False)
products.to_csv(ruta + "olist_products_dataset.csv", index=False)
sellers.to_csv(ruta + "olist_sellers_dataset.csv", index=False)
category_name_translation.to_csv(ruta + "product_category_name_translation.csv", index=False)


print("Todas las tablas fueron limpiadas y actualizadas")


###
# PASAJE A POSTGRESQL
load_dotenv()

usuario = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")
host = os.getenv("DB_HOST")
puerto = os.getenv("DB_PORT")
base_de_datos = os.getenv("DB_NAME")

engine = create_engine(f"postgresql://{usuario}:{password}@{host}:{puerto}/{base_de_datos}")

tablas = {
    "customers": customers,
    "geolocation": geolocation,
    "order_items": order_items,
    "order_payments": order_payments,
    "order_reviews": order_reviews,
    "orders": orders,
    "products": products,
    "sellers": sellers,
    "category_name_translation": category_name_translation
}

for nombre_tabla, df in tablas.items():
    print(f"Subiendo {nombre_tabla}...")
    df.to_sql(
        nombre_tabla,
        engine,
        if_exists="replace",
        index=False,
        chunksize=10000
    )


print("Pasado con exito a PostgreSQL")