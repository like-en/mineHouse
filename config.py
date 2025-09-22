from flask_sqlalchemy import SQLAlchemy  #Flask 的 SQLAlchemy 扩展，用于简化数据库操作（ORM）。
# Python 的 MySQL 客户端库，用于连接 MySQL 数据库
import pymysql
import os
from dotenv import load_dotenv
# pymysql 模拟MysqlDb 行为
pymysql.install_as_MySQLdb()

db = SQLAlchemy()

load_dotenv()

class Config:
    DEBUG = False
    SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{os.getenv('DB_USER', 'root')}:{os.getenv('DB_PASS', 'ewfrwerewrew3.E')}@127.0.0.1/house"
    SQLALCHEMY_TRACK_MODIFICATIONS = True

    # 设置连接池相关参数
    SQLALCHEMY_POOL_SIZE = 10
    SQLALCHEMY_POOL_TIMEOUT = 30
    SQLALCHEMY_POOL_RECYCLE = 3600  # 1 小时后强制重连