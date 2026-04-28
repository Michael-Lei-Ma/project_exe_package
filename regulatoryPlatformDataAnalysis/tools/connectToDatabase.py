
import pymysql
import threading
import os
import yaml
from pymysql.cursors import DictCursor
from pymysql.err import OperationalError
from regulatoryPlatformDataAnalysis.tools.fileOperation import get_config_yaml_param

'''
    : 获取Doris 数据库连接，代码执行完后，自动执行数据库关闭操作
'''
class MySQLDB:
    """
    自动管理数据库连接的 MySQL 操作类
    支持上下文管理器（with），也支持单次自动连接/断开
    """
    _instance = None          # 单例实例
    _lock = threading.Lock()  # 线程锁，保证单例安全
    def __new__(cls, *args, **kwargs):
        """
        单例模式：全局只保留一个数据库配置对象
        （注意：这里只保存配置，不保存连接状态）
        """
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance

    # def __init__(self, host, user, password,database,
    #              port=3306, charset='utf8mb4', autocommit=False, **kwargs):
    def __init__(self,prjectPlatfrom:str,getInfo:str,
                 charset='utf8mb4', autocommit=False, **kwargs):
        """
        初始化数据库连接参数，不实际连接
        """
        self.prjectPlatfrom = prjectPlatfrom
        self.getInfo = getInfo
        doris_data = get_config_yaml_param(self.prjectPlatfrom, self.getInfo)
        # print(doris_data)
        host = doris_data.get('host', None)
        port = doris_data.get('port', None)
        database = doris_data.get('database', None)
        user = doris_data.get('user', None)
        password = doris_data.get('password', None)

        # 防止 __init__ 被重复执行（单例模式下）
        if hasattr(self, '_initialized'):
            return
        self._initialized = True

        self.config = {
            'host': host,
            'port': port,
            'user': user,
            'password': password,
            'database': database,
            'charset': charset,
            'autocommit': autocommit,
            'cursorclass': DictCursor,   # 返回字典格式结果
            **kwargs
        }
        self.connection = None
        self.cursor = None

    # ---------- 连接管理核心方法 ----------
    def _connect(self):
        """建立数据库连接（内部调用）"""
        if self.connection is None or not self._is_connected():
            try:
                self.connection = pymysql.connect(**self.config)
                self.cursor = self.connection.cursor()
            except OperationalError as e:
                raise ConnectionError(f"数据库连接失败: {e}") from e


    def _is_connected(self):
        """检查连接是否有效"""
        try:
            if self.connection:
                self.connection.ping(reconnect=False)
                return True
        except:
            return False
        return False


    def _close(self):
        """关闭连接（内部调用）"""
        if self.cursor:
            try:
                self.cursor.close()
            except:
                pass
            finally:
                self.cursor = None
        if self.connection:
            try:
                self.connection.close()
            except:
                pass
            finally:
                self.connection = None

    # ---------- 上下文管理器协议 ----------
    def __enter__(self):
        """
        进入 with 语句：建立连接，返回当前实例（内部已包含 cursor）
        """
        self._connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """
        退出 with 语句：
        - 如果没有异常，自动提交事务
        - 如果有异常，自动回滚事务
        - 无论如何都关闭连接
        """
        try:
            if exc_type is None:
                # 正常执行，提交事务
                self.connection.commit()
            else:
                # 发生异常，回滚事务
                self.connection.rollback()
                print(f"事务回滚，异常信息: {exc_val}")
        finally:
            self._close()
            print(f"{self.prjectPlatfrom} db {self.getInfo} exit method close!!!")
        # 返回 False 表示不抑制异常，让异常继续传播
        return False

    # ---------- 析构函数（最后防线）----------
    def __del__(self):
        """
        对象被垃圾回收时，确保连接关闭
        注意：不要依赖 __del__ 做重要清理，仅作为保底
        """
        self._close()
        print(f"{self.prjectPlatfrom} db {self.getInfo} del method close!!!")
    # ---------- 通用查询接口 ----------
    def execute(self, sql, params=None):
        """
        执行 SQL（增、删、改、查皆可），返回受影响行数或查询结果
        注意：必须在 with 块内调用，此时连接已建立
        """
        if not self.connection or not self.cursor:
            raise RuntimeError("请在 with 语句内调用，或先使用 __enter__ 建立连接")

        try:
            self.cursor.execute(sql, params or ())
            # 判断是否为 SELECT 查询
            if sql.strip().upper().startswith('SELECT'):
                return self.cursor.fetchall()
            else:
                # INSERT/UPDATE/DELETE 返回受影响行数
                return self.cursor.rowcount
        except Exception as e:
            # 执行出错，立即回滚并重新抛出异常（由 __exit__ 处理）
            self.connection.rollback()
            raise e

    # ---------- 单次自动连接/关闭的快捷方法 ----------
    def execute_auto(self, sql, params=None):
        """
        自动连接、执行、提交/回滚、关闭，一次调用完成
        适合简单的单条语句，避免手动写 with
        """
        with self:
            return self.execute(sql, params)

    # ---------- 常用增删改查封装（更语义化）----------
    def select_all(self, sql, params=None):
        """查询多条记录"""
        return self.execute(sql, params)

    def insert(self, table, data):
        """
        插入单条记录
        data: dict，键为字段名，值为字段值
        """
        columns = ', '.join(data.keys())
        placeholders = ', '.join(['%s'] * len(data))
        sql = f"INSERT INTO {table} ({columns}) VALUES ({placeholders})"
        return self.execute(sql, tuple(data.values()))

    def update(self, table, data, where, where_params=None):
        """
        更新记录
        data: dict，要更新的字段和值
        where: WHERE 子句字符串（包含占位符）
        where_params: 对应 where 子句的参数
        """
        set_clause = ', '.join([f"{k}=%s" for k in data.keys()])
        sql = f"UPDATE {table} SET {set_clause} WHERE {where}"
        params = tuple(data.values()) + (where_params or ())
        return self.execute(sql, params)

    def delete(self, table, where, where_params=None):
        """删除记录"""
        sql = f"DELETE FROM {table} WHERE {where}"
        return self.execute(sql, where_params or ())



# db = MySQLDB(prjectPlatfrom='NewProcessRegulation',getInfo='DorisDatabase')
# # print(f"db start status:{db}")
# with db as mysql:
#     result = mysql.select_all("SELECT  * from ads_ioscar_regulatory_platform_case_1h limit 10 ;")
#     print(result)
# sql = 'SELECT  * from ads_ioscar_regulatory_platform_case_1h limit 10 ;'
# print(f"db end status:{db.execute_auto(sql)}")




