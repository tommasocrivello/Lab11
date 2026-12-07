from database.DB_connect import DBConnect
from model.stazione import Stazione


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def read_all_stazioni():
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor()
            try:
                cursor.execute("SELECT * FROM stazione")
                result = []
                for row in cursor:
                    result.append(Stazione(*row))
                return result
            finally:
                cursor.close()
        finally:
            conn.close()

    @staticmethod
    def read_tratte_by_year(year):
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor()
            try:
                query = """SELECT id_stazione1, id_stazione2
                               FROM tratta
                               WHERE anno <= %s"""
                cursor.execute(query, (year,))
                result = []
                for row in cursor:
                    result.append(row)
                return result
            finally:
                cursor.close()
        finally:
            conn.close()



