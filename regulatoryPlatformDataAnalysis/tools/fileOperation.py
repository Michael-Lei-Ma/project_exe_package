import yaml
from pathlib import Path
from typing import Any, Optional, Union, Type
import json,os
# from regulatoryPlatformDataAnalysis.tools.getEnvVariable import get_config_path,get_project_env_dict,get_sql_path
from regulatoryPlatformDataAnalysis.tools.getEnvVariable import resource_path,get_project_env_dict

class YamlFile:
    """YAML文件处理类，支持上下文管理器自动打开关闭"""

    def __init__(self, filepath: Union[str, Path], mode: str = 'r', encoding: str = 'utf-8'):
        """
        初始化YAML文件处理器
        :param filepath: 文件路径
        :param mode: 打开模式 r/r+（读取） w/w+（写入） a/a+（追加）
        :param encoding: 编码格式
        """
        self.filepath = Path(filepath)
        self.mode = mode
        self.encoding = encoding
        self.file_handle = None
        self.data = None

    def __enter__(self):
        """进入上下文时自动打开文件"""
        try:
            self.file_handle = open(self.filepath, self.mode, encoding=self.encoding)

            # 读取模式：加载YAML内容
            if 'r' in self.mode and self.mode != 'w':
                try:
                    self.data = yaml.safe_load(self.file_handle) or {}
                except yaml.YAMLError as e:
                    self.data = {}
                    print(f"YAML解析错误: {e}")
            else:
                self.data = {}

            return self
        except FileNotFoundError:
            # 如果文件不存在，创建空数据
            self.data = {}
            return self
        except Exception as e:
            print(f"打开文件失败: {e}")
            raise

    def __exit__(self, exc_type, exc_val, exc_tb):
        """退出上下文时自动保存并关闭文件"""
        try:
            # 写入模式：保存YAML内容
            if 'w' in self.mode or 'a' in self.mode or '+' in self.mode:
                if self.file_handle and self.data is not None:
                    # self.file_handle.seek(0,2)#将文件指针移动到末尾
                    # self.file_handle.truncate() #从指针位置处截断，删除之后所有内容
                    yaml.dump(self.data, self.file_handle, allow_unicode=True,
                              default_flow_style=False, sort_keys=False)
            # 关闭文件
            if self.file_handle:
                self.file_handle.close()
        except Exception as e:
            print(f"关闭文件失败: {e}")

        return False  # 不抑制异常

    def __del__(self):
        """析构时确保文件关闭"""
        if self.file_handle and not self.file_handle.closed:
            self.file_handle.close()

    # 基本操作方法
    def get_data(self):
        return self.data

    def get(self, key: str, default: Any = None) -> Any:
        """获取配置值"""
        return self.data.get(key, default)

    def set(self, key: str, value: Any) -> None:
        """设置配置值"""
        if isinstance(self.data,list) :
            init_dict = dict()
            init_dict[key]=value
            self.data.append(init_dict)
        elif isinstance(self.data,dict):
            self.data[key] = value

    def update(self, data: dict) -> None:
        """批量更新配置"""
        self.data.update(data)

    def delete(self, key: str) -> None:
        """删除配置项"""
        if key in self.data:
            del self.data[key]

    def clear(self) -> None:
        """清空所有配置"""
        self.data.clear()

    def exists(self) -> bool:
        """检查文件是否存在"""
        return self.filepath.exists()

    def to_dict(self) -> dict:
        """转换为字典"""
        return self.data.copy()

    def to_json(self, indent: int = 2) -> str:
        """转换为JSON字符串"""
        return json.dumps(self.data, ensure_ascii=False, indent=indent)

# class YamlFile 使用示例, 调试使用的没人调用
def basic_usage():
    """基础用法示例"""
    # 获取database info
    acc_info_path = os.path.join(resource_path('config'), 'account_info.yaml')
    print(acc_info_path)
    # 读取YAML文件
    with YamlFile(acc_info_path, 'r',encoding='utf-8') as yaml_file:
        db_config = yaml_file.get_data()
        print(f"数据库配置: {db_config}")

    # # 写入YAML文件  ,这个写方法不是安全写，会替换 或 追加新的 内容到yaml文件中
    #     with YamlFile('acc_info_path.yaml', 'w', encoding='utf-8') as yaml_file:
    #         yaml_file.set('app_name', 'MyApp')
    #         yaml_file.set('version', '1.0.0')
    #         yaml_file.update({
    #             'database': {
    #                 'host': 'localhost-2',
    #                 'port': 54324,
    #                 'name': 'mydb-4'
    #             }
    #         })
    #         print(f"yaml writer end！！！")
# basic_usage()

def get_config_yaml_param(projectPlatform:str,getInfo:str,yamlFileName:str='account_info.yaml')->Any:
    '''
        : 获取 config 文件夹下 .yaml 文件, 指定项目 projectPlatform, 指定服务 getInfo 下的信息 ;
        params:
            projectPlatform: 自定义项目名称 ;
            getInfo: 自定义服务名称 ;
        return: 返回 getInfo 下的存储信息 ;
    '''
    # 获取当前项目运行环境
    env_dit= get_project_env_dict()

    env_value = env_dit.get('project_env','prod')
    # print(env_value)
    # 获取config yaml abspath
    acc_info_path = os.path.join(resource_path("config"), yamlFileName)
    # print(acc_info_path.yaml)
    # 读取YAML文件
    with YamlFile(acc_info_path, 'r',encoding='utf-8') as yaml_file:
        db_config = yaml_file.get_data()
        # print(f"config 全局配置: {db_config}")

        # 使用示例
        for i in range(len(db_config)):
            if isinstance(db_config[i],dict):
                for j in db_config[i].keys():
                    if j == env_value and isinstance(db_config[i].get(env_value),list):
                        for k in  db_config[i].get(env_value):
                            if isinstance(k,dict):
                                if isinstance( k.get(projectPlatform),dict) :
                                    # return getInfo dict
                                    data_dict = k.get(projectPlatform).get(getInfo)
                                    return data_dict

                                else:
                                    # print(f"k  : {k}")
                                    pass
                    else:
                        print(f"db_config[{i}].get({env_value}) : {db_config[i].get(env_value)}")
            else:
                print(f"db_config[{i}] : {db_config[i]}")


def get_sql_yaml_param(yamlFileName:str) -> list:
    '''
        : 获取 sql 文件夹下 .yaml 文件, 指定文件 yamlFileName ;
        params:
            yamlFileName: 查询 .yaml 文件名称 ;
        return: testCase list ;
    '''
    # 获取当前项目运行环境
    env_dit= get_project_env_dict()
    env_value = env_dit.get('project_env','prod')
    # print(env_value)
    # 获取config yaml abspath
    acc_info_path = os.path.join(resource_path("sql"), env_value,yamlFileName)
    # print(acc_info_path.yaml)
    # 读取YAML文件
    with YamlFile(acc_info_path, 'r',encoding='utf-8') as yaml_file:
        sql_dit = yaml_file.get_data()
        testCase_sql_lt = sql_dit.get('sql_collection',[])
        # print(f"testCase_sql_lt: {testCase_sql_lt}")
        return testCase_sql_lt

# get_sql_yaml_param('recoveryProgressTrendSQL.yaml')




