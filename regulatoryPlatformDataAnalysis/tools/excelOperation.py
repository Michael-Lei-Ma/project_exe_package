import pandas as pd
import os
from regulatoryPlatformDataAnalysis.tools.getEnvVariable import get_result_path,get_config_path,get_project_env_dict

class ExcelHandler:
    # 获取当前项目运行环境

    """
    基于 pandas 的 Excel 处理器，支持读、写、追加操作。
    数据格式：列表字典，每个字典的键作为列名。
    通过上下文管理器自动释放资源，也支持普通方法调用。
    """

    def __new__(cls, *args, **kwargs):
        """控制实例创建（演示用）"""
        # print("__new__ called")
        return super().__new__(cls)

    def __init__(self, filename, engine='openpyxl'):
        """初始化：记录文件名和引擎（默认 openpyxl 支持 .xlsx）"""
        env_dit = get_project_env_dict()
        env_value = env_dit.get('project_env', 'prod')
        data_yaml_path = os.path.join(get_result_path(env_value), filename)
        # print("__init__ called")
        self.filename = data_yaml_path
        self.engine = engine
        self._data_cache = None  # 可用于缓存，此处仅演示

    # ---------- 内部辅助方法 ----------
    def _read_excel(self, sheet_name=0, **kwargs):
        """读取 Excel 指定工作表为 DataFrame，文件不存在则返回空 DataFrame"""
        if os.path.exists(self.filename):
            return pd.read_excel(self.filename, sheet_name=sheet_name, engine=self.engine, **kwargs)
        return pd.DataFrame()

    def _write_excel(self, df, sheet_name='Sheet1', if_sheet_exists='replace', **kwargs):
        """
        将 DataFrame 写入 Excel 文件。
        使用 ExcelWriter 的上下文管理器，确保写入后文件正确关闭。
        """
        mode = 'a' if os.path.exists(self.filename) else 'w'
        if mode == 'a':
            with pd.ExcelWriter(self.filename, engine=self.engine, mode=mode, if_sheet_exists=if_sheet_exists) as writer:
                df.to_excel(writer, sheet_name=sheet_name, index=False, **kwargs)
        else:
            with pd.ExcelWriter(self.filename, engine=self.engine, mode=mode) as writer:
                df.to_excel(writer, sheet_name=sheet_name, index=False, **kwargs)

    # ---------- 公开方法 ----------
    def read(self, sheet_name=0, **kwargs):
        """
        读取指定工作表，返回列表字典。
        sheet_name 可以是工作表名称或索引（0 表示第一个）。
        """
        df = self._read_excel(sheet_name=sheet_name, **kwargs)
        if df.empty:
            return []
        return df.to_dict(orient='records')

    def write(self, data, sheet_name='Sheet1', **kwargs):
        """
        写入数据到指定工作表（覆盖写入）。
        data: 列表字典，例如 [{"姓名": "张三", "年龄": 25}, ...]
        """
        df = pd.DataFrame(data)
        self._write_excel(df, sheet_name=sheet_name, if_sheet_exists='replace', **kwargs)

    def append(self, data, sheet_name='Sheet1', **kwargs):
        """
        追加数据到指定工作表末尾。
        若工作表不存在则新建；若存在则保留原有表头，新数据按列对齐（缺失填 NaN）。
        """
        # 读取现有工作表（如果存在）
        existing_df = self._read_excel(sheet_name=sheet_name) if os.path.exists(self.filename) else pd.DataFrame()
        new_df = pd.DataFrame(data)

        if existing_df.empty:
            combined_df = new_df
        else:
            # 合并：以现有 DataFrame 的列为主，新数据按列对齐
            combined_df = pd.concat([existing_df, new_df], ignore_index=True, sort=False)

        self._write_excel(combined_df, sheet_name=sheet_name, if_sheet_exists='replace', **kwargs)

    # ---------- 上下文管理器协议 ----------
    def __enter__(self):
        """进入 with 块，返回实例本身"""
        # print("__enter__ called")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """退出 with 块，清理缓存（演示资源释放）"""
        # print("__exit__ called")
        self._data_cache = None
        # 返回 False 表示不抑制异常

    def __del__(self):
        """析构函数，后备清理（不可靠，仅作演示）"""
        # print("__del__ called")
        self._data_cache = None

# if __name__ == "__main__":
#     # 1. 写入数据
#     handler = ExcelHandler("人员信息.xlsx")
#     data1 = [
#         {"姓名": "张三", "年龄": 28, "城市": "北京"},
#         {"姓名": "李四", "年龄": 32, "城市": "上海"}
#     ]
#     handler.write(data1, sheet_name="员工")
#
#     # 2. 追加数据
#     data2 = [
#         {"姓名": "王五", "年龄": 25, "城市": "广州"},
#         {"姓名": "赵六", "年龄": 30, "城市": "深圳"}
#     ]
#     handler.append(data2, sheet_name="员工")
#
#     # 3. 读取数据
#     result = handler.read(sheet_name="员工")
#     print(result)
#     # 输出: [{'姓名': '张三', '年龄': 28, '城市': '北京'},
#     #        {'姓名': '李四', '年龄': 32, '城市': '上海'},
#     #        {'姓名': '王五', '年龄': 25, '城市': '广州'},
#     #        {'姓名': '赵六', '年龄': 30, '城市': '深圳'}]
#
#     # # 4. 使用上下文管理器（自动管理资源）
#     # with ExcelHandler("人员信息.xlsx") as h:
#     #     h.append([{"姓名": "钱七", "年龄": 35, "城市": "成都"}],sheet_name='员工')
#     #     print(h.read())
#     # # 退出 with 块后自动调用 __exit__