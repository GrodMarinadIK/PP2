#########################################################################################################

'''
Problem 413: 510714. Query Engine
You are given a JSON value and several queries. 
Each query is a path expression like user.friends[2].name or orders[0].items[1].price. 
Resolve each query and print the found value. 
Dot accesses object keys, and brackets access array indices.

Input format
The first line contains a JSON value J. 
The second line contains an integer q — the number of queries. 
Each of the next q lines contains one query.

Output format
For each query print one line. 
If the query is valid, print the resulting value serialized as compact JSON.
If the query cannot be resolved, print NOT_FOUND.

Examples
Input
{"user":{"friends":[{"name":"Ann"},{"name":"Bob"},{"name":"Eve"}]}}
3
user.friends[0].name
user.friends[2].name
user.friends[5].name
Output
"Ann"
"Eve"
NOT_FOUND
Input
{"orders":[{"items":[{"price":10},{"price":20}]}]}
2
orders[0].items[1].price
orders[0].items[0].price
Output
20
10
Input
{"a":{"b":{"c":1}},"x":[10,20]}
4
a.b.c
x[1]
x[2]
a.b
Output
1
20
NOT_FOUND
{"c":1}


'''

#########################################################################################################
import json

def resolve_query(data, query):
    # 1. Сначала бьем по точкам
    parts = query.split('.')
    current = data
    
    for part in parts:
        # 2. Проверяем, есть ли в этой части индексы типа [0]
        # Может быть несколько индексов подряд, например: matrix[0][1]
        
        # Разрезаем часть так, чтобы вытащить основной ключ и все индексы в скобках
        sub_parts = part.replace(']', '').split('[')
        # Теперь для "friends[0]" sub_parts будет ["friends", "0"]
        
        for i, token in enumerate(sub_parts):
            if i == 0:
                # Это основной ключ (или пустая строка, если путь начался с [0])
                if token == "": 
                    continue
                if isinstance(current, dict) and token in current:
                    current = current[token]
                else:
                    return "NOT_FOUND"
            else:
                # Это индекс массива (превращаем в число)
                try:
                    index = int(token)
                    if isinstance(current, list) and 0 <= index < len(current):
                        current = current[index]
                    else:
                        return "NOT_FOUND"
                except ValueError:
                    return "NOT_FOUND"
                    
    return json.dumps(current, separators=(',', ':'), sort_keys=True)

# Читаем ввод
try:
    line1 = input().strip()
    if not line1: exit()
    json_data = json.loads(line1)
    
    line2 = input().strip()
    if not line2: exit()
    q_count = int(line2)
    
    for _ in range(q_count):
        query = input().strip()
        print(resolve_query(json_data, query))
except (EOFError, ValueError):
    pass