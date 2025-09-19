import mysql.connector
import pandas as a

def conexao(query):
    conn = mysql.connector.connect(

        host = '127.0.0.1',
        port = '3306',
        user = 'root',
        password = 'Senai@134',
        db = 'db_carro'
    )

    dataframe = a.read_sql(query, conn)

    conn.close()
    return dataframe