import psycopg

conn = psycopg.connect(user="postgres", password="",port=5432, dbname="")
cursor = conn.cursor()
cursor.execute("SELECT * FROM sales.employees")
results = cursor.fetchall()
for row in results:
    print(row[1])
cursor.close()
conn.close()
