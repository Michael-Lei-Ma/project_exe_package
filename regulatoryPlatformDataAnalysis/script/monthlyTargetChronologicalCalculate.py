# -*- coding: utf-8 -*-
from tokenize import group

# from newProcessLogin import Login
from decimal import Decimal, ROUND_HALF_UP
from datetime import datetime, timedelta, time
from regulatoryPlatformDataAnalysis.tools.paramsFormat import GetWorkdaysInfo,GetNaturalDaysInfo


def calculate_complete_rate_print(data_lt:list) -> Decimal:
    '''
        : 计算达成率，计算公式--
            达成率= 完成分值/目标分值
        params:
            data_lt : [完成分值，目标分值] 数据对list ;
    '''

    for seq,i  in enumerate(data_lt):
        if i != list():
            if i[0] != 0.00 and i[1] != 0.00:
                ccr = i[0]/i[1]*100
                complete_rate = Decimal(ccr).quantize(Decimal('0.00'), rounding=ROUND_HALF_UP)
            elif i[0] == 0.00 or i[1] == 0.00:
                complete_rate = Decimal(0.00).quantize(Decimal('0.00'), rounding=ROUND_HALF_UP)
            else:
                complete_rate = None
            print(f"{seq}\t{complete_rate}%")
            # return complete_rate

def get_complete_rate(data_lt:list) -> Decimal:
    '''
        : 计算达成率，计算公式--
            达成率= 完成分值/目标分值
        params:
            data_lt : [完成分值，目标分值] 数据对list ;
        return:
            complete_rate: 返回 Decimal object ,小数点精度 0.01 ;
    '''

    if data_lt != list():
        if data_lt[0] != 0.00 and data_lt[1] != 0.00:
            ccr = data_lt[0]/data_lt[1]*100
            complete_rate = Decimal(ccr).quantize(Decimal('0.00'), rounding=ROUND_HALF_UP)
            # print(f"{seq}\t{complete_rate}%")
        elif data_lt[0] == 0.00 or data_lt[1] == 0.00:
            complete_rate = Decimal(0.00).quantize(Decimal('0.00'), rounding=ROUND_HALF_UP)
        else:
            complete_rate = None

    return complete_rate

def chronology_target_score(month_target_score_lt:list,month_total_workdays:int,current_count_workdays:int) -> Decimal:
    '''
         : 计算序时应答目标分值，计算公式--
             序时应达 = 月目标分值 ÷ 工作天数 × 当前工作天数
         params:

     '''
    for seq,month_target_score in enumerate(month_target_score_lt):
        chro_target_score = month_target_score / month_total_workdays * current_count_workdays
        month_target_score_lt[seq] = chro_target_score
        # chro_target_score = Decimal(chro_target_score).quantize(Decimal('0.00'), rounding=ROUND_HALF_UP)
    return month_target_score_lt


def calculate_complete_rate_YoY(cur_lt:list,last_lt:list):
    '''
        : 计算环比达成率，计算公式--
            达成率环比=[（本期目标达成率 - 同期目标达成率）÷ 同期目标达成率] × 100%
        params:
            cur_lt : 筛选时间所在当前月 [完成分值，目标分值] 数据对list ;
            last_lt : 筛选时间所在当前月的上个月 [完成分值，目标分值] 数据对list ;
    '''
    cur_dit = enumerate(cur_lt)
    last_dit = enumerate(last_lt)
    for seq_i,i in cur_dit:
        if i != list():
            for seq_j,j in last_dit:
                if j != list():
                    if seq_i == seq_j:
                        cur_rate = get_complete_rate(i)
                        last_rate = get_complete_rate(j)
                        if cur_rate != 0.00 and last_rate != 0.00:
                            complete_rate_YoY = (cur_rate-last_rate)/last_rate*100
                            complete_rate_YoY = Decimal(complete_rate_YoY).quantize(Decimal('0.00'), rounding=ROUND_HALF_UP)
                            print(f"{seq_i}\t{complete_rate_YoY}%")
                            break
                        elif cur_rate == 0.00 or last_rate == 0.00:
                            complete_rate_YoY = Decimal(0.00).quantize(Decimal('0.00'), rounding=ROUND_HALF_UP)
                            print(f"{seq_i}\t{complete_rate_YoY}%")
                            break
                        else:
                            pass
                    else:
                        break
                else:
                    continue
        else:
            continue


