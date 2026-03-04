import os

# 1. Указываем путь к новой папке
new_folder = r"C:\Users\Lenova\Desktop\PP2\PP2\Problem Set 6" 

# 2. Создаем папку, если её еще нет
if not os.path.exists(new_folder):
    os.makedirs(new_folder)
    print(f"Папка {new_folder} создана.")

# 3. Наш шаблон текста
template = """#########################################################################################################

'''



'''

#########################################################################################################
"""

# 4. Цикл для создания файлов от 501 до 521
for i in range(601, 610 + 1):
    file_name = f"{i}.py"
    file_path = os.path.join(new_folder, file_name)
    
    # Создаем файл и записываем в него шаблон
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(template)

print("Все файлы успешно созданы!")