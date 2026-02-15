import mysql.connector
from mysql.connector import Error

def create_con(hostname, username, userpw, dbname):
    connection = None
    try:
        connection = mysql.connector.connect(
            host=hostname,
            user=username,
            password=userpw,
            database=dbname
        )
        print("connection successful")
    except Error as e:
        print(f'the error {e} occured')
    return connection

conn = create_con('cis2368spring.c18q8q2qegy5.us-east-2.rds.amazonaws.com', 'admin', 'Gocougs123!', 'cis2368spring')
cursor = conn.cursor(dictionary = True)
sql = "Select * from users"
cursor.execute(sql)
rows = cursor.fetchall()
for user in rows:
    print(user)
    print("the user's first name is : " + user["firstname"])