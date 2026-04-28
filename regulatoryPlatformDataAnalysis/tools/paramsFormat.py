from datetime import datetime, timedelta, time
from datetime import date, timedelta
import chinese_calendar
import calendar

class DatetimeFormat:
    @classmethod
    def time_str_change_datetime(cls,time_str:str,format:str = "%Y-%m-%d %H:%M:%S" )-> datetime:
        '''
            : 将时间 time str 转换成 datetime object
            params:
                time_str: 默认格式是 %Y-%m-%d %H:%M:%S 的时间字符串 ;
            return: 解析成功返回 datetime object  ,解析失败返回 None ;

        '''
        try:
            stored_time = datetime.strptime(time_str,format)
            return stored_time
            print(f"\n存储时间: {stored_time.strftime('%Y-%m-%d %H:%M:%S')}")
        except ValueError as e:
            print(f"时间解析失败: {e}")
            return

    @staticmethod
    def get_yesterday_today_datetime()->datetime:
        # 1. 获取当前时间
        now = datetime.now()
        # 2. 构建对比的时间边界
        # 获取今天的日期（不含时间） %Y-%m-%d
        today_date = now.date()

        # 构建今天 23:59:59
        today_end = datetime.combine(today_date, time.max)
        # time.max 等价于 23:59:59.999999，我们精确到秒
        today_end = today_end.replace(microsecond=0)

        # 构建前一天 23:59:59
        yesterday_date = today_date - timedelta(days=1)
        yesterday_end = datetime.combine(yesterday_date, time.max)
        yesterday_end = yesterday_end.replace(microsecond=0)

        # print(f"前一天 23:59:59: {yesterday_end.strftime('%Y-%m-%d %H:%M:%S')}")
        # print(f"今天 23:59:59: {today_end.strftime('%Y-%m-%d %H:%M:%S')}")
        return yesterday_end,today_end

    @staticmethod
    def get_now_datetime():
        # 1. 获取当前时间
        now = datetime.now()
        # print(f"当前时间（完整）: {now}")
        # print(f"当前时间（格式化）: {now.strftime('%Y-%m-%d %H:%M:%S')}")
        # print(f"当前时间（年月日）: {now.strftime('%Y年%m月%d日')}")
        # print(f"当前时间（时分秒）: {now.strftime('%H:%M:%S')}")
        return now

    def time_range_comparison(self,token_valid_period:str,format="%Y-%m-%d %H:%M:%S") -> bool:
        """
            : 对比当前时间是否在--【前一天 23:59:59】 < 当前时间 < 【今天 23:59:59】
            params:
                token_valid_period: 从config文件夹下的 .env 文件获取值 , login 获取的token 有效期;
        """

        # 1. 获取当前时间
        now = datetime.now()
        # print("=" * 50)
        # print("当前时间详细信息：")
        # print(f"当前时间（完整）: {now}")
        # print(f"当前时间（格式化）: {now.strftime('%Y-%m-%d %H:%M:%S')}")
        # print(f"当前时间（年月日）: {now.strftime('%Y年%m月%d日')}")
        # print(f"当前时间（时分秒）: {now.strftime('%H:%M:%S')}")

        # 2. 构建对比的时间边界
        # 获取今天的日期（不含时间）
        today_date = now.date()

        # 构建今天 23:59:59
        today_end = datetime.combine(today_date, time.max)
        # time.max 等价于 23:59:59.999999，我们精确到秒
        today_end = today_end.replace(microsecond=0)

        # 构建前一天 23:59:59
        yesterday_date = today_date - timedelta(days=1)
        yesterday_end = datetime.combine(yesterday_date, time.max)
        yesterday_end = yesterday_end.replace(microsecond=0)

        # print("\n" + "=" * 50)
        # print("对比时间边界：")
        # print(f"前一天 23:59:59: {yesterday_end.strftime('%Y-%m-%d %H:%M:%S')}")
        # print(f"今天 23:59:59: {today_end.strftime('%Y-%m-%d %H:%M:%S')}")

        # 3. 模拟从数据库读取的存储时间
        # 这里假设存储的时间字符串格式为 "%Y-%m-%d %H:%M:%S"
        # stored_time_str = "2026-02-13 15:30:00"  # 示例存储时间

        try:
            stored_time = datetime.strptime(token_valid_period, format)
            print(f"\n存储时间: {stored_time.strftime(format)}")
        except ValueError as e:
            print(f"时间解析失败: {e}")
            return

        # 4. 执行对比
        print("\n" + "=" * 50)
        print("对比结果：")

        # 判断存储时间是否在指定范围内
        if yesterday_end < stored_time < today_end:
            # print(f"✓ 存储时间在范围内：")
            # print(f"  前一天 23:59:59 < {stored_time.strftime('%Y-%m-%d %H:%M:%S')} < 今天 23:59:59")
            #
            # # 计算与时间边界的差距
            # diff_to_yesterday = stored_time - yesterday_end
            # diff_to_today = today_end - stored_time
            #
            # print(f"\n详细时间差：")
            # print(f"  距离前一天 23:59:59 过了: {format_timedelta(diff_to_yesterday)}")
            # print(f"  距离今天 23:59:59 还剩: {format_timedelta(diff_to_today)}")
            return True

        else:
            print(f"✗ 存储时间不在范围内")
            if stored_time <= yesterday_end:
                # print(f"  原因：时间 <= 前一天 23:59:59")
                # diff = yesterday_end - stored_time
                # print(f"  早了: {format_timedelta(diff)}")
                return False
            elif stored_time >= today_end:
                # print(f"  原因：时间 >= 今天 23:59:59")
                # diff = stored_time - today_end
                # print(f"  晚了: {format_timedelta(diff)}")
                return False

    def format_timedelta(self,td):
        """格式化时间差为易读字符串"""
        total_seconds = int(td.total_seconds())

        if total_seconds < 0:
            total_seconds = abs(total_seconds)
            prefix = "-"
        else:
            prefix = ""

        days = total_seconds // 86400
        hours = (total_seconds % 86400) // 3600
        minutes = (total_seconds % 3600) // 60
        seconds = total_seconds % 60

        parts = []
        if days > 0:
            parts.append(f"{days}天")
        if hours > 0:
            parts.append(f"{hours}小时")
        if minutes > 0:
            parts.append(f"{minutes}分钟")
        if seconds > 0 or not parts:
            parts.append(f"{seconds}秒")

        return f"{prefix}{''.join(parts)}"

