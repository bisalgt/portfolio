import MySQLdb

def db():
    conn = MySQLdb.connect(host='localhost',
                            user='bisalgt',
                            password='password',
                            db='flask_db')

    cur = conn.cursor()
    print('inside db', cur.execute('SELECT * from my_user;'))
    return cur, conn