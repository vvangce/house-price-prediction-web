import pymysql
import os

def query(sql: str,*args):
    # 打开数据库连接
    db = pymysql.connect(host='mysql',
                         user='house',
                         password=os.getenv('MYSQL_PASSWORD', ''),
                         database='house',
                         port=3306,
                         charset="utf8")

    # 使用cursor()方法获取操作游标
    cursor = db.cursor()
    # 执行SQL语句
    cursor.execute(sql,*args)
    # 获取所有记录列表
    results = cursor.fetchone()

    # 关闭数据库连接
    db.close()
    return results

