# -*- coding: utf-8 -*-
from decimal import Decimal, ROUND_HALF_UP
from datetime import datetime, timedelta, time


import sys
from pathlib import Path
# 获取当前文件所在目录的父目录（即项目根目录）
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))



# a = 409904.64
# b = 943366.51
# c = 1201474192.75
# d = ((a+b)/b)*100
# e = a/c*100
# print(e)
# # print(f"d point value: {str(d).split('.')[1]}\n{len(str(d).split('.')[1])}")
# relt = round(e,2)
# print(relt)

# value = Decimal(e)
# print(value)
# print(f"value point values: {str(value).split('.')[1]}\n{len(str(value).split('.')[1])}")
# rounded = value.quantize(Decimal('0.00'), rounding=ROUND_HALF_UP)
# print(rounded)  # 输出: 3.14
# from regulatoryPlatformDataAnalysis.tools.paramsFormat import DatetimeFormat
# df = DatetimeFormat()
# now = df.get_now_datetime()
# now_time = df.time_str_change_datetime(now.strftime('%Y-%m'),'%Y-%m')
# stor_time_str = '2026-02'
# stor_time = df.time_str_change_datetime(stor_time_str,'%Y-%m')
# if now_time == stor_time:
#     print(f"now is {stor_time}  {type(stor_time)}")
import os
from regulatoryPlatformDataAnalysis.tools.getEnvVariable import get_result_path
path = get_result_path('test')
print(path+os.sep)
result_dict = {'entrust_batch': '2025-12', 'create_day': '2025-12', 'repay_month': '2025-12', 'repay_amount': Decimal('6208291.21')}
yaxis = [{'data':["25年12月委案", "26年1月委案", "2月委案"],'name':'月委案'},{'data':["0.24%", "0.18%", "0.02%"],'name':'累计值'}]
#
# for ya_dit in yaxis:
#     if ya_dit.get('name',str()) == "月委案":
#         ya_data_lt_keys = ya_dit.get('data',list())
#         # print(enumerate(ya_data_lt_keys))
#         for j,i in enumerate(ya_data_lt_keys) :
#             i = i.split('委案')[0]
#             if '年'  in i:
#                 stored_time = datetime.strptime(i, '%y年%m月')
#                 ya_data_lt_keys[j] = stored_time
#             else:
#                 now = datetime.now()
#                 i = now.strftime("%y年%m月")
#                 stored_time = datetime.strptime(i, '%年%m月')
#                 ya_data_lt_keys[j] = stored_time
#     if ya_dit.get('name', str()) == "累计值":
#         ya_data_lt_values = ya_dit.get('data', list())
#
# result = dict(zip(ya_data_lt_keys, ya_data_lt_values))
# result_dict.update(result)
# print(f"re_dit :{result_dict} {type(result_dict)}\n result : {result} {type(result)}\n 合并后: {result_dict}")


series = [{'name': "25年12月委案", 'data': [0.001493, 0.000877, 0.000147], 'dataCn': ["0.15%", "0.09%", "0.01%"]},
            {'name': "26年1月委案", 'data': [0.001445, 0.000369, -1], 'dataCn': ["0.14%", "0.04%", "-100.00%"]},
            {'name': "2月委案", 'data': [0.000273, -1, -1], 'dataCn': ["0.03%", "-100.00%", "-100.00%"]}
          ]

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


start = "25年12月"
result = get_next_months(start, 3)
print(result)










# now = datetime.now()
# time_str  = now.strftime("%y年%m月")
# time_str = ''
# stored_time = datetime.strptime(time_str, '%y年%m月')
# print(f"{time_str}\t{stored_time}")

# a = 2736384.59
# b= 1935134048.27
# c= a/b
#
# c_6= Decimal(c).quantize(Decimal('0.000000'), rounding=ROUND_HALF_UP)
# d = Decimal(c_6).quantize(Decimal('0.00'), rounding=ROUND_HALF_UP)
# print(f"{c}\n{c_6}\n{d}")
#
# a1=  sum([0.003357, 0.001414, 0.000148])
# b1 = sum([0.003357, 0.001414,0.000150])
# a1_2f = Decimal(a1).quantize(Decimal('0.000000'), rounding=ROUND_HALF_UP)
# b1_2f = Decimal(b1).quantize(Decimal('0.000000'), rounding=ROUND_HALF_UP)
#
# print(a1_2f,b1_2f)
#
#
# a2 = sum([3649205.96,460994.32])
# b2 = [1201592239.28,1201474192.75]
# c2 = a2/b2[1]
# c2_2f = Decimal(c2).quantize(Decimal('0.000000'), rounding=ROUND_HALF_UP)
# print(c2,c2_2f)
#
# excel_list = [{'monthTargetScoreToCorporate': Decimal('443170.000000000000000'), 'monthTargetScoreToCorporate_api': Decimal('443170.00'), 'monthTargetScoreToCorporate_api&monthTargetScoreToCorporate_sql': True}]

