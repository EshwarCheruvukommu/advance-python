# import pymysql
# try:
#     pymysql.connect(
#     user='root',
#     password='Eshwar@123',
#     host='localhost',
#     port=3306
# )
#     print('connected')
# except:
#     print('not')

import pymysql
from db import info
try:
    pymysql.connect(**info)
    print('connected')
except:
    print('not')





