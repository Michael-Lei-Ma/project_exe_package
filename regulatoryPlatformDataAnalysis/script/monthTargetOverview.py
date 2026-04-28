# -*- coding: utf-8 -*-

import datetime
from traceback import print_tb

import requests
from sympy.logic.boolalg import Boolean

from regulatoryPlatformDataAnalysis.tools.apiRequest import GetApiRequestParams
from regulatoryPlatformDataAnalysis.tools.connectToDatabase import MySQLDB
from newProcessLogin import Login
from regulatoryPlatformDataAnalysis.tools.fileOperation import get_sql_yaml_param
from regulatoryPlatformDataAnalysis.tools.paramsFormat import DatetimeFormat
import os
from decimal import Decimal, ROUND_HALF_UP
from regulatoryPlatformDataAnalysis.tools.excelOperation import ExcelHandler

# update .env file token
Lg =Login()
token = Lg.get_token()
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
format_headers = GARP.get_data_yaml_keyValue(RPT_yaml_lt,get_key='headers')
# print(f"format_headers is :{format_headers}")

# 如果 header 中有环境变量 ${} 形参，需要进行格式化替换
actual_headers = GARP.headers_formal_replace_actual(format_headers)
print(f"actual_headers is:{actual_headers}")

testCase_lt = GARP.get_data_yaml_keyValue(RPT_yaml_lt,get_key='datas')
# print(f"url :{url}\nheaders : {actual_headers}\ntestCase_lt : {testCase_lt}")

# 获取 API 请求入参 data list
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
print(f"response_data_lt : {response_data_lt}")

testCase_sql_lt = get_sql_yaml_param(f'{current_file_name}SQL.yaml')
print(f"testCase_sql_lt : {testCase_sql_lt}")
# Doris database date get
db = MySQLDB(prjectPlatfrom='RecycleSupervision',getInfo='DorisDatabase')
print(f"db start status:{db}")

# 获取sql 查询结果字典
testCase_sql_result_dict = dict()
with db as mysql:
    for i_dit in testCase_sql_lt:
        sql_lt = list()
        for ky,vl in i_dit.items():
            if len(vl) >1:
                for sql in vl:
                    sql_result = mysql.select_all(sql)
                    sql_lt.append(sql_result)
                testCase_sql_result_dict[ky] = sql_lt
            elif len(vl) == 1 and vl[0] is not None :
                # print(f"vl[0] is :{vl[0]}\n{type(vl[0])}")
                sql_result = mysql.select_all(vl[0])
                sql_lt.append(sql_result)
                testCase_sql_result_dict[ky] = sql_lt
            else:
                print(f"{current_file_name}SQL.yaml 文件 {ky} 下 sql 语句是 {vl}，请检查！！！")
                pass
    print(f"testCase_sql_result_dict :{testCase_sql_result_dict}\n{len(testCase_sql_result_dict['testCase1-目标分值'][0])}")
  # print(f"{type(testCase_sql_result_dict['testCase1'][0])}\n{testCase_sql_result_dict['testCase1'][0]}")


def get_simple_sql_result_dict(vl_lt:list) -> dict:
    '''
        vl_lt : 单个场景下，sql 列表，sql 查询结果 列表；eg: 数据结构 [[{ky1；vl1,...}]]
        return: sql查询结果 dict
    '''
    if vl_lt[0] is not tuple():
        sql1_relt = vl_lt
        # print(f"sql1_relt is : {sql1_relt}")
        sql_result_dit = vl_lt[0][0]
        return sql_result_dit

def number_decimal(number,precision:str='0.00')-> Decimal:
    '''
        params:
            number: 可以是 Decimal 对象数据，也可以是 str 对象数据 ;
            precision: 精确度字符串，默认 0.00 ;
        return: 返回四舍五入，精确度 precision 后的Decimal 对象 ;
    '''
    new_number = Decimal(number).quantize(Decimal(precision),
                                                      rounding=ROUND_HALF_UP)
    return new_number

def data_result_compare(data_sql,data_api)-> Boolean:
    compare_result = True
    if data_sql == data_api:
         return compare_result
    else:
        compare_result = False
        return compare_result

def get_compare_str_key(str_name:str)->str:
    '''
        : 为写入excel 文件，拼接比较字段的key ，固定格式 ;
    '''
    new_str_key = f'{str_name}_api&{str_name}_sql'
    return new_str_key



