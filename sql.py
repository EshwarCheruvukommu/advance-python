import pymysql
try:
    conn=pymysql.connect(
        user='root',
        password='Eshwar@123',
        host='localhost',
        port=3306
    )
    print("connection successful")
except:
    print("unable to connect")

cursor=conn.cursor()

# def create_database():
#     try:
#         query="create database if not exists medchal"
#         cursor.execute(query)
#         print('database created successfully')
#     except: 
#         print('something went wrong')
# create_database()

cursor.execute('use medchal')

# createtable="""create table members(id int auto_increment primary key,name varchar(100)
#               ,gender varchar(100),dob date,address varchar(100),country varchar(100))"""
# cursor.execute(createtable)

##insert single record
# def insertdata(data):
#     try:
#         insertrecord="""insert into members(name,gender,dob,address,country) 
#                                     values(%s,%s,%s,%s,%s)"""
#         cursor.executemany(insertrecord,data)
#         print('data inserted successfully')
#     except:
#         print('something went wrong')
# insertdata(('salt','male','1983-02-25','london','england'))
# insertdata(('patidar','male','1986-10-11','mp','india'))


##insert many record
# def insertmanydata(data):
#     try:
#         insertrecord="""insert into members(name,gender,dob,address,country) 
#                                     values(%s,%s,%s,%s,%s)"""
#         cursor.executemany(insertrecord,data)
#         print('data inserted successfully')
#     except:
#         print('something went wrong')
# insertmanydata([('hazelwood','male','1989-10-10','adelaide','australia'),('abd','male','1980=12=23','dublin','southafrica')])

# def getdata():
#     try:
#         query="select * from members"
#         cursor.execute(query)
#         a=cursor.fetchall()
#         # print(a)
#         for i in a:
#             print(i)
#     except:
#         print('wrong')
# getdata()

# def getdatabycountry(data):
#     try:
#         query="select * from members where country=%s"
#         cursor.execute(query,(data,))
#         a=cursor.fetchall()
#         for i in a: 
#             print(i)
#     except:
#         print('wrong')
# getdatabycountry('india')

# def getdata(data):
#     try:
#         get="select * from members where name=%s"
#         cursor.execute(get,(data,))
#         a=cursor.fetchall()
#         for i in a:
#             print(i)
#     except:
#           print('wrong')
# getdata('virat')


# try:
#     get=("select * from members limit 3")
#     cursor.execute(get)
#     a=cursor.fetchall()
#     for i in a:
#         print(i)
# except:
#         print('wrong')

# def getcountry(data):
#     try:
#         country="select * from members where country=%s"
#         cursor.execute(country,(data,))
#         a=cursor.fetchall()
#         for i in a:
#             print(i)
#     except:
#         print('something wrong')
# getcountry('india')

# def getcountry():
#     try:
#         data="select name,country from members order by country asc"
#         cursor.execute(data)
#         a=cursor.fetchall()
#         for i in a:
#             print(i)
#     except:
#         print('something wrong')
# getcountry()


def getcountry(data):
    try:
        update="update members set name=%s where country=%s"
        cursor.execute(update,(data,))
        a=cursor.fetchall()
        for i in a:
            print(i)
    except:
        print('something wrong')
getcountry('marnus labuschagne','australia')


# update="update members set name=%s where country=%s"
# cursor.execute(update,('steve smith','australia'))

# update_query="update members set name=%s where country=%s"
# cursor.execute(update_query,('markram','south africa'))


# def getdata():
#     try:
#         query="select * from members"
#         cursor.execute(query)
#         a=cursor.fetchall()
#         for i in a:
#             print(i)
#     except:
#         print('wrong')
# getdata()




conn.commit()
cursor.close()
conn.close()