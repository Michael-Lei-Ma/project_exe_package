import time

import requests
from regulatoryPlatformDataAnalysis.tools.apiRequest import GetApiRequestParams
from regulatoryPlatformDataAnalysis.script.newProcessLogin import Login

# update .env file token
Lg =Login()
token = Lg.get_token()
# print(f"updated token is: {token}")
GARP =GetApiRequestParams()

AI_yaml_lt = GARP.get_config_yaml_info('account_info.yaml')
host = GARP.get_config_yaml_keyValue(AI_yaml_lt,project_name='NewProcessRegulation',
                         server_name='regulationLoginInfo',get_key='host')

RPT_yaml_lt = GARP.get_data_yaml_info('recoveryProgressDetails.yaml')
address = GARP.get_data_yaml_keyValue(RPT_yaml_lt,get_key='address')

url = host+address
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
    print(f"rep_data : {rep_data}")
    response_data_lt.append(result)
print(f"程序运行结束，5秒后退出")
time.sleep(5)