# from regulatoryPlatformDataAnalysis.tools.excelOperation import ExcelHandler
# 对比结果写入 excel 文件
# handler = ExcelHandler(f"testResult.xlsx")
# handler.write(excel_list, sheet_name="阅批回收进度对比-近3月")

# from newProcessLogin import Login
# # update .env file token
# Lg =Login()
# token = Lg.get_token()
# # print(f"updated token is: {token}")
#
#
# def calculate_complete_rate(data_lt:list) -> Decimal:
#     for seq,i  in enumerate(data_lt):
#         if i != list():
#             ccr = i[0]/i[1]*100
#             complete_rate = Decimal(ccr).quantize(Decimal('0.00'), rounding=ROUND_HALF_UP)
#             print(f"{seq}\t{complete_rate}%")
#             return complete_rate
#
# def calculate_complete_rate_print(data_lt:list) -> Decimal:
#     for seq,i  in enumerate(data_lt):
#         if i != list():
#             ccr = i[0]/i[1]*100
#             complete_rate = Decimal(ccr).quantize(Decimal('0.00'), rounding=ROUND_HALF_UP)
#             print(f"{seq}\t{complete_rate}%")
#             # return complete_rate
#
# def get_complete_rate(data_lt:list) -> Decimal:
#
#     if data_lt != list():
#         ccr = data_lt[0]/data_lt[1]*100
#         complete_rate = Decimal(ccr).quantize(Decimal('0.00'), rounding=ROUND_HALF_UP)
#         # print(f"{seq}\t{complete_rate}%")
#         return complete_rate
#
# # 环比完成率
# # 达成率环比=[（本期目标达成率 - 同期目标达成率）÷ 同期目标达成率] × 100%
# def calculate_complete_rate_YoY(cur_lt:list,last_lt:list):
#     cur_dit = enumerate(cur_lt)
#     last_dit = enumerate(last_lt)
#     for seq_i,i in cur_dit:
#         if i != list():
#             for seq_j,j in last_dit:
#                 if seq_i == seq_j:
#                     cur_rate = get_complete_rate(i)
#                     last_rate = get_complete_rate(j)
#                     if last_rate != list():
#                         complete_rate_YoY = (cur_rate-last_rate)/last_rate*100
#                         complete_rate_YoY = Decimal(complete_rate_YoY).quantize(Decimal('0.00'), rounding=ROUND_HALF_UP)
#                         print(f"{seq_i}\t{complete_rate_YoY}%")
#                     break
#                 else:
#                     continue
#         else:
#             continue
#
# print(f"{'='*20}集团-本月完成率{'='*20}\n")
# # 本月完成率  month_target_lt = [[完成分值，目标分值]]
# current_month_target_lt = [
#     [106917.58,986200.00],
#     [209776.23,184100.00]
# ]
# calculate_complete_rate_print(current_month_target_lt)
#
# print(f"\n{'='*20}集团-上月完成率{'='*20}\n")
# # 上月完成率  month_target_lt = [[完成分值，目标分值]]
# last_month_target_lt = [
#     [1189222.04,1147100.00],
#     [160037.22,210400.00]
# ]
# calculate_complete_rate_print(last_month_target_lt)
#
# print(f"\n{'='*20}集团-完成率环比{'='*20}\n")
# calculate_complete_rate_YoY(current_month_target_lt,last_month_target_lt)
#
#
#
# print(f"\n{'='*20}板块-本月完成率{'='*20}\n")
# # 本月完成率  month_target_lt = [[完成分值，目标分值]]
# current_month_target_lt = [
#     [72417.73,539322.64],
#     [209621.45,194929.98]
# ]
# calculate_complete_rate_print(current_month_target_lt)
#
# print(f"\n{'='*20}板块-上月完成率{'='*20}\n")
# # 上月完成率  month_target_lt = [[完成分值，目标分值]]
# last_month_target_lt = [
#     [184949.08,206102.59],
#     [184949.08,206102.59]
# ]
# calculate_complete_rate_print(last_month_target_lt)
#
# print(f"\n{'='*20}板块-完成率环比{'='*20}\n")
# calculate_complete_rate_YoY(current_month_target_lt,last_month_target_lt)
#
#
# print(f"\n{'='*20}区域-本月完成率{'='*20}\n")
# # 本月完成率  month_target_lt = [[完成分值，目标分值]]
# current_month_target_lt = [
#     [33265.58,94008.00],
#     [929.72,871.00]
# ]
# calculate_complete_rate_print(current_month_target_lt)
#
# print(f"\n{'='*20}区域-上月完成率{'='*20}\n")
# # 上月完成率  month_target_lt = [[完成分值，目标分值]]
# last_month_target_lt = [
#     [1234.00,99472.00],
#     [524.57,720.00]
# ]
# calculate_complete_rate_print(last_month_target_lt)
#
# print(f"\n{'='*20}区域-完成率环比{'='*20}\n")
# calculate_complete_rate_YoY(current_month_target_lt,last_month_target_lt)

