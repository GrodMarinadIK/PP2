#########################################################################################################

'''
Problem 414: 510715. Days Between (Time Zones)
You are given two date-time moments in the format YYYY-MM-DD UTC\pmHH:MM. 
Each date is interpreted as local midnight 00:00:00 in its own time zone.
Compute the absolute difference between the two moments in full days.

Input format
The first line contains one date-time moment.
The second line contains another date-time moment.
Each line has format YYYY-MM-DD UTC\pmHH:MM.

Output format
Print one integer: the absolute difference in full days, computed as floor(abs(delta) / 86400) (ну так написано было но походу LaTeX-ом)
.

Examples
Input
2025-01-01 UTC+00:00
2025-01-02 UTC+00:00
Output
1
Input
2025-01-01 UTC+03:00
2025-01-01 UTC+00:00
Output
0
Input
2024-12-31 UTC-05:00
2025-01-01 UTC+02:00
Output
0


'''

#########################################################################################################
from datetime import datetime, timezone, timedelta

def get_utc_time(dt_str):
    # Разрезаем строку: "2025-01-01" и "UTC+03:00"
    date_part, tz_part = dt_str.split(' UTC')
    
    # Парсим дату (полночь)
    dt = datetime.strptime(date_part, "%Y-%m-%d")
    
    # Парсим часовой пояс (+HH:MM или -HH:MM)
    sign = 1 if tz_part[0] == '+' else -1
    hours = int(tz_part[1:3])
    minutes = int(tz_part[4:6])
    
    # Создаем объект временной зоны
    offset = timedelta(hours=hours, minutes=minutes)
    tz = timezone(sign * offset)
    
    # Присваиваем зону и переводим в чистый UTC
    dt_localized = dt.replace(tzinfo=tz)
    return dt_localized.timestamp()

# Читаем две строки
try:
    t1 = get_utc_time(input().strip())
    t2 = get_utc_time(input().strip())

    # Разница в секундах, делим на количество секунд в сутках
    diff_days = int(abs(t1 - t2) // 86400)
    print(diff_days)
except EOFError:
    pass