class GetWorkdaysInfo:

    @classmethod
    def count_workdays(cls,start_date, end_date):
        """
        统计从 start_date 到 end_date（包含两端）之间的法定工作日数量
        使用 chinese_calendar.is_workday 判断（自动考虑法定节假日和调休）
        """
        count = 0
        current = start_date
        while current <= end_date:
            if chinese_calendar.is_workday(current):
                count += 1
            current += timedelta(days=1)
        return count
    @classmethod
    def get_date_by_workday_count(cls,year, month, target_count:int)->date:
        """
        从指定年月的第一天开始，累计法定工作日达到 target_count 时的日期。
        若 target_count == 0，直接返回当月第一天。
        若累计到当月最后一天仍未达到 target_count，则返回当月最后一天。
        """
        first_day = date(year, month, 1)
        if target_count == 0:
            return first_day

        # 获取当月最后一天
        if month == 12:
            last_day = date(year + 1, 1, 1) - timedelta(days=1)
        else:
            last_day = date(year, month + 1, 1) - timedelta(days=1)

        current = first_day
        count = 0
        while current <= last_day:
            if chinese_calendar.is_workday(current):
                count += 1
            if count == target_count:
                return current
            current += timedelta(days=1)

        # 如果循环结束仍未达到 target_count，返回当月最后一天
        return last_day
    @classmethod
    def get_previous_month_info(cls,reference_date):
        """
        根据指定的参考日期，计算相关信息：
        1. 参考日期的前一天
        2. 参考日期所在月份截至前一天的工作日数量
        3. 上个月从1号开始累计相同工作日数量的日期
        """
        if isinstance(reference_date,str):
            reference_date = datetime.strptime(reference_date, "%Y-%m-%d").date()
        elif isinstance(reference_date,date):
            # print(f"reference_date type is : {type(reference_date)}")
            pass
        # 参考日期的前一天
        previous_day = reference_date - timedelta(days=1)

        # 参考日期所在月份的第一天
        current_first = date(reference_date.year, reference_date.month, 1)

        #参考日期,前一天所在月份的第一天
        previous_first = date(previous_day.year, previous_day.month, 1)

        # 计算本月截至前一天（含前一天）的法定工作日数量
        current_workdays_this_month = cls.count_workdays(current_first, previous_day)
        # 计算前一天所在月第一天至前一天（含前一天）的法定工作日数量
        previous_workdays_this_month = cls.count_workdays(previous_first, previous_day)


        previous_day_year = previous_day.year
        previous_day_month = previous_day.month
        # 获取前一天所在月实际总工作日数用于判断
        if previous_day_month == 12:
            previous_day_month_last_day = date(previous_day_year + 1, 1, 1) - timedelta(days=1)
        else:
            previous_day_month_last_day = date(previous_day_year, previous_day_month + 1, 1) - timedelta(days=1)
        # 计算前一天所在月总的法定工作日数量
        previous_day_month_total_workdays= cls.count_workdays(previous_first, previous_day_month_last_day)


        # 计算上个月的年月
        if previous_day.month == 1:
            last_year = previous_day.year - 1
            last_month = 12
        else:
            last_year = previous_day.year
            last_month = previous_day.month - 1

        # 查找上个月对应的工作日累计日期
        last_month_target_date = cls.get_date_by_workday_count(last_year, last_month, previous_workdays_this_month)

        # 获取上月实际总工作日数用于判断
        if last_month == 12:
            last_month_last_day = date(last_year + 1, 1, 1) - timedelta(days=1)
        else:
            last_month_last_day = date(last_year, last_month + 1, 1) - timedelta(days=1)

        # last month actual total workdays
        actual_workdays_last_month = cls.count_workdays(
            date(last_year, last_month, 1),
            last_month_last_day
        )

        return {
            'reference_date': reference_date, #指定日期
            'previous_day': previous_day, #前一天日期
            'previous_month_first_day': previous_first, #前一天所在月第一天日期
            'previous_day_month_total_workdays': previous_day_month_total_workdays,  #前一天所在月的实际法定总工作日数
            'previous_workdays_this_month': previous_workdays_this_month , # 前一天所在月截至前一天日期的法定工作日数量
            'last_year': last_year, #前一天所在月的上个月，所在年
            'last_month': last_month, #前一天所在月的上个月，所在月
            'last_month_target_date': last_month_target_date, #前一天所在月的上个月，目标日期
            'actual_workdays_last_month': actual_workdays_last_month #前一天所在月的上个月实际法定总工作日数
        }

    # 获取详细结果描述
    @classmethod
    def main(cls,specified_date=date.today()):
        # 可以指定任意日期
        # 示例1：使用今天
        # specified_date = date.today()

        # 示例2：使用特定日期
        # specified_date = date(2026, 3, 15)
        # specified_date = date(2024, 2, 1)

        result = cls.get_previous_month_info(specified_date)

        print(f"指定日期：{result['reference_date']}")
        print(f"前一天：{result['previous_day']}")
        print(f"前一天月第一天：{result['previous_month_first_day']}")
        print(f"前一天所在月实际法定总工作日数量：{result['previous_day_month_total_workdays']}")
        print(f"前一天月截至前一天（{result['previous_day']}）的法定工作日数量：{result['previous_workdays_this_month']}")
        print(f"前一天月上月开始日：{result['last_year']}-{result['last_month']:02d}")
        print(f"前一天月上月实际法定总工作日数：{result['actual_workdays_last_month']}")

        if result['previous_workdays_this_month'] > result['actual_workdays_last_month']:
            print(
                f"（注：本月工作日数量 {result['previous_workdays_this_month']} 超过上月总工作日数 {result['actual_workdays_last_month']}，已返回上月最后一天）")

        print(f"前一天月上月从 01 日开始累计 {result['previous_workdays_this_month']} 个法定工作日的对应日期是：{result['last_month_target_date']}")

    # 获取部分信息结果描述
    @classmethod
    def get_target_date_for_query(cls,specified_date):
        """
        供外部调用的函数，直接返回上个月对应的目标日期
        """
        result = cls.get_previous_month_info(specified_date)
        # print(f"{result}")
        return {
            'previous_workdays_this_month':result['previous_workdays_this_month'],
            'last_month_target_date':result['last_month_target_date']
        }

class GetNaturalDaysInfo:
    from datetime import date, timedelta
    import calendar
    @classmethod
    def calculate_natural_day_metrics(cls,reference_date=date.today())->dict:
        """
        按照自然日规则，计算指定时间相关的日期指标。

        参数:
            reference_date (date): 指定的参考日期

        返回:
            dict: 包含以下键的字典：
                - reference_date: 原指定日期
                - prev_date: 前一天日期
                - prev_month_total_days: 前一天所在月的总天数
                - prev_month_worked_days: 前一天所在月截止到前一天已过的天数（含当天）
                - prev_month_remaining_days: 前一天所在月剩余天数（不含当天）
                - last_month_corresponding_date: 前一个月对应的已工作日期（基于相同天数）
                - last_month_total_days: 前一个月的总天数
                - last_month_worked_days: 前一个月截止到对应日期的已过天数
                - last_month_remaining_days: 前一个月对应日期之后的剩余天数
        """
        if isinstance(reference_date,str):
            reference_date = datetime.strptime(reference_date, "%Y-%m-%d").date()
        elif isinstance(reference_date,date):
            # print(f"reference_date type is : {type(reference_date)}")
            pass
        # 1. 前一天
        prev_date = reference_date - timedelta(days=1)

        # 前一天所在年月
        prev_year = prev_date.year
        prev_month = prev_date.month

        # 2. 前一天所在月的总天数
        prev_month_total_days = calendar.monthrange(prev_year, prev_month)[1]

        # 3. 前一天所在月截止到前一天已过的天数（自然日，从1号到当天）
        prev_month_worked_days = prev_date.day

        # 4. 前一天所在月剩余天数
        prev_month_remaining_days = prev_month_total_days - prev_date.day

        # 5. 计算上个月的年月
        if prev_month == 1:
            last_year = prev_year - 1
            last_month = 12
        else:
            last_year = prev_year
            last_month = prev_month - 1

        # 上个月的总天数
        last_month_total_days = calendar.monthrange(last_year, last_month)[1]

        # 6. 上个月对应的已工作日期（按相同天数）
        #    从上个月1号开始，往后数 prev_month_worked_days 天（包含1号）
        #    如果天数超出上个月总天数，则取上个月最后一天
        target_day = min(prev_month_worked_days, last_month_total_days)
        last_month_corresponding_date = date(last_year, last_month, target_day)

        # 7. 上个月截止到对应日期的已过天数（自然日）
        last_month_worked_days = target_day

        # 8. 上个月对应日期之后的剩余天数
        last_month_remaining_days = last_month_total_days - target_day

        # 组织结果字典
        result = {
            'reference_date': reference_date,
            'prev_date': prev_date,
            'prev_month_total_days': prev_month_total_days,
            'prev_month_worked_days': prev_month_worked_days,
            'prev_month_remaining_days': prev_month_remaining_days,
            'last_month_corresponding_date': last_month_corresponding_date,
            'last_month_total_days': last_month_total_days,
            'last_month_worked_days': last_month_worked_days,
            'last_month_remaining_days': last_month_remaining_days
        }
        return result
    @staticmethod
    def main():
        # 示例：使用当前日期
        ref_date = date.today()
        # 也可以指定任意日期进行测试
        # ref_date = date(2026, 3, 3)  # 示例日期
        metrics = GetNaturalDaysInfo.calculate_natural_day_metrics(ref_date)

        print("自然日规则计算结果：")
        print(f"指定日期：{metrics['reference_date']}")
        print(f"前一天日期：{metrics['prev_date']}")
        print(f"前一天所在月的总天数：{metrics['prev_month_total_days']}")
        print(f"前一天所在月截止到前一天已过天数：{metrics['prev_month_worked_days']}")
        print(f"前一天所在月剩余天数：{metrics['prev_month_remaining_days']}")
        print(f"前一个月对应的已工作日期：{metrics['last_month_corresponding_date']}")
        print(f"前一个月的总天数：{metrics['last_month_total_days']}")
        print(f"前一个月截止到对应日期的已过天数：{metrics['last_month_worked_days']}")
        print(f"前一个月对应日期后剩余天数：{metrics['last_month_remaining_days']}")

# if __name__ == "__main__":
#     GetNaturalDaysInfo.main()
#     result = GetNaturalDaysInfo.calculate_natural_day_metrics('2026-03-01')
#     print(f"result is : {result}")






if __name__ == "__main__":
    # 示例2：使用特定日期
    GetWorkdaysInfo.main(date(2026, 3,1 ))
#     GetWorkdaysInfo.main('2026-03-01')
    result = GetWorkdaysInfo.get_target_date_for_query(date(2026, 3,1 ))
    print(f"前一天月上月从 01 日开始累计 {result['previous_workdays_this_month']} 个法定工作日的对应日期是：{result['last_month_target_date']}")
    # # 使用示例：获取指定日期的结果
    # print("\n" + "=" * 50)
    # print("其他示例：")
    #
    # test_dates = [
    #     date(2026, 2, 27),
    #     date(2026, 3, 1),
    #     date(2026, 1, 15),
    #     date(2024, 2, 29)
    # ]
    #
    # for test_date in test_dates:
    #     result = get_previous_month_info(test_date)
    #     print(f"\n指定日期：{test_date}")
    #     print(f"工作日数量：{result['workdays_this_month']}，上月对应日期：{result['target_date']}")

