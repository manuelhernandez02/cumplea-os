import mariadb
import os
from dotenv import load_dotenv
from datetime import date

load_dotenv()


def obtener_conexion():

    try:
        conexion = mariadb.connect(
            host=os.getenv("DB_HOST"),
            port=int(os.getenv("DB_PORT")),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASS"),
            database=os.getenv("DB_NAME")
        )

        return conexion

    except mariadb.Error as e:
        print(f"Error conectando a MariaDB: {e}")
        return None


def obtener_cumpleaneros():

    conexion = obtener_conexion()

    if conexion is None:
        return []

    try:
        cursor = conexion.cursor()

        hoy = date.today()

        query = """
            SELECT nombre, correo
            FROM profesor
            WHERE DAY(cumple) = ?
            AND MONTH(cumple) = ?
        """

        cursor.execute(query, (hoy.day, hoy.month))

        resultados = cursor.fetchall()

        return resultados

    except mariadb.Error as e:
        print(f"Error consultando BD: {e}")
        return []

    finally:
        conexion.close()
