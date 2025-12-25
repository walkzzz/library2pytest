import sqlite3
import os
from config.setting import DB_FILE, BASE_DIR
from utils.logger import logger


class SQLiteDB:
    """
    SQLite数据库操作类
    支持上下文管理器，自动关闭连接
    """
    
    def __init__(self, db_file=None):
        """
        初始化数据库连接
        :param db_file: 数据库文件路径
        """
        self.db_file = db_file or os.path.join(BASE_DIR, DB_FILE)
        self.conn = None
        self.cursor = None
        
    def connect(self):
        """
        连接数据库
        """
        try:
            # 确保数据库目录存在
            db_dir = os.path.dirname(self.db_file)
            if not os.path.exists(db_dir):
                os.makedirs(db_dir)
            
            self.conn = sqlite3.connect(self.db_file)
            self.cursor = self.conn.cursor()
            logger.info(f"成功连接到SQLite数据库: {self.db_file}")
        except sqlite3.Error as e:
            logger.error(f"连接SQLite数据库失败: {e}")
            raise
    
    def close(self):
        """
        关闭数据库连接
        """
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()
            logger.info(f"成功关闭SQLite数据库连接: {self.db_file}")
    
    def execute(self, sql, params=None, auto_commit=True):
        """
        执行SQL语句
        :param sql: SQL语句
        :param params: SQL参数
        :param auto_commit: 是否自动提交事务，默认为True
        :return: 执行结果
        """
        try:
            if not self.conn or not self.cursor:
                self.connect()
            
            logger.info(f"执行SQL: {sql}, 参数: {params}")
            if params:
                self.cursor.execute(sql, params)
            else:
                self.cursor.execute(sql)
            
            if auto_commit:
                self.conn.commit()
                logger.info("SQL执行成功")
            return self.cursor
        except sqlite3.Error as e:
            logger.error(f"SQL执行失败: {e}")
            self.conn.rollback()
            raise
    
    def fetch_one(self, sql, params=None):
        """
        查询单条数据
        :param sql: SQL语句
        :param params: SQL参数
        :return: 单条数据
        """
        cursor = self.execute(sql, params)
        return cursor.fetchone()
    
    def fetch_all(self, sql, params=None):
        """
        查询多条数据
        :param sql: SQL语句
        :param params: SQL参数
        :return: 多条数据
        """
        cursor = self.execute(sql, params)
        return cursor.fetchall()
    
    def fetch_many(self, sql, size, params=None):
        """
        查询指定数量的数据
        :param sql: SQL语句
        :param size: 数量
        :param params: SQL参数
        :return: 指定数量的数据
        """
        cursor = self.execute(sql, params)
        return cursor.fetchmany(size)
    
    def insert(self, table, data):
        """
        插入数据
        :param table: 表名
        :param data: 插入数据，字典格式
        :return: 插入的ID
        """
        keys = ','.join(data.keys())
        values = ','.join(['?' for _ in data.values()])
        sql = f"INSERT INTO {table} ({keys}) VALUES ({values})"
        cursor = self.execute(sql, tuple(data.values()))
        return cursor.lastrowid
    
    def update(self, table, data, condition):
        """
        更新数据
        :param table: 表名
        :param data: 更新数据，字典格式
        :param condition: 条件，字典格式
        :return: 受影响的行数
        """
        set_clause = ','.join([f"{key}=?" for key in data.keys()])
        where_clause = ' AND '.join([f"{key}=?" for key in condition.keys()])
        sql = f"UPDATE {table} SET {set_clause} WHERE {where_clause}"
        
        params = tuple(data.values()) + tuple(condition.values())
        cursor = self.execute(sql, params)
        return cursor.rowcount
    
    def delete(self, table, condition):
        """
        删除数据
        :param table: 表名
        :param condition: 条件，字典格式
        :return: 受影响的行数
        """
        where_clause = ' AND '.join([f"{key}=?" for key in condition.keys()])
        sql = f"DELETE FROM {table} WHERE {where_clause}"
        
        cursor = self.execute(sql, tuple(condition.values()))
        return cursor.rowcount
    
    def create_table(self, table, columns):
        """
        创建表
        :param table: 表名
        :param columns: 列定义，字典格式，键为列名，值为列类型
        """
        columns_def = ','.join([f"{key} {value}" for key, value in columns.items()])
        sql = f"CREATE TABLE IF NOT EXISTS {table} ({columns_def})"
        self.execute(sql)
    
    def __enter__(self):
        """
        上下文管理器进入方法
        """
        self.connect()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """
        上下文管理器退出方法
        """
        self.close()


# 创建默认数据库实例
db = SQLiteDB()