def monthly_target_calculate():
    '''
        : 月度目标, 集团、板块、区域 不同权限账号数据计算及查看 ;
    '''
    print(f"{'='*20}集团-本月完成率{'='*20}\n")
    # 本月完成率  month_target_lt = [[完成分值, 目标分值]]
    current_month_target_lt = [
        [620274.11,490000.00]
    ]
    calculate_complete_rate_print(current_month_target_lt)

    print(f"\n{'='*20}集团-上月完成率{'='*20}\n")
    # 上月完成率  month_target_lt = [[完成分值, 目标分值]]
    last_month_target_lt = [
        [1189222.04,1147100.00],
        [160037.22,210400.00]
    ]
    calculate_complete_rate_print(last_month_target_lt)

    print(f"\n{'='*20}集团-完成率环比{'='*20}\n")
    calculate_complete_rate_YoY(current_month_target_lt,last_month_target_lt)



    print(f"\n{'='*20}板块-本月完成率{'='*20}\n")
    # 本月完成率  month_target_lt = [[完成分值, 目标分值]]
    current_month_target_lt = [
        [72417.73,539322.64],
        [209621.45,194929.98]
    ]
    calculate_complete_rate_print(current_month_target_lt)

    print(f"\n{'='*20}板块-上月完成率{'='*20}\n")
    # 上月完成率  month_target_lt = [[完成分值, 目标分值]]
    last_month_target_lt = [
        [184949.08,206102.59],
        [184949.08,206102.59]
    ]
    calculate_complete_rate_print(last_month_target_lt)

    print(f"\n{'='*20}板块-完成率环比{'='*20}\n")
    calculate_complete_rate_YoY(current_month_target_lt,last_month_target_lt)


    print(f"\n{'='*20}区域-本月完成率{'='*20}\n")
    # 本月完成率  month_target_lt = [[完成分值, 目标分值]]
    current_month_target_lt = [
        [33265.58,94008.00],
        [929.72,871.00],
        []
    ]
    calculate_complete_rate_print(current_month_target_lt)

    print(f"\n{'='*20}区域-上月完成率{'='*20}\n")
    # 上月完成率  month_target_lt = [[完成分值, 目标分值]]
    last_month_target_lt = [
        [1234.00,99472.00],
        [524.57,720.00],
        [],
        []
    ]
    calculate_complete_rate_print(last_month_target_lt)

    print(f"\n{'='*20}区域-完成率环比{'='*20}\n")
    calculate_complete_rate_YoY(current_month_target_lt,last_month_target_lt)

