import random as rd
import json
import sys

# Đảm bảo console Windows in được tiếng Việt
sys.stdout.reconfigure(encoding='utf-8')

print("---- 1. Random in list ----")

# Đọc dữ liệu từ file JSON
with open('data/dataName.json', 'r', encoding='utf-8') as f:
    data_name = json.load(f)

last_names = data_name.get("last_names", [])
middle_names = data_name.get("middle_names", [])
first_names = data_name.get("first_names", [])

def random_name(lenStr):
    return f"{rd.choice(last_names)} {rd.choice(first_names)}" if lenStr < 2 else f"{rd.choice(last_names)} {rd.choice(middle_names)} {rd.choice(first_names)}"


class_A = []
ss_count = rd.randint(10,30)
rand_len = rd.randint(1,3)

print(f"\nNumber of students: {ss_count}")
try:
    for i in range(ss_count):
        student_name = random_name(rand_len)
        class_A.append(student_name)
        print(f"{i+1}. {student_name}")

except Exception as e:
    print(e)
    
finally:
    print("\nSuccessfully generated random names")
