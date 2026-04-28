
import datetime
import requests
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
host = GARP.get_config_yaml_keyValue(AI_yaml_lt,project_name='NewProcessRegulation',
                         server_name='regulationLoginInfo',get_key='host')

RPT_yaml_lt = GARP.get_data_yaml_info(f'{current_file_name}.yaml')
address = GARP.get_data_yaml_keyValue(RPT_yaml_lt,get_key='address')

url = host+address
format_headers = GARP.get_data_yaml_keyValue(RPT_yaml_lt,get_key='headers')
# print(f"format_headers is :{format_headers}")
# 如果 data中有环境变量 ${} 形参，需要进行格式化替换
actual_headers = GARP.headers_formal_replace_actual(format_headers)
# print(f"actual_headers is: {actual_headers}")

testCase_lt = GARP.get_data_yaml_keyValue(RPT_yaml_lt,get_key='datas')
print(f"url :{url}\nactual_headers : {actual_headers}\ntestCase_lt : {testCase_lt}")

data_lt = GARP.get_data_yaml_Key_datas(testCase_lt)
print(f"formal_data_lt is :{data_lt}")

# 最终写入execl 文件list数据
excel_list= list()

# api request
response_data_lt = list()
for i in data_lt:
    # print(f"data : {i}")
    response = requests.post(url, headers=actual_headers, json=i)
    result = response.json()
    # print(f"result is : {result}\n{type(result)}")
    # rep_data = result.get('data', {})
    # print(f"rep_data : {rep_data}")
    response_data_lt.append(result)
print(f"response_data_lt : {response_data_lt}")

testCase_sql_lt = get_sql_yaml_param(f'{current_file_name}SQL.yaml')
# print(f"testCase_sql_lt : {testCase_sql_lt}")
# Doris database date get
db = MySQLDB(prjectPlatfrom='NewProcessRegulation',getInfo='DorisDatabase')
print(f"db start status:{db}")

# 获取sql 查询结果字典
testCase_sql_result_dict = dict()
with db as mysql:
    for i in testCase_sql_lt:
        sql_lt = list()
        for ky,vl in i.items():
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
    print(f"testCase_sql_result_dict :{testCase_sql_result_dict}\n{len(testCase_sql_result_dict['testCase1'][0])}")
  # print(f"{type(testCase_sql_result_dict['testCase1'][0])}\n{testCase_sql_result_dict['testCase1'][0]}")

# 获取当前时间 %Y-%m
# print(f"repay_month is :{j_dict['repay_month']}  {type(j_dict['repay_month'])}")
now = DatetimeFormat.get_now_datetime()
now_ym = DatetimeFormat.time_str_change_datetime(now.strftime('%Y-%m'), format='%Y-%m')

#分析 sql 查询结果dict data
for  ky,vl  in testCase_sql_result_dict.items():
    # sql 查询结果有值判断，没有查询结果 返回空 元祖 () ;
    if vl[0] is not tuple():
        sql1_relt = vl
        print(f"sql1_relt is : {sql1_relt}")
        for i_lt in vl:
            for j_dict in i_lt:
                repay_amount = j_dict['repay_amount']
                in_ask_amount_month = j_dict['in_ask_amount_month']
                entrust_amount = j_dict['entrust_amount']
                repay_month = j_dict['repay_month']


                if repay_amount is not None and entrust_amount is not None and repay_month is not None:
                    repay_month_dt = DatetimeFormat.time_str_change_datetime(repay_month, format='%Y-%m')
                    if now_ym == repay_month_dt and in_ask_amount_month is not None:
                        # 回收率包含审查计算公式
                        recycle_rate_incloud_review_formula = (repay_amount + in_ask_amount_month) / entrust_amount * 100
                    else:
                        recycle_rate_incloud_review_formula = repay_amount / entrust_amount * 100
                        # if repay_amount is not None and entrust_amount is not None:
                    # 回收率不包含审查计算公式
                    recycle_rate_not_incloud_review_formula = repay_amount / entrust_amount * 100

                    j_dict['recycle_rate_incloud_review'] = Decimal(recycle_rate_incloud_review_formula).quantize(
                        Decimal('0.00'), rounding=ROUND_HALF_UP)
                    j_dict['recycle_rate_not_incloud_review'] = Decimal(
                        recycle_rate_not_incloud_review_formula).quantize(Decimal('0.00'), rounding=ROUND_HALF_UP)

                else:
                    j_dict['recycle_rate_incloud_review'] = None
                    j_dict['recycle_rate_not_incloud_review'] = None

                # Decimal 对象 转成 str 对象 存入 excel 文件中, 避免数据精度丢失
                j_dict['repay_amount'] = str(repay_amount)
                j_dict['in_ask_amount_month'] = str(in_ask_amount_month)
                j_dict['entrust_amount'] = str(entrust_amount)
                # print(f"j_dict['entrust_amount'] is {j_dict['entrust_amount']}")

                excel_list.append(j_dict)

    else:
        print(f"{current_file_name}SQL.yaml 文件 {ky} 下 sql 查询结果是 {vl}，请检查！！！")
