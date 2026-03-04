#########################################################################################################

'''
Problem 416: 510717. Log Duration (Time Zones)
You are given the start and end of an event in format YYYY-MM-DD HH:MM:SS UTC\pmHH:MM. 
Compute event duration in seconds as end - start after converting both moments to UTC.

Input format
The first line contains event start time. 
The second line contains event end time. 
Each line has format YYYY-MM-DD HH:MM:SS UTC\pmHH:MM.

Output format
Print one integer: event duration in seconds.

Examples
Input
2026-01-01 00:00:00 UTC+00:00
2026-01-01 00:00:10 UTC+00:00
Output
10
Input
2026-01-01 10:00:00 UTC+03:00
2026-01-01 10:00:00 UTC+00:00
Output
10800
Input
2026-01-01 23:59:59 UTC+00:00
2026-01-02 00:00:00 UTC+00:00
Output
1


'''

#########################################################################################################
from datetime import datetime, timezone, timedelta

def get_total_seconds(dt_str):
    # Разрезаем: "2026-01-01 10:00:00" и "+03:00"
    parts = dt_str.split(' UTC')
    time_part = parts[0]
    tz_part = parts[1]
    
    # Парсим дату и время
    dt = datetime.strptime(time_part, "%Y-%m-%d %H:%M:%S")
    
    # Парсим часовой пояс
    sign = 1 if tz_part[0] == '+' else -1
    h = int(tz_part[1:3])
    m = int(tz_part[4:6])
    
    tz = timezone(sign * timedelta(hours=h, minutes=m))
    
    # Локализуем и получаем секунды
    return dt.replace(tzinfo=tz).timestamp()

try:
    start_sec = get_total_seconds(input().strip())
    end_sec = get_total_seconds(input().strip())
    
    # Считаем разницу (по условию end - start)
    # Используем round, чтобы избежать микро-ошибок float при вычитании
    print(int(round(end_sec - start_sec)))
except EOFError:
    pass