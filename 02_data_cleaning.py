import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from config import ASM01_OUT_DIR, SAMPLE_ASM01
from utils import print_section, load_data, save_report

def main():
    print_section("02_data_cleaning: Làm sạch và xác thực dữ liệu")
    
    # Đọc mẫu 1M dòng để thực hiện phân tích làm sạch
    df = load_data(sample_size=SAMPLE_ASM01)
    
    # 1. Kiểm tra Null và Duplicates
    null_counts = df.isnull().sum()
    duplicate_count = int(df.duplicated().sum())
    
    print(f"- Số lượng dòng trùng lặp: {duplicate_count}")
    print("Dữ liệu trống trong từng cột:")
    for col, val in null_counts.items():
        print(f"  + {col}: {val}")
        
    # Xử lý trùng lặp nếu có
    if duplicate_count > 0:
        df.drop_duplicates(inplace=True)
        print("Đã loại bỏ các dòng trùng lặp.")
        
    # 2. Xác thực lỗi logic (Data Logic Validation)
    print("\nRà soát các lỗi logic trong tập dữ liệu:")
    
    invalid_age = df[df['age'] <= 0]
    invalid_completion = df[(df['completion_rate'] < 0.0) | (df['completion_rate'] > 1.0)]
    invalid_session = df[df['avg_session_minutes'] < 0]
    invalid_spent = df[df['total_spent_usd'] < 0]
    invalid_sessions_pw = df[df['sessions_per_week'] < 0]
    
    print(f"- Số bản ghi có tuổi <= 0: {len(invalid_age):,}")
    print(f"- Số bản ghi có tỷ lệ hoàn thành vô lý (<0 hoặc >1.0): {len(invalid_completion):,}")
    print(f"- Số bản ghi có thời lượng học âm: {len(invalid_session):,}")
    print(f"- Số bản ghi có chi tiêu âm: {len(invalid_spent):,}")
    print(f"- Số bản ghi có tần suất học/tuần âm: {len(invalid_sessions_pw):,}")
    
    # Thu thập và xóa các chỉ mục lỗi logic
    invalid_indices = pd.concat([
        invalid_age, 
        invalid_completion, 
        invalid_session, 
        invalid_spent,
        invalid_sessions_pw
    ]).index.unique()
    
    initial_shape = df.shape[0]
    if len(invalid_indices) > 0:
        df.drop(index=invalid_indices, inplace=True)
        df.reset_index(drop=True, inplace=True)
        print(f"=> Đã loại bỏ {len(invalid_indices):,} dòng chứa dữ liệu lỗi logic.")
    else:
        print("=> Dữ liệu hoàn toàn hợp lý về mặt logic, không phát hiện lỗi.")
        
    # 3. Tạo báo cáo làm sạch dữ liệu
    cleaning_summary = pd.DataFrame({
        'check_item': [
            'Tổng số dòng ban đầu',
            'Số dòng bị trùng lặp',
            'Tổng giá trị thiếu (Null)',
            'Lỗi tuổi <= 0',
            'Lỗi tỷ lệ hoàn thành ngoài [0, 1]',
            'Lỗi thời lượng học âm',
            'Lỗi chi tiêu âm',
            'Lỗi tần suất học âm',
            'Tổng số dòng sau khi làm sạch'
        ],
        'count': [
            initial_shape,
            duplicate_count,
            int(null_counts.sum()),
            len(invalid_age),
            len(invalid_completion),
            len(invalid_session),
            len(invalid_spent),
            len(invalid_sessions_pw),
            df.shape[0]
        ]
    })
    
    save_report(cleaning_summary, os.path.join(ASM01_OUT_DIR, "data_cleaning_report.csv"))
    
    # 4. Trực quan hóa phân phối một số đặc trưng quan trọng (02_distributions.png)
    print("\nĐang vẽ biểu đồ phân phối...")
    sns.set_theme(style="whitegrid")
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # Biểu đồ 1: Phân phối tuổi
    sns.histplot(data=df, x='age', bins=30, kde=True, ax=axes[0, 0], color='#3498db')
    axes[0, 0].set_title('Phân phối Tuổi học viên', fontsize=12, fontweight='bold')
    axes[0, 0].set_xlabel('Tuổi')
    axes[0, 0].set_ylabel('Số lượng')
    
    # Biểu đồ 2: Phân phối tỷ lệ hoàn thành
    sns.histplot(data=df, x='completion_rate', bins=30, kde=True, ax=axes[0, 1], color='#2ecc71')
    axes[0, 1].set_title('Phân phối Tỷ lệ hoàn thành khóa học', fontsize=12, fontweight='bold')
    axes[0, 1].set_xlabel('Tỷ lệ hoàn thành (0 - 1.0)')
    axes[0, 1].set_ylabel('Số lượng')
    
    # Biểu đồ 3: Phân phối tổng chi tiêu
    sns.histplot(data=df, x='total_spent_usd', bins=30, kde=True, ax=axes[1, 0], color='#e74c3c')
    axes[1, 0].set_title('Phân phối Tổng chi tiêu (USD)', fontsize=12, fontweight='bold')
    axes[1, 0].set_xlabel('Chi tiêu (USD)')
    axes[1, 0].set_ylabel('Số lượng')
    
    # Biểu đồ 4: Phân phối tổng phút học mỗi tuần
    sns.histplot(data=df, x='total_weekly_minutes', bins=30, kde=True, ax=axes[1, 1], color='#f1c40f')
    axes[1, 1].set_title('Phân phối Tổng thời lượng học mỗi tuần', fontsize=12, fontweight='bold')
    axes[1, 1].set_xlabel('Tổng thời lượng (Phút)')
    axes[1, 1].set_ylabel('Số lượng')
    
    plt.suptitle('Biểu đồ phân phối các đặc trưng cốt lõi sau làm sạch', fontsize=16, fontweight='bold', y=0.98)
    plt.tight_layout()
    
    dist_img_path = os.path.join(ASM01_OUT_DIR, "02_distributions.png")
    plt.savefig(dist_img_path, dpi=150)
    plt.close()
    print(f"Đã lưu biểu đồ: {dist_img_path}")
    
    print("\nHoàn thành mô-đun 02_data_cleaning thành công!")

if __name__ == "__main__":
    main()