a = 94008.00
b = 14857.51
c = b/a*100
print(f"{c}")

from allpairspy import AllPairs
M = ['M1','M2','M3']
D = ['D1','D2','D3']
U = ['U1','U2','U3']
parameters = [M,D,U]
# print("PAIRWISE:")
# for i, pairs in enumerate(AllPairs(parameters)):
#     print("|{}|{}|{}|{}|".format(i, *pairs))

from allpairspy import AllPairs
def get_arrays(*values):
    r = []
    for v in values:
        r.append(range(v))
    return r
def is_valid_combination(row):
    n = len(row)
    if n > 1:
        # 假设指标 1 是埋点事件，维度 1 为事件变量
        if 1 == row[0] and 1 != row[1]:
            return False
    if n > 3:
        # 假设指标 1 是埋点事件，过滤条件中有 6 个是埋点事件相关
        if 1 == row[0] and row[3] < 6:
            return False
    return True
# print(list(AllPairs(get_arrays(23,9,7,55,14,4,5))))

#
# M = ['M1','M2','M3']
# D = ['D1','D2','D3']
# U = ['U1','U2','U3']
# F = ['F1','F2','F3','F4']
# parameters = [M,D,U,F]
# print("PAIRWISE:")
# for i, pairs in enumerate(AllPairs(parameters,n=2)):
#     print("|{}|{}|{}|{}|{}|".format(i, *pairs))
# print("3-WISE:")
# for i, pairs in enumerate(AllPairs(parameters,n=3)):
#     print("|{}|{}|{}|{}|{}|".format(i, *pairs))


from gmssl import sm4
import base64

def sm4_encrypt(plaintext,key=b"1024lab__1024lab"):
    # 1. 定义 16 字节密钥
    key = key  # 16 字节
    # 2. 创建 SM4 加密对象，设为 ECB 模式
    crypt_sm4 = sm4.CryptSM4()
    crypt_sm4.set_key(key, sm4.SM4_ENCRYPT)

    # 3. 准备要加密的明文（字符串）
    plaintext = plaintext
    plaintext_bytes = plaintext.encode('utf-8')

    # 4. PKCS7 填充：填充到 16 字节的倍数
    pad_len = 16 - (len(plaintext_bytes) % 16)
    plaintext_padded = plaintext_bytes + bytes([pad_len] * pad_len)

    # 5. 执行 SM4 加密
    cipher_bytes = crypt_sm4.crypt_ecb(plaintext_padded)

    # 6. 将加密结果转换为十六进制字符串
    cipher_hex = cipher_bytes.hex()

    # 7. 对十六进制字符串进行 Base64 编码
    cipher_b64 = base64.b64encode(cipher_hex.encode('utf-8')).decode('utf-8')
    print(f"加密后 Base64 输出：{cipher_b64}\n{len(cipher_b64)}" )
    return cipher_b64

cipher_b64 = sm4_encrypt(plaintext='cbf123456.')
def sm4_decrypt(cipher_b64:str,key=b"1024lab__1024lab")->str:
    # 1. 定义与加密时相同的 16 字节密钥
    key = key
    crypt_sm4 = sm4.CryptSM4()
    crypt_sm4.set_key(key, sm4.SM4_DECRYPT)

    # 2. 待解密的 Base64 字符串（即加密后的输出）
    cipher_b64 = cipher_b64
    # 3. Base64 解码得到十六进制字符串
    cipher_hex = base64.b64decode(cipher_b64).decode('utf-8')
    # 4. 将十六进制字符串还原为密文字节
    cipher_bytes = bytes.fromhex(cipher_hex)

    # 5. 执行 SM4 解密（ECB 模式）
    plaintext_padded = crypt_sm4.crypt_ecb(cipher_bytes)

    # 6. 去除 PKCS7 填充
    pad_len = plaintext_padded[-1]
    plaintext_bytes = plaintext_padded[:-pad_len]
    print(f"plaintext_padded is : {plaintext_padded}\tpad_len is : {pad_len}\tplaintext_bytes is : {plaintext_bytes}")
    plaintext = plaintext_bytes.decode('utf-8')
    print("解密后明文：", plaintext)
# sm4_decrypt(cipher_b64=cipher_b64)

import time
time_str = time.strftime("%Y%m%d_%H%M%S", time.localtime())

print(f"time_str {time_str}")

file_name = "LookDataPlay"
print(f"{file_name[:8]}_")