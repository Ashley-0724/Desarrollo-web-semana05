import psycopg2


def obtener_conexion():

    return psycopg2.connect(
        host="localhost",
        user="postgres",
        password="nefi123",
        database="ferreteria_postgres",
        port="5432"
    )