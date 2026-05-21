import pymysql

conn=pymysql.connect(host='localhost', user='root', password='Gourisha@369',database='luminar', port=3306)

cur=conn.cursor()
# sql="create table emp(id int primary key, name varchar(20), salary int)"
# sql="insert into emp values(1,'ajay',10000)"
# sql="insert into emp values(2,'vijay',20000)"
# sql="insert into emp values(3,'sanjay',30000)"
sql='select * from emp'
cur.execute(sql)

# row=cur.fetchall()
# print(row)

# for i in row:
#      print(i)

# for i in row:
#      print(i[0],i[1],i[2])

row=cur.fetchone()
# print(row)



# row=cur.fetchmany(2)
# print(row)
# for i in row:
#     print(i[0],i[1],i[2])

conn.commit()
conn.close()


