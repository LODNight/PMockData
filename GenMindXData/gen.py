import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# 1. Thiết lập thông số cơ bản
NUM_ROWS = 11072
np.random.seed(42) # Để mỗi lần chạy ra đúng 1 kết quả giống nhau

# Đọc dữ liệu từ file JSON
import json
with open('data/dataMindx.json', 'r', encoding='utf-8') as f:
    mock_data = json.load(f)

branches = mock_data['branches']
course_categories = mock_data['course_categories']
dropout_reasons = mock_data['dropout_reasons']

data = []

# 2. Vòng lặp tạo 10.000 dòng dữ liệu
total_generated = 0
student_index = 1

while total_generated < NUM_ROWS:
    # 1 Lớp học sẽ có các thuộc tính chung
    branch = random.choice(branches)
    course = random.choice(course_categories)
    
    # Tạo mã lớp tương ứng với môn (ví dụ: 1 đến 99)
    class_code = f"{course[:2].upper()}-{random.randint(1, 99):02d}"
    
    # Random ngày nhập học chung cho cả lớp
    start_date = datetime(2025, 1, 1)
    random_days = random.randint(0, 700)
    enroll_date = (start_date + timedelta(days=random_days)).strftime('%Y-%m-%d')
    
    # Xác định số lượng học viên trong lớp (VD: từ 15 đến 35 học viên)
    num_students_in_class = random.randint(15, 35)
    
    # Đảm bảo không sinh quá số lượng tổng NUM_ROWS
    if total_generated + num_students_in_class > NUM_ROWS:
        num_students_in_class = NUM_ROWS - total_generated
        
    for _ in range(num_students_in_class):
        student_id = f"STU{student_index:05d}"
        
        # --- LỒNG GHÉP BUSINESS LOGIC ---
        # Random trạng thái trước để quyết định điểm và chuyên cần
        status_prob = random.random()
        if status_prob < 0.65:
            status = 'Completed'
        elif status_prob < 0.85:
            status = 'Dropout'
        elif status_prob < 0.95:
            status = 'Active'
        else:
            status = 'On-hold'
            
        # Logic: Hoàn thành thì chuyên cần và điểm phải cao
        if status == 'Completed':
            attendance_rate = random.randint(75, 100)
            midterm_score = round(np.random.uniform(6.5, 10.0), 1)
            final_score = round(np.random.uniform(6.5, 10.0), 1)
            reason = ""
        # Logic: Dropout/On-hold thì chuyên cần và điểm thường thấp
        elif status in ['Dropout', 'On-hold']:
            attendance_rate = random.randint(10, 60)
            midterm_score = round(np.random.uniform(0.0, 5.5), 1)
            # Có thể thi rớt hoặc bỏ thi luôn
            final_score = round(np.random.uniform(0.0, 4.0), 1) if random.random() > 0.5 else None
            reason = random.choice(dropout_reasons)
        # Logic: Active thì ngẫu nhiên
        else:
            attendance_rate = random.randint(50, 100)
            midterm_score = round(np.random.uniform(4.0, 9.5), 1)
            final_score = None # Chưa thi Final
            reason = ""
            
        # Tính Total Score (Nếu chưa có Final thì lấy Midterm làm tạm)
        if final_score is not None:
            total_score = round((midterm_score + final_score) / 2, 1)
        else:
            total_score = midterm_score
            
        # 3. Thêm vào list data
        data.append([
            student_id, branch, course, class_code, enroll_date, 
            attendance_rate, midterm_score, final_score, total_score, status, reason
        ])
        
        student_index += 1
        total_generated += 1

# 4. Xuất ra file CSV bằng Pandas
columns = [
    'student_id', 'branch_name', 'course_category', 'class_code', 'enroll_date',
    'attendance_rate', 'midterm_score', 'final_score', 'total_score', 'status', 'dropout_reason'
]

df = pd.DataFrame(data, columns=columns)
df.to_csv('LMS_10000_Student_Performance.csv', index=False, encoding='utf-8')

print("Da tao thanh cong file LMS_10000_Student_Performance.csv voi 10.000 dong!")