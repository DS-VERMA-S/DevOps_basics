from flask import Flask
import pymysql

app = Flask(__name__)


# def get_db_connection():
#     connection = pymysql.connect(
#         host='db',  # Docker service name for MySQL
#         user='user',
#         password='password',
#         database='mydb'
#     )
#     return connection

@app.route('/')
def home():
    return "Welcome to the Flask App connected to MySQL Database!"

@app.route('/insert_data')
def insert_data():

    connection = pymysql.connect(
        host='mysql_container',
        user='root',
        password='demopassword',
        database='demodb'
    )

    # create a cursor object'
    cursor = connection.cursor()

    # inset day
    insert_query = "INSERT INTO users (CITY, TEMPERATURE) VALUES (%s, %s)"
    data = ("New York", "25C")

    cursor.execute(insert_query, data)
    connection.commit()
    cursor.close()
    connection.close()

    return "Data inserted successfully!"


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)