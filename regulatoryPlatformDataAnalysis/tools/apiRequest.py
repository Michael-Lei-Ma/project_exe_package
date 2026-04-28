from regulatoryPlatformDataAnalysis.tools.fileOperation import YamlFile
from typing import Any, Optional, Union, Type
import os
from regulatoryPlatformDataAnalysis.tools.getEnvVariable import get_project_env_dict,resource_path,get_env_simple_keyValue

class GetApiRequestParams:

    def get_data_yaml_info(self,yamlFile) -> list:
        '''
            : 获取 data 文件夹下，yaml file 的信息
            params:
                yamlFile: yaml file name ;
            return: 这个 .yaml 文件信息 list ;
        '''
        # 获取当前项目运行环境
        env_dit = get_project_env_dict()
        env_value = env_dit.get('project_env', 'prod')
        # data_yaml_path = os.path.join((env_value), yamlFile)
        data_yaml = f"data\\{env_value}\\{yamlFile}"
        data_yaml_path = resource_path(data_yaml)
        # print(data_yaml_path)
        # 读取YAML文件
        with YamlFile(data_yaml_path, 'r', encoding='utf-8') as yaml_file:
            db_config = yaml_file.get_data()
            # print(f"yaml file content : {db_config}")
            return db_config


    def get_data_yaml_keyValue(self,yaml_lt: list, get_key: str) -> Any:
        '''
            : 处理从 get_data_yaml_info() 函数获取的 data_lt, 用key 查询 vlue 信息 ;
            params:
                yaml_lt: 就是 data文件下yaml file的全部数据 list ;
                get_key: 一级目录的key name , 例： url、headers、datas ;

        '''
        for i in yaml_lt:
            if get_key in i.keys():
                get_value = i.get(get_key, '')

                return get_value


    def get_data_yaml_Key_datas(self,testcase_lt: list) -> list:
        '''
            : 获取data文件夹下 .yaml 文件中 datas 下的数据 ;
            params:
                testcase_lt : .yaml 文件中 datas 下 testCase list ;
                    例： testCase list  -->[{'testCase1':{key1:value1,key2:value2,...}},{'testCase2':{key1:value1,key2:value2,...}}] ;

            return: 获取 'testCase?' value值新列表  data_lt,为api请求 获取data ;
                    例： data_lt --> [{key1:value1,key2:value2,...},{key1:value1,key2:value2,...}]

        '''
        data_lt = list()
        for i in testcase_lt:
            for j in i.keys():
                if j.lower().startswith('testCase'.lower()):
                    data = i.get(j, {})
                    data_lt.append(data)
        return data_lt


    def get_config_yaml_info(self,yamlFile):
        '''
            : 获取 config 文件夹下，yaml file 的信息
            params:
                yamlFile: yaml file name ;
            return: 这个 .yaml 文件信息 list ;
        '''

        # data_yaml = os.path.join(resource_path("config"), yamlFile)
        data_yaml = f"config\\{yamlFile}"
        data_yaml_path = resource_path(data_yaml)
        print(data_yaml_path)
        # 读取YAML文件
        with YamlFile(data_yaml_path, 'r', encoding='utf-8') as yaml_file:
            db_config = yaml_file.get_data()
            # print(f"yaml file content : {db_config}")

            return db_config


    def get_config_yaml_keyValue(self,yaml_lt: list, project_name: str, server_name: str, get_key: str) -> Any:
        '''
            : 获取 config 文件夹下 .yaml 文件，指定 项目 project_name，指定 服务 server_name ，指定 key 下的 value信息 ;
            params:
                yaml_lt : 从 get_config_yaml_info() 函数 获取的 yaml_lt ;
                project_name : yaml_lt 下 指定 项目 project_name;
                server_name : yaml_lt 下 指定 服务 server_name;
                get_key : yaml_lt 下 指定 key name ;
            return: 查询key 对应的 value 信息;
        '''

        # 获取当前项目运行环境
        env_dit = get_project_env_dict()
        env_value = env_dit.get('project_env', 'prod')
        for i in yaml_lt:
            if env_value in i.keys():
                env_conf_lt = i[env_value]
                for j in env_conf_lt:
                    if project_name in j.keys():
                        NPR_yaml_dit = j[project_name]
                        get_value = NPR_yaml_dit.get(server_name, {}).get(get_key, '')
                        # print(f"get_value is :{get_value}")

                        return get_value


    def testCase_formal_replace_actual(self,formal_data_lt: list, yaml_config_lt: list, project_name: str,
                                       server_name: str) -> list:
        '''
            : 将testCase下 API 请求入参 data 中的 配置参数 ${name} 形参 替换成 config 文件夹下 .yaml文件中的形参 ;
            params:
                formal_data_lt: api request params body data list ;
                project_name: config 文件夹下 .yaml文件中，调用项目名称 ;
                server_name: config 文件夹下 .yaml文件中，调用项目下，服务名称 ;
            return : 返回 formal_data_lt 形参替换成实参后的 actual_data_lt 列表 ;
        '''
        for i in formal_data_lt:
            for ky, vl in i.items():
                if str(vl).startswith('${'):
                    vl_name = vl.split('${')[1].split('}')[0]
                    # 从 config 文件加下 .yaml 配置文件获取实参
                    vl_value = self.get_config_yaml_keyValue(yaml_lt=yaml_config_lt, project_name=project_name,
                                                        server_name=server_name, get_key=vl_name)
                    i[ky] = vl_value

        actual_data_lt = formal_data_lt
        return actual_data_lt

    def headers_formal_replace_actual(self,formal_headers: dict) -> dict:
        '''
            : 将headers下 API 请求头 中的 配置参数 ${Authorization} 形参 替换成 config 文件夹下 .env 文件中的形参 ;
            params:
                headers: api request headers ;
            return : 返回 formal_headers 形参替换成实参后的 actual_headers 列表 ;

        '''
        for ky, vl in formal_headers.items():
            if str(vl).startswith('${'):
                vl_name = vl.split('${')[1].split('}')[0]
                # 从 config 文件加下 .yaml 配置文件获取实参
                vl_value = get_env_simple_keyValue(vl_name)
                formal_headers[ky] = vl_value
        actual_headers = formal_headers

        return actual_headers







# GARP =GetApiRequestParams()
#
# AI_yaml_lt = GARP.get_config_yaml_info('account_info.yaml')
# host = GARP.get_config_yaml_keyValue(AI_yaml_lt,project_name='NewProcessRegulation',
#                          server_name='regulationLoginInfo',get_key='host')
# NPL_yaml_lt = GARP.get_data_yaml_info('newProcessLogin.yaml')
# address = GARP.get_data_yaml_keyValue(NPL_yaml_lt,get_key='address')
# url = host+address
# headers = GARP.get_data_yaml_keyValue(NPL_yaml_lt,get_key='headers')
# testCase_lt = GARP.get_data_yaml_keyValue(NPL_yaml_lt,get_key='datas')
#
# print(f"url :{url}\nheaders : {headers}\ntestCase_lt : {testCase_lt}")
# formal_data_lt = GARP.get_data_yaml_Key_datas(testCase_lt)
# # print(f"formal_data_lt is :{formal_data_lt}")
# actual_data_lt = GARP.testCase_formal_replace_actual(formal_data_lt,yaml_config_lt=AI_yaml_lt,
#                                              project_name='NewProcessRegulation',
#                                              server_name='regulationLoginInfo')
# print(f"actual_data_lt : {actual_data_lt}")





