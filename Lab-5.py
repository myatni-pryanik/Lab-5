import re
import csv


def task1():
    with open(file1, 'r', encoding='utf-8') as file:
        text = file.read()
    # Включаем буквы, дефисы и апострофы, но исключаем чисто цифровые слова
    pattern1 = r'\b[a-zа-яё][a-zа-яё\'-]*\b(?=,)'
    matches1 = re.findall(pattern1, text, re.IGNORECASE)
    pattern2 = r'\[(.*?)\]'
    matches2 = re.findall(pattern2, text, re.IGNORECASE)
    return(matches1, matches2)


def task2():
    with open(file2, 'r', encoding='utf-8') as file:
        html_content = file.read()
    # Паттерн для HEX цветов: #RRGGBB или #RGB
    hex_pattern = r'#([a-fA-F0-9]{6}|[a-fA-F0-9]{3})\b'
    matches = re.findall(hex_pattern, html_content)
    return matches


def task3():
    with open(file3, 'r', encoding='utf-8') as file:
        all_objects = file.read().strip().split()
    groups = []
    for i in range(0,len(all_objects),5):
        groups.append(all_objects[i:i+5])
    ip_pattern = r'^\d+$'
    email_pattern = r'^[\w.-]+@[\w.-]+\.[\w.-]+$'
    date_pattern = r'^\d{4}-\d{1,2}-\d{1,2}$'
    website_pattern = r'^https?://[\w.-]+/$'
    surname_pattern = r'[A-Z][a-z]+'
    result = []
    for group in groups:
        new_group = ['','','','','']
        for el in group:
            if re.match(ip_pattern,el):
                new_group[0] = el
            if re.match(surname_pattern,el):
                new_group[1] = el
            if re.match(email_pattern,el):
                new_group[2] = el
            if re.match(date_pattern,el):
                new_group[3] = el
            if re.match(website_pattern,el):
                new_group[4] = el
        result.append(new_group)
    with open('task3_result.csv', 'w', newline='') as f:
        res = csv.writer(f, delimiter=',')
        res.writerow(['ID', 'surname', 'email', 'date', 'website'])
        for row in result:
            res.writerow(row)
            
file1 = 'task1-ru.txt'
file2 = 'task2.html'
file3 = 'task3.txt'

res_task1_a, res_task1_b = task1()
print('ЗАДАНИЕ № 1\n')
print('Слова перед запятой: \n', res_task1_a)
print('Информация в квадратных скобках: \n', res_task1_b)

res_task2 = task2()
print()
print('ЗАДАНИЕ № 2\n')
print("HEX цвета:", res_task2)


print()
print('ЗАДАНИЕ № 3\n')
print('Данные загружены в файл "task3_result.csv"')