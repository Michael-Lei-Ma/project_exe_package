# -*- coding: utf-8 -*-
import requests
from regulatoryPlatformDataAnalysis.tools.apiRequest import GetApiRequestParams
from regulatoryPlatformDataAnalysis.tools.getEnvVariable  import writer_update_env_file, get_env_simple_keyValue
from regulatoryPlatformDataAnalysis.tools.paramsFormat import DatetimeFormat
import os
#获取当前文件名 不含扩展名
current_file_name = os.path.splitext(os.path.basename(__file__))[0]
print(f"get current file name :{current_file_name}")

GARP =GetApiRequestParams()

AI_yaml_lt = GARP.get_config_yaml_info('account_info.yaml')
host = GARP.get_config_yaml_keyValue(AI_yaml_lt,project_name='RecycleSupervision',
                         server_name='regulationLoginInfo',get_key='host')

NPL_yaml_lt = GARP.get_data_yaml_info(f'{current_file_name}.yaml')
address = GARP.get_data_yaml_keyValue(NPL_yaml_lt,get_key='address')

url = host+address
# print(f"url : {url}")
headers = GARP.get_data_yaml_keyValue(NPL_yaml_lt,get_key='headers')
testCase_lt = GARP.get_data_yaml_keyValue(NPL_yaml_lt,get_key='datas')
print(f"url :{url}\nheaders : {headers}\ntestCase_lt : {testCase_lt}")

formal_data_lt = GARP.get_data_yaml_Key_datas(testCase_lt)
# print(f"formal_data_lt is :{formal_data_lt}")
# 如果 datas 中有环境变量 ${} 形参，需要进行格式化替换
actual_data_lt = GARP.testCase_formal_replace_actual(formal_data_lt,yaml_config_lt=AI_yaml_lt,
                                             project_name='RecycleSupervision',
                                             server_name='regulationLoginInfo')
print(f"actual_data_lt : {actual_data_lt}")


time_format = DatetimeFormat()
# 1. 获取当前时间
datetime_now = time_format.get_now_datetime()
# print(f"current now time :{datetime_now}\n{type(datetime_now)}")
# 获取昨天、今天最大时间
yesterday_end, today_end = time_format.get_yesterday_today_datetime()





class Login:

    def login(self,data_lt:list,login_token:str='newProcessLogin_token',token_valid_period:str='newProcessLogin_token_valid_period')->str:
        '''
            : post请求login 接口 , 获取token, 写入 .env 文件
            params:
                data_lt : data 文件夹下，替换完 环境变量的 data list ;

        '''

        for i in data_lt:
            # print(f"data : {i}")
            # data = {"loginName":"cbcbj.quhui","password":"ZjU2MTlkYmRiMjA3ZDFkM2ZjNTg0ZTM0ZTg0ZWQ1ZTE=","captchaUuid":"","loginDevice":1}
            response = requests.post(url, headers=headers, json=i)
            result = response.json()
            # print(f"result is : {result}\n{type(result)}")
            token = result.get('data',{}).get('token',None)
            # print(f"token : {token}")
            Authorization = 'Bearer' +' '+token
            # 有效的 Authorization、token_valid_period 写入 .env 文件
            writer_update_env_file(key=login_token,value=Authorization)

            today_end_str = today_end.strftime('%Y-%m-%d %H:%M:%S')
            writer_update_env_file(key=token_valid_period, value=today_end_str)

            valid_token =get_env_simple_keyValue(login_token)
            # print(f"read .env file key : {valid_token}")
            return valid_token

    def get_token(self,login_token:str='newProcessLogin_token',token_valid_period:str='newProcessLogin_token_valid_period')->str:
        '''
            : 判断.env 文件中的token 是否有效，有效直接用，无效进行login api 请求获取最新token，并更新到 .env 文件中
            params:
                login_token: .env 存储token 名称;
                token_valid_period: .env 存储token 时间有效期名称;
            return: 有效 token 字符串;
        '''
        env_vl = get_env_simple_keyValue(token_valid_period)
        if env_vl is not None:
            # print(f"read .env file key : {env_vl}")
            # 将时间字符串转换成datetime 对象
            token_valid_period_dt = time_format.time_str_change_datetime(env_vl)
            # 判断存储时间是否在指定范围内
            if yesterday_end < datetime_now < token_valid_period_dt:
                valid_token = get_env_simple_keyValue(login_token)
                return valid_token
                # print(f"token in valid period!!!")
            else:
                valid_token = self.login(data_lt=actual_data_lt,login_token=login_token,token_valid_period=token_valid_period)
                return valid_token
        else:
            valid_token =self.login(data_lt=actual_data_lt,login_token=login_token,token_valid_period=token_valid_period)
            return valid_token



# ln = Login()
# token = ln.get_token(login_token='recycleSupervisionLogin_token',token_valid_period='recycleSupervisionLogin_token_valid_period')
# print(f"token: {token}")





