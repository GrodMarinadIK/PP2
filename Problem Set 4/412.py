#########################################################################################################

'''
Problem 412: 510713. Deep Diff
You are given two JSON objects. 
Find all differences between them recursively by object fields. 
For each different field print one line in the format path : old_value -> new_value, 
where path is dot-separated (for example, user.address.city). 
If a key exists only in one object, use <missing> for the absent side. 
Serialize values as compact JSON literals. 
Print lines sorted lexicographically by path. 
If there are no differences, print No differences.

Input format
The first line contains JSON object A. 
The second line contains JSON object B.

Output format
Print all differences as described, one per line, sorted by path. 
If there are no differences, print No differences.

Examples
Input
{"a":1,"b":2}
{"a":1,"b":3}
Output
b : 2 -> 3
Input
{"user":{"name":"Ann","age":20}}
{"user":{"name":"Ann","age":21}}
Output
user.age : 20 -> 21
Input
{"a":1}
{"a":1}
Output
No differences


'''

#########################################################################################################
import json

def deep_diff(obj_a, obj_b, path="", diffs=None):
    if diffs is None:
        diffs = []
    
    # Чтобы красиво сериализовать значения в выводе
    def to_json(val):
        return json.dumps(val, separators=(',', ':'), sort_keys=True)

    # Собираем все ключи из обоих объектов
    all_keys = set(obj_a.keys()) | set(obj_b.keys())
    
    for key in all_keys:
        current_path = f"{path}.{key}" if path else key
        
        # Случай 1: Ключа нет в A
        if key not in obj_a:
            diffs.append(f"{current_path} : <missing> -> {to_json(obj_b[key])}")
        
        # Случай 2: Ключа нет в B
        elif key not in obj_b:
            diffs.append(f"{current_path} : {to_json(obj_a[key])} -> <missing>")
        
        # Случай 3: Оба - словари, уходим в рекурсию
        elif isinstance(obj_a[key], dict) and isinstance(obj_b[key], dict):
            deep_diff(obj_a[key], obj_b[key], current_path, diffs)
            
        # Случай 4: Значения разные (и не оба словари)
        elif obj_a[key] != obj_b[key]:
            diffs.append(f"{current_path} : {to_json(obj_a[key])} -> {to_json(obj_b[key])}")
            
    return diffs

# Читаем ввод
try:
    a_str = input().strip()
    b_str = input().strip()
    
    obj_a = json.loads(a_str)
    obj_b = json.loads(b_str)
    
    result_diffs = deep_diff(obj_a, obj_b)
    
    if not result_diffs:
        print("No differences")
    else:
        # Сортируем лексикографически по пути
        for line in sorted(result_diffs):
            print(line)
except EOFError:
    pass