# 获取到自己计算的
# print(f"new testCase_sql_result_dict is {testCase_sql_result_dict}")
print(f"excel_list  is :{excel_list}")

api_result_dit = dict()
for result_dict in response_data_lt:
    # 获取 sql 对应的单词 API response data
    rep_data_dict = result_dict.get('data', {})
    yaxis_lt = rep_data_dict.get('yaxis', [])
    series_lt = rep_data_dict.get('series', [])

# 将 API 获取 yaxis 数据放入 dict中
    for ya_dit in yaxis_lt:
        if ya_dit.get('name', str()) == "月委案":
            ya_data_lt_keys = ya_dit.get('data', list())
            for j, i in enumerate(ya_data_lt_keys):
                if type(i) is datetime.datetime:
                    break
                else:
                    i = i.split('委案')[0]
                    if '年' in i:
                        # stored_time = DatetimeFormat.time_str_change_datetime(i, '%y年%m月')
                        ya_data_lt_keys[j] = f"yaxis-{i}"
                    else:
                        i = now.strftime("%y年%m月")
                        # stored_time = DatetimeFormat.time_str_change_datetime(i, '%y年%m月')
                        ya_data_lt_keys[j] = f"yaxis-{i}"
        if ya_dit.get('name', str()) == "累计值":
            ya_data_lt_values = ya_dit.get('data', list())
    yaxis_dit = dict(zip(ya_data_lt_keys, ya_data_lt_values))
    print(f"yaxis_dit : {yaxis_dit}")
    api_result_dit.update(yaxis_dit)
    print(f"api_result_dit : {api_result_dit}")

    ser_init_dit =dict()
#获取 series 数据放入 dict中
    for ser_dit in series_lt:
        ky = ser_dit.get('name', str()).split('委案')[0]
        if '年' in ky:
            # stored_time = DatetimeFormat.time_str_change_datetime(i, '%y年%m月')
            ser_ky = f"series-{ky}"
        else:
            ky = now.strftime("%y年%m月")
            # stored_time = DatetimeFormat.time_str_change_datetime(i, '%y年%m月')
            ser_ky = f"series-{ky}"
        val_lt = ser_dit.get('dataCn', list())

        # 将 %y年%m月 格式化，推算连续月
        def parse_month(date_str):
            """解析 "25年12月" 格式，返回 (年, 月) 整数"""
            year_str, month_str = date_str.split('年')
            month = int(month_str.replace('月', ''))
            return int(year_str), month

        def format_month(year, month):
            """格式化为 "YY年MM月"（月份补零）"""
            return f"{year:02d}年{month:02d}月"

        def get_next_months(start_str, n):
            year, month = parse_month(start_str)
            # 将当前月份转换为从0开始的月份总数（年*12 + 月-1）
            start_total = year * 12 + (month - 1)
            months = []
            for i in range(n):
                total = start_total + i
                y = total // 12
                m = total % 12 + 1
                months.append(format_month(y, m))
            return months

        ym_date_lt = get_next_months(start_str=ky,n=len(val_lt))
        val_dit = dict(zip(ym_date_lt,val_lt))
        ser_init_dit[ser_ky] = val_dit

    print(f"ser_init_dit is :{ser_init_dit}")



# 对比结果写入 excel 文件
handler = ExcelHandler(f"{current_file_name}Result.xlsx")
handler.write(excel_list, sheet_name="阅批回收进度对比-近3月")