def monthly_chronological_calculate():
    '''
        : 月度序时, 集团、板块、区域 不同权限账号数据计算及查看 ;
    '''
    print(f"{'='*20}集团-本月-序时-完成率{'='*20}\n")
    # 本月完成率  month_target_lt = [[序时已达, 序时应答]]

    # 获取法定工作时间
    group_date_dit =GetWorkdaysInfo.get_previous_month_info('2026-03-01')
    print(f"group_date_dit : {group_date_dit}")
    group_month_total_workdays = group_date_dit.get('previous_day_month_total_workdays',0)
    group_month_already_workdays = group_date_dit.get('previous_workdays_this_month',0)

    group_month_target_score = [490000.00]
    group_month_chro_target_score_lt = chronology_target_score(month_target_score_lt=group_month_target_score,month_total_workdays=group_month_total_workdays,
                            current_count_workdays=group_month_already_workdays)
    print(f"group_last_month_chro_target_score_lt is : {group_month_chro_target_score_lt} ")
    group_current_month_target_lt = [
        [620274.11,group_month_chro_target_score_lt[0]]
    ]
    calculate_complete_rate_print(group_current_month_target_lt)

    print(f"\n{'='*20}集团-上月-序时-完成率{'='*20}\n")
    # 上月完成率  month_target_lt = [[序时已达, 序时应答]]
    # last_month_chro_target_score  = month_target_score / month_total_workdays * current_count_workdays
    group_last_month_total_workdays = group_date_dit.get('actual_workdays_last_month',0)
    group_last_month_target_date = group_date_dit.get('last_month_target_date',0)
    group_last_month_target_score = [560000.00]
    group_last_month_chro_target_score_lt = chronology_target_score(month_target_score_lt=group_last_month_target_score,month_total_workdays=group_last_month_total_workdays,
                            current_count_workdays=group_month_already_workdays)
    print(f"group_last_month_chro_target_score_lt is : {group_last_month_chro_target_score_lt}\t group_last_month_target_date is : {group_last_month_target_date}")

    group_last_month_target_lt = [
        [382736.76,group_last_month_chro_target_score_lt[0]]
    ]
    calculate_complete_rate_print(group_last_month_target_lt)

    print(f"\n{'='*20}集团-序时-完成率环比{'='*20}\n")
    calculate_complete_rate_YoY(group_current_month_target_lt,group_last_month_target_lt)


    print(f"{'='*20}板块-本月-序时-完成率{'='*20}\n")
    # 本月完成率  month_target_lt = [[序时已达, 序时应答]]

    # 获取自然日工作时间
    plate_date_dit =GetNaturalDaysInfo.calculate_natural_day_metrics('2026-02-26')
    print(f"plate_date_dit : {plate_date_dit}")
    plate_month_total_workdays = plate_date_dit.get('prev_month_total_days',0)
    plate_month_already_workdays = plate_date_dit.get('prev_month_worked_days',0)

    plate_month_target_score = [194929.98,194929.98]
    plate_month_chro_target_score_lt = chronology_target_score(month_target_score_lt=plate_month_target_score,month_total_workdays=plate_month_total_workdays,
                            current_count_workdays=plate_month_already_workdays)
    print(f"plate_month_chro_target_score_lt is : {plate_month_chro_target_score_lt} ")
    plate_current_month_target_lt = [
        [78096.45,plate_month_chro_target_score_lt[0]],
        [131005.44,plate_month_chro_target_score_lt[1]]
    ]
    calculate_complete_rate_print(plate_current_month_target_lt)

    print(f"\n{'='*20}板块-上月-序时-完成率{'='*20}\n")
    # 上月完成率  month_target_lt = [[序时已达, 序时应答]]
    # last_month_chro_target_score  = month_target_score / month_total_workdays * current_count_workdays
    plate_last_month_total_workdays = plate_date_dit.get('last_month_total_days',0)
    plate_last_month_target_date = plate_date_dit.get('last_month_corresponding_date',0)
    plate_last_month_target_score = [206102.59,206102.59]
    plate_last_month_chro_target_score_lt = chronology_target_score(month_target_score_lt=plate_last_month_target_score,month_total_workdays=plate_last_month_total_workdays,
                            current_count_workdays=plate_month_already_workdays)
    print(f"plate_last_month_chro_target_score_lt is : {plate_last_month_chro_target_score_lt}\t plate_last_month_target_date is : {plate_last_month_target_date}")

    plate_last_month_target_lt = [
        [184949.08,plate_last_month_chro_target_score_lt[0]],
        [159917.70,plate_last_month_chro_target_score_lt[1]]
    ]
    calculate_complete_rate_print(plate_last_month_target_lt)

    print(f"\n{'='*20}板块-序时-完成率环比{'='*20}\n")
    calculate_complete_rate_YoY(plate_current_month_target_lt,plate_last_month_target_lt)

    print(f"\n{'='*20}板块-序时-应达集团{'='*20}\n")
    plate_group_month_target_score = [184100.00]
    plate_group_month_chro_target_score_lt = chronology_target_score(month_target_score_lt=plate_group_month_target_score,month_total_workdays=plate_month_total_workdays,
                            current_count_workdays=plate_month_already_workdays)
    print(plate_group_month_chro_target_score_lt)

    print(f"\n{'='*20}板块-序时-应达区域{'='*20}\n")
    plate_region_month_target_score = [558504.50]
    plate_region_month_chro_target_score_lt = chronology_target_score(month_target_score_lt=plate_region_month_target_score,month_total_workdays=plate_month_total_workdays,
                            current_count_workdays=plate_month_already_workdays)
    print(plate_region_month_chro_target_score_lt)

    print(f"{'=' * 20}区域-本月-序时-完成率{'=' * 20}\n")
    # 本月完成率  month_target_lt = [[序时已达, 序时应答]]

    # 获取自然日工作时间
    region_date_dit = GetNaturalDaysInfo.calculate_natural_day_metrics('2026-02-26')
    print(f"region_date_dit : {region_date_dit}")
    region_month_total_workdays = region_date_dit.get('prev_month_total_days', 0)
    region_month_already_workdays = region_date_dit.get('prev_month_worked_days', 0)

    region_month_target_score_lt = [94008.00,94008.00,871.00]
    region_month_chro_target_score_lt = chronology_target_score(month_target_score_lt=region_month_target_score_lt,
                                                               month_total_workdays=region_month_total_workdays,
                                                               current_count_workdays=region_month_already_workdays)
    print(f"region_month_chro_target_score_lt is : {region_month_chro_target_score_lt} ")
    region_current_month_target_lt = [
        [14857.51, region_month_target_score_lt[0]],
        [17715.14, region_month_target_score_lt[1]],
        [580.70,region_month_target_score_lt[2]]
    ]
    calculate_complete_rate_print(region_current_month_target_lt)

    print(f"\n{'='*20}区域-上月-序时-完成率{'='*20}\n")
    # 上月完成率  month_target_lt = [[序时已达, 序时应答]]
    # last_month_chro_target_score  = month_target_score / month_total_workdays * current_count_workdays
    region_last_month_total_workdays = region_date_dit.get('last_month_total_days',0)
    region_last_month_target_date = region_date_dit.get('last_month_corresponding_date',0)
    region_last_month_target_score_lt = [99472.00,99472.00,720.00]
    region_last_month_chro_target_score_lt = chronology_target_score(month_target_score_lt=region_last_month_target_score_lt,month_total_workdays=region_last_month_total_workdays,
                            current_count_workdays=region_month_already_workdays)
    print(f"region_last_month_chro_target_score_lt is : {region_last_month_chro_target_score_lt}\t region_last_month_target_date is : {region_last_month_target_date}")

    region_last_month_target_lt = [
        [26929.46,region_last_month_chro_target_score_lt[0]],
        [24244.93,region_last_month_chro_target_score_lt[1]],
        [454.06,region_last_month_chro_target_score_lt[2]]
    ]
    calculate_complete_rate_print(region_last_month_target_lt)

    print(f"\n{'='*20}区域-序时-完成率环比{'='*20}\n")
    calculate_complete_rate_YoY(region_current_month_target_lt,region_last_month_target_lt)

    print(f"\n{'='*20}区域-序时-应达集团{'='*20}\n")
    region_group_month_target_score = [28910.00,28910.00,0]
    region_group_month_chro_target_score_lt = chronology_target_score(month_target_score_lt=region_group_month_target_score,
                                                               month_total_workdays=region_month_total_workdays,
                                                               current_count_workdays=region_month_already_workdays)
    print(region_group_month_chro_target_score_lt)

    print(f"\n{'='*20}板块-序时-应达区域{'='*20}\n")
    region_plate_month_target_score = [31174.60,31174.60,0]
    region_plate_month_chro_target_score_lt = chronology_target_score(month_target_score_lt=region_plate_month_target_score,
                                                               month_total_workdays=region_month_total_workdays,
                                                               current_count_workdays=region_month_already_workdays)
    print(region_plate_month_chro_target_score_lt)


if __name__ == '__main__':
    monthly_target_calculate()
    monthly_chronological_calculate()