#########################################################################################################

'''
Problem 411: 510712. JSON Patch Update
You are given two JSON objects: a source object and a patch object. 
Apply the patch using these rules: if a key from patch is missing in source, add it; 
if a patch value is null, remove that key from source; 
if both values are JSON objects, apply the same rules recursively; 
otherwise, replace the source value. 
Print the resulting JSON object.

Input format
The first line contains a JSON object source. 
The second line contains a JSON object patch.

Output format
Print one JSON object: the patched result, serialized in compact JSON form with keys sorted lexicographically.

Examples
Input
{"a":1,"b":2}
{"b":null,"c":3}
Output
{"a":1,"c":3}
Input
{"user":{"name":"Ann","age":20},"active":true}
{"user":{"age":21},"active":false}
Output
{"active":false,"user":{"age":21,"name":"Ann"}}
Input
{"x":{"y":{"z":1}},"k":5}
{"x":{"y":{"z":null,"w":2}},"k":{"m":1}}
Output
{"k":{"m":1},"x":{"y":{"w":2}}}


'''

#########################################################################################################
import json

def apply_patch(source, patch):
    # Если патч сам по себе не словарь, он просто заменяет собой всё (по спецификации)
    if not isinstance(patch, dict):
        return patch
    
    # Если source не был словарем, а патч - словарь, то результатом станет патч
    # Но нам нужно отфильтровать null-ы даже в этом случае
    if not isinstance(source, dict):
        source = {}

    for key, value in patch.items():
        if value is None:
            # Правило: если null — удаляем ключ
            if key in source:
                del source[key]
        elif isinstance(value, dict) and key in source and isinstance(source[key], dict):
            # Правило: оба — объекты, уходим в рекурсию
            apply_patch(source[key], value)
        else:
            # Правило: заменяем или добавляем
            source[key] = value
            
    return source

# Читаем ввод
try:
    source_str = input().strip()
    patch_str = input().strip()
    
    source = json.loads(source_str)
    patch = json.loads(patch_str)
    
    result = apply_patch(source, patch)
    
    # Выводим компактно (без пробелов после запятых) и с сортировкой ключей
    print(json.dumps(result, sort_keys=True, separators=(',', ':')))
except EOFError:
    pass