# 最终写入execl 文件list数据
excel_list= list()
#全部sql 查询结果字典，字段重新拼接过去的，用于全局统计计算
all_sql_result_dit = dict()
#分析 sql 查询结果dict data
for  ky,vl  in testCase_sql_result_dict.items():
    # sql 查询结果有值判断，没有查询结果 返回空 元祖 () ;
    # if vl[0] is not tuple():
    #     sql1_relt = vl
    #     # print(f"sql1_relt is : {sql1_relt}")
    #     for i_lt in vl:
    #         for j_dict in i_lt:
    sql_result_dict = get_simple_sql_result_dict(vl_lt=vl)
    # 获取API response data
    rep_data_dit = response_data_lt[0]
    if ky == 'testCase1-目标分值':
        # 月度目标集团，目标分值
        monthTargetScoreToCorporate_api = rep_data_dit.get('data', dict()).get('monthTargetScoreToCorporate', None)
        monthTargetScoreToCorporate_api = number_decimal(monthTargetScoreToCorporate_api)

        monthTargetScoreToCorporate_sql = sql_result_dict.get('monthTargetScoreToCorporate', None)
        monthTargetScoreToCorporate_sql = number_decimal(monthTargetScoreToCorporate_sql)

        all_sql_result_dit['monthTargetScoreToCorporate_sql'] = monthTargetScoreToCorporate_sql

        #  对比API VS SQL 目标分值
        sql_result_dict['monthTargetScoreToCorporate_api'] = monthTargetScoreToCorporate_api
        sql_result_dict[get_compare_str_key('monthTargetScoreToCorporate')] = data_result_compare(monthTargetScoreToCorporate_sql,monthTargetScoreToCorporate_api)

        excel_list.append(sql_result_dict)
    elif ky == 'testCase2-完成分值-本月':
        if 'annualCumulativeAchievedScore_no' in sql_result_dict.keys():
            annualCumulativeAchievedScore_api = rep_data_dit.get('data', dict()).get('annualCumulativeAchievedScore', None)
            annualCumulativeAchievedScore_api = number_decimal(annualCumulativeAchievedScore_api)

            annualCumulativeAchievedScore_sql = sql_result_dict['annualCumulativeAchievedScore_no']
            annualCumulativeAchievedScore_sql = number_decimal(annualCumulativeAchievedScore_sql)

            all_sql_result_dit['annualCumulativeAchievedScore_no_sql']= annualCumulativeAchievedScore_sql

            # 对比API VS SQL 完成分值
            sql_result_dict['annualCumulativeAchievedScore_no_api'] = annualCumulativeAchievedScore_api
            sql_result_dict[get_compare_str_key('annualCumulativeAchievedScore_no')]=data_result_compare(annualCumulativeAchievedScore_sql,annualCumulativeAchievedScore_api)

            # 对比 API VS SQL达成率
            completionRate_sql = annualCumulativeAchievedScore_sql / all_sql_result_dit['monthTargetScoreToCorporate_sql']*100
            all_sql_result_dit['completionRate_no_sql'] = completionRate_sql
            # 根据API数据进行 str 格式化
            completionRate_sql = f"{number_decimal(completionRate_sql)}%"
            completionRate_api =  rep_data_dit.get('data', dict()).get('completionRate', None)
            sql_result_dict['completionRate_sql'] = completionRate_sql
            sql_result_dict['completionRate_api'] = completionRate_api
            sql_result_dict[get_compare_str_key('completionRate')] = data_result_compare(completionRate_sql,completionRate_api)

            excel_list.append(sql_result_dict)
    elif ky in ['testCase3-目标分值-上月','testCase4-完成分值-上月']:
        #计算环比完成进度
        #步骤1 先获取上个月的 目标分值 、完成分值；然后计算出 完成进度-lm
        #步骤2 环比进度 = 完成进度 / 完成进度-lm *100
        # 月度目标集团，目标分值-上个月
        if ky == 'testCase3-目标分值-上月':
            monthTargetScoreToCorporate_lm_sql = sql_result_dict.get('monthTargetScoreToCorporate_lm', None)
            monthTargetScoreToCorporate_lm_sql = number_decimal(monthTargetScoreToCorporate_lm_sql)
            all_sql_result_dit['monthTargetScoreToCorporate_lm_sql'] = monthTargetScoreToCorporate_lm_sql
        elif ky == 'testCase4-完成分值-上月':
            # 月度目标集团，完成分值-上月
            annualCumulativeAchievedScore_sql_lm = sql_result_dict['annualCumulativeAchievedScore_no_lm']

            all_sql_result_dit['annualCumulativeAchievedScore_no_lm_sql'] = annualCumulativeAchievedScore_sql_lm

            annualCumulativeAchievedScore_sql_lm = number_decimal(annualCumulativeAchievedScore_sql_lm)

            #上个月完成度
            completionRate_lm_sql = annualCumulativeAchievedScore_sql_lm / all_sql_result_dit['monthTargetScoreToCorporate_lm_sql'] *100
            all_sql_result_dit['completionRate_lm_sql'] = completionRate_lm_sql
            # 环比达成率
            completionRateYoY_sql = (all_sql_result_dit['completionRate_no_sql']-completionRate_lm_sql)/completionRate_lm_sql*100
            all_sql_result_dit['completionRateYoY_sql'] = completionRateYoY_sql
            completionRateYoY_sql = f"{number_decimal(completionRateYoY_sql)}%"
            # all_sql_result_dit['completionRateYoY_sql'] = completionRateYoY_sql

            completionRateYoY_api = rep_data_dit.get('data', dict()).get('completionRateYoY', None)
            all_sql_result_dit['completionRateYoY_api'] = completionRateYoY_api

            sql_result_dict['completionRateYoY_sql'] = completionRateYoY_sql
            sql_result_dict['completionRateYoY_api'] = completionRateYoY_api
            sql_result_dict[get_compare_str_key('completionRateYoY')] = data_result_compare(completionRateYoY_sql,
                                                                                         completionRateYoY_api)
        excel_list.append(sql_result_dict)


print(f"all_sql_result_dit is : {all_sql_result_dit}")





# 对比结果写入 excel 文件
handler = ExcelHandler(f"{current_file_name}Result.xlsx")
handler.write(excel_list, sheet_name="总部账号")