from dotenv import set_key, unset_key, get_key,dotenv_values
import os,sys
import traceback
from typing import Any, Optional, Union, Type


def resource_path(relative_path):
    """获取资源文件的绝对路径，兼容开发环境和 PyInstaller 打包"""
    if getattr(sys, 'frozen', False):
        # 打包环境：使用 PyInstaller 的临时解压目录
        base_path = sys._MEIPASS
        print(f"打包环境，临时目录：{base_path}")  # 调试用
    else:
        # 开发环境：假设此文件在 tools/ 目录下，项目根目录是上一级
        base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        print(f"开发环境，项目目录：{base_path}")  # 调试用

    # 拼接相对路径并返回
    full_path =  os.path.join(base_path, relative_path)
    print(f"查找文件：{full_path}")  # 调试用
    print(f"文件是否存在：{os.path.exists(full_path)}")  # 调试用
    return full_path
# a = resource_path('')
# print(a)



def get_project_env_dict(envFile: str ='envVariable.env') -> dict:
    '''
        将环境变量读取到一个字典中
        : 读取 .env 环境变量文件 ;
        params:
            envFile: 支持 config 文件下的其他 .env 文件读取，默认读取 envVariable.env ;
        return: 返回 .env 文件全部信息 dict ;
    '''
    try:
        envFile = f"config\\{envFile}"
        config_path = resource_path(envFile)
        env_dit = dotenv_values(config_path)
        # print(f"env_dic: {env_dic}")
        return env_dit

        # # 1. 基础用法 - 指定文件路径查找.env文件
        # load_dotenv(dotenv_path=env_path)
        # # 读取环境变量
        # db_host = os.getenv('project_env', 'prod')  # 带默认值
        # print(db_host)

    except Exception as e:
        traceback.print_exc()
        print(f"获取环境变量 error : {e}")

# env_dic = get_project_env_dict()
# print(f"env_dic: {env_dic}")

#

def writer_update_env_file(key:str,value: Any = None,envFile: str ='envVariable.env') :
    '''
        : 新增 or 修改 .env 环境变量文件指定 key:value  ;
        params:
            envFile: 支持 config 文件下的其他 .env 文件读取，默认读取 envVariable.env ;
    '''
    try:

        config_path = f"config\\{envFile}"
        env_path = resource_path(config_path)
        set_key(env_path, key, value)

        print(f".env file writer success!!!")
    except Exception as e:
        traceback.print_exc()
        print(f"获取环境变量 error : {e}")

# writer_update_env_file(key='test_key',value='test_value')
#
#
#
def get_env_simple_keyValue(key:str,envFile: str ='envVariable.env') :
    '''
        : 查询 .env 环境变量文件指定 key:value  ;
        params:
            key: 要查询的目标 key str ;
            envFile: 支持 config 文件下的其他 .env 文件读取，默认读取 envVariable.env ;
        return: 返回 key对应的 value信息，返回任何数据类型, 不存在返回 None ;
    '''
    try:

        config_path = f"config\\{envFile}"
        # env_path = os.path.join(config_path, envFile)
        env_path = resource_path(config_path)
        config = dotenv_values(env_path)
        if key in config:
            value = get_key(env_path, key)
            return value
        else:
            return None
    except Exception as e:
        traceback.print_exc()
        print(f"获取环境变量 error : {e}")

# env_vl =get_env_simple_keyValue('project_env')
# print(f"read .env file key : {env_vl}")

def delete_env_simple_keyValue(key : str, envFile : str ='envVariable.env') :
    '''
        : 删除 .env 环境变量文件指定 key:value  ;
        params:
            key: 要删除的目标 key str ;
            envFile: 支持 config 文件下的其他 .env 文件读取，默认读取 envVariable.env ;
    '''
    try:

        config_path = f"config\\{envFile}"
        env_path = resource_path(config_path)
        unset_key(env_path, key)
        print(f"{key} deleted !!!")
    except Exception as e:
        traceback.print_exc()
        print(f"获取环境变量 error : {e}")

# delete_env_simple_keyValue('API_KEY')


