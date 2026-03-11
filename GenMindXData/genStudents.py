import pandas as pd
import numpy as np
import random
import json
import unicodedata

def remove_accents(input_str):
    nfkd_form = unicodedata.normalize('NFKD', input_str)
    return "".join([c for c in nfkd_form if not unicodedata.combining(c)]).replace('đ', 'd').replace('Đ', 'D')

def generate_email(first, last):
    f = remove_accents(first.lower())
    l = remove_accents(last.lower())
    return f"{f}.{l}{random.randint(100, 999)}@gmail.com"

def generate_phone():
    return f"0{random.randint(300000000, 999999999)}"

def main():
    np.random.seed(42)
    random.seed(42)
    
    NUM_ROWS = 10000
    
    # Đọc dữ liệu từ file JSON
    with open('data/fullName.json', 'r', encoding='utf-8') as f:
        full_names = json.load(f)
        
    last_names = full_names['last_name']
    middle_names = full_names['middle_name']
    first_names = full_names['first_name']
    
    with open('data/cities.json', 'r', encoding='utf-8') as f:
        cities_data = json.load(f)
        
    cities = cities_data['cities']
    status_list = cities_data['status_list']
    
    data = []
    
    for i in range(1, NUM_ROWS + 1):
        stu_id = f"STU{i:05d}"
        
        last = random.choice(last_names)
        middle = random.choice(middle_names)
        first = random.choice(first_names)
        student_name = f"{last} {middle} {first}"
        
        email = generate_email(first, last)
        phone = generate_phone()
        age = random.randint(18, 35) # Tuổi từ 18 đến 35
        
        # Cố gắng gắn giới tính hợp lý nếu có thể, hoặc random
        # Ví dụ: nếu tên đệm là "Thị" thì thường là Nữ
        if middle == "Thị":
            gender = "Female"
        elif middle == "Văn":
            gender = "Male"
        else:
            gender = random.choice(["Male", "Female"])
            
        address = random.choice(cities)
        status = random.choice(status_list)
        
        data.append([stu_id, student_name, email, phone, age, gender, address, status])
        
    columns = ['stu_id', 'student_name', 'email', 'phone', 'age', 'gender', 'address', 'status']
    
    df = pd.DataFrame(data, columns=columns)
    df.to_csv('LMS_Students.csv', index=False, encoding='utf-8')
    print("Da tao thanh cong file LMS_Students.csv voi {} dong!".format(NUM_ROWS))

if __name__ == "__main__":
    main()  