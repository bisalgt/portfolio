import MySQLdb
from flask import g

from portfolio_proj import app


def get_db():
    conn = MySQLdb.connect(host='localhost',
                            user='bisalgt',
                            password='password',
                            db='flask_db')    
    
    cur = conn.cursor()
    return cur, conn

def close_db(conn=False):
    if conn:
        conn.close()



