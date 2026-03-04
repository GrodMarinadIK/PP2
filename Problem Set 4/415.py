#########################################################################################################

'''
Problem 415: 510716. Next Birthday (Time Zones)
You are given a birth date and a current date, both in format YYYY-MM-DD UTC\pmHH:MM. 
Treat both as local midnight 00:00:00 in their respective time zones. 
Consider birthday by month and day.
Find the nearest birthday moment that is not earlier than the current moment, and print how many days are left. 
The answer is ceil( delta / 86400 ), 
where delta  is the difference in seconds. 
If delta = 0, print 0. 
If the birth date is February 29 and a target year is not leap, use February 28 in that year.

Input format
The first line contains birth date with time zone. 
The second line contains current date with time zone. 
Both lines have format YYYY-MM-DD UTC\pmHH:MM.

Output format
Print one integer: the number of days left until the nearest upcoming birthday moment.

Examples
Input
2000-05-10 UTC+00:00
2026-05-10 UTC+00:00
Output
0
Input
2000-05-10 UTC+00:00
2026-05-09 UTC+00:00
Output
1
Input
2000-05-10 UTC+00:00
2026-05-11 UTC+00:00
Output
364


'''

#########################################################################################################
import math
from datetime import datetime, timezone, timedelta

def get_moment(dt_str):
    # Разрезаем: "2025-01-01" и "+03:00"
    date_part, tz_part = dt_str.split(' UTC')
    dt = datetime.strptime(date_part, "%Y-%m-%d")
    sign = 1 if tz_part[0] == '+' else -1
    hours, minutes = map(int, tz_part[1:].split(':'))
    tz = timezone(sign * timedelta(hours=hours, minutes=minutes))
    return dt.replace(tzinfo=tz)

def is_leap(y):
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)

# Читаем ввод
birth_str = input().strip()
now_str = input().strip()

birth_dt = get_moment(birth_str)
now_dt = get_moment(now_str)

now_utc = now_dt.timestamp()

# Ищем др в текущем году или следующем
b_month, b_day = birth_dt.month, birth_dt.day
target_years = [now_dt.year, now_dt.year + 1]

for year in target_years:
    # Корректировка 29 февраля
    cur_m, cur_d = b_month, b_day
    if cur_m == 2 and cur_d == 29 and not is_leap(year):
        cur_d = 28
    
    # Создаем момент ДР в целевом году в ЕГО исходной временной зоне
    # (по условию Treat both as local midnight)
    b_moment = datetime(year, cur_m, cur_d, tzinfo=birth_dt.tzinfo)
    b_utc = b_moment.timestamp()
    
    delta = b_utc - now_utc
    
    if delta >= 0:
        # Нашли ближайший (не раньше текущего)
        print(math.ceil(delta / 86400))
        break