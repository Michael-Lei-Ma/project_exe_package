# -*- coding: utf-8 -*-
import datetime
import requests
from regulatoryPlatformDataAnalysis.tools.apiRequest import GetApiRequestParams
from regulatoryPlatformDataAnalysis.tools.connectToDatabase import MySQLDB
from recycleSupervisionLogin import Login
from regulatoryPlatformDataAnalysis.tools.fileOperation import get_sql_yaml_param
from regulatoryPlatformDataAnalysis.tools.paramsFormat import DatetimeFormat
import os
from decimal import Decimal, ROUND_HALF_UP
from regulatoryPlatformDataAnalysis.tools.excelOperation import ExcelHandler

# update .env file token
lg =Login()
token = lg.get_token(login_token='recycleSupervisionLogin_token',token_valid_period='recycleSupervisionLogin_token_valid_period')
# print(f"updated token is: {token}")
GARP =GetApiRequestParams()
#获取当前文件名 不含扩展名
current_file_name = os.path.splitext(os.path.basename(__file__))[0]
print(f"get current file name :{current_file_name}")

AI_yaml_lt = GARP.get_config_yaml_info('account_info.yaml')
host = GARP.get_config_yaml_keyValue(AI_yaml_lt,project_name='RecycleSupervision',
                         server_name='regulationLoginInfo',get_key='host')

RPT_yaml_lt = GARP.get_data_yaml_info(f'{current_file_name}.yaml')
address = GARP.get_data_yaml_keyValue(RPT_yaml_lt,get_key='address')

url = host+address
print(f"url: {url}")
format_headers = GARP.get_data_yaml_keyValue(RPT_yaml_lt,get_key='headers')
# print(f"format_headers is :{format_headers}")
# 如果 data中有环境变量 ${} 形参，需要进行格式化替换
actual_headers = GARP.headers_formal_replace_actual(format_headers)
print(f"actual_headers is:{actual_headers}")

testCase_lt = GARP.get_data_yaml_keyValue(RPT_yaml_lt,get_key='datas')
# print(f"url :{url}\nheaders : {headers}\ntestCase_lt : {testCase_lt}")

data_lt = GARP.get_data_yaml_Key_datas(testCase_lt)
print(f"formal_data_lt is :{data_lt}")

response_data_lt = list()
for i in data_lt:
    # print(f"data : {i}")
    response = requests.post(url, headers=actual_headers, json=i)
    result = response.json()
    # print(f"result is : {result}\n{type(result)}")
    rep_data = result.get('data', {})
    # print(f"employee Id : {i.get('userId',None)}\nrep_data : {rep_data}")
    # print(f"internalAssessList is : {tuple(rep_data.get('internalAssessList',list()))}\n {len(rep_data.get('internalAssessList',list()))}"
    #       f"\ncustomerIdList is : {tuple(rep_data.get('customerIdList',list()))}\n {len(rep_data.get('customerIdList',list()))}"
    #       f"\ndeptIdList is : {tuple(rep_data.get('deptIdList',list()))}\n {len(rep_data.get('deptIdList',list()))}"
    #       f"\nunitIdList is : {tuple(rep_data.get('unitIdList',list()))}\n {len(rep_data.get('unitIdList',list()))}")
    internalAssessType_lt = list()
    for data_dict in rep_data :
        internalAssessType = data_dict.get("internalAssessType",'')
        internalAssessType_lt.append(internalAssessType)
    print(f"internalAssessType tuple is : {tuple(internalAssessType_lt)}\n{len(internalAssessType_lt)}")
    response_data_lt.append(result)
print(f"response_data_lt : {response_data_lt}")







