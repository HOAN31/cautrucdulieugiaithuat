import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from config import DATASET_PATH, ASM01_OUT_DIR
from utils import print_section, load_data, save_report

def main():
    print_section("04_outlier_detection: Phát hiện hành vi dị biệt (Outliers)")
    
    # Để đếm chính xác số lượng dị biệt thực tế trên nền tảng, chúng ta chạy trên TOÀN BỘ 10 triệu bản ghi
    # (Đọc toàn bộ không lấy mẫu, nhờ Dtype Optimization nên chỉ tốn rất ít RAM và chạy rất nhanh)
    df = load_data() 
    
    total_users = len(df)
    print(f"Tổng số học viên trên hệ thống: {total_users:,}")
    
    # 1. Nhóm 1: Super-Learners (Học cực kỳ nhiều)
    Q1 = df['total_weekly_minutes'].quantile(0.25)
    Q3 = df['total_weekly_minutes'].quantile(0.75)
    IQR = Q3 - Q1
    upper_bound = Q3 + 1.5 * IQR
    super_learners = df[df['total_weekly_minutes'] > upper_bound]
    
    # 2. Nhóm 2: Hoarders (Tích trữ khóa học, đăng ký nhiều nhưng bỏ xó)
    hoarders = df[(df['courses_enrolled'] >= 5) & (df['videos_watched'] <= 2) & (df['completion_rate'] < 0.05)]
    
    # 3. Nhóm 3: Abnormal Spenders (Khách VIP nạp nhiều tiền nhưng lười học)
    top_1_percent_spent = df['total_spent_usd'].quantile(0.99)
    abnormal_spenders = df[(df['total_spent_usd'] >= top_1_percent_spent) & (df['completion_rate'] < 0.10)]
    
    # 4. Nhóm 4: Ghost Users (Tài khoản ảo đăng ký lâu nhưng chưa bao giờ đăng nhập học hay tiêu tiền)
    ghost_users = df[(df['signup_days_ago'] >= 90) & (df['sessions_per_week'] == 0) & (df['total_spent_usd'] == 0)]
    
    # 5. Nhóm 5: Speed Learners (Học siêu tốc, hoàn thành khóa học >90% nhưng thời gian học rất ngắn <15 phút)
    speed_learners = df[(df['completion_rate'] >= 0.90) & (df['total_weekly_minutes'] < 15)]
    
    # 6. Nhóm 6: High Clickers No Enroll (Tò mò nhấp chuột quảng cáo AI nhiều nhưng không học)
    high_clickers_no_enroll = df[(df['ai_recommend_click'] >= 10) & (df['ai_recommend_enroll'] == 0)]
    
    # Tạo bảng báo cáo
    outliers_data = {
        'Outlier Group': [
            'Super-Learners (Học cực nhiều)', 
            'Hoarders (Tích trữ khóa học, bỏ xó)', 
            'Abnormal Spenders (Nạp nhiều học ít)', 
            'Ghost Users (Tài khoản ảo, không hoạt động)',
            'Speed Learners (Hoàn thành siêu tốc)',
            'High Clickers (Tò mò AI but no enrollment)'
        ],
        'Condition': [
            f'total_weekly_minutes > {upper_bound:.2f} phút/tuần',
            'courses_enrolled >= 5 & videos_watched <= 2 & completion_rate < 5%',
            f'total_spent_usd >= {top_1_percent_spent:.2f} USD & completion_rate < 10%',
            'signup_days_ago >= 90 & sessions_per_week == 0 & total_spent_usd == 0',
            'completion_rate >= 90% & total_weekly_minutes < 15 phút',
            'ai_recommend_click >= 10 & ai_recommend_enroll == 0'
        ],
        'Count': [
            len(super_learners),
            len(hoarders),
            len(abnormal_spenders),
            len(ghost_users),
            len(speed_learners),
            len(high_clickers_no_enroll)
        ],
        'Percentage (%)': [
            round(len(super_learners) / total_users * 100, 4),
            round(len(hoarders) / total_users * 100, 4),
            round(len(abnormal_spenders) / total_users * 100, 4),
            round(len(ghost_users) / total_users * 100, 4),
            round(len(speed_learners) / total_users * 100, 4),
            round(len(high_clickers_no_enroll) / total_users * 100, 4)
        ]
    }
    df_outliers = pd.DataFrame(outliers_data)
    
    print("\n--- BÁO CÁO CÁC NHÓM HÀNH VI DỊ BIỆT ---")
    print(df_outliers.to_string(index=False))
    
    # Lưu báo cáo CSV
    save_report(df_outliers, os.path.join(ASM01_OUT_DIR, "outlier_groups_summary.csv"))
    
    # Vẽ biểu đồ 1: Số lượng học viên trong các nhóm dị biệt (04_outliers_bar.png)
    print("\nĐang vẽ biểu đồ phân tích dị biệt...")
    sns.set_theme(style="whitegrid")
    
    plt.figure(figsize=(12, 6))
    colors = ['#e74c3c', '#e67e22', '#f1c40f', '#34495e', '#9b59b6', '#1abc9c']
    sns.barplot(data=df_outliers, y='Outlier Group', x='Count', palette=colors, hue='Outlier Group', legend=False)
    plt.title('Số lượng học viên thuộc các nhóm dị biệt hệ thống (Outlier Groups)', fontsize=14, fontweight='bold')
    plt.xlabel('Số lượng học viên (Thang log)')
    plt.xscale('log') # Sử dụng thang log do chênh lệch số lượng quá lớn giữa các nhóm
    plt.ylabel('Nhóm hành vi dị biệt')
    plt.tight_layout()
    plt.savefig(os.path.join(ASM01_OUT_DIR, "04_outliers_bar.png"), dpi=150)
    plt.close()
    
    # Vẽ biểu đồ 2: So sánh phân bố chi tiêu của nhóm Spenders dị biệt vs nhóm khác (04_outliers_box.png)
    # Lấy mẫu 50,000 dòng để vẽ boxplot
    df_sample = df.sample(n=50000, random_state=42)
    # Tạo cột phụ để phân loại
    df_sample['group'] = 'Học viên bình thường'
    
    # Lấy index của abnormal spenders nằm trong mẫu
    spenders_in_sample = df_sample[df_sample['user_id'].isin(abnormal_spenders['user_id'])].index
    df_sample.loc[spenders_in_sample, 'group'] = 'Spenders Dị biệt (Chi nhiều học ít)'
    
    plt.figure(figsize=(10, 6))
    sns.boxplot(data=df_sample, x='group', y='total_spent_usd', palette='Set1', hue='group', legend=False)
    plt.title('Phân bố Chi tiêu: Nhóm Spenders Dị biệt vs Học viên thông thường (Mẫu 50K dòng)', fontsize=13, fontweight='bold')
    plt.xlabel('Nhóm phân tích')
    plt.ylabel('Tổng chi tiêu (USD)')
    plt.tight_layout()
    plt.savefig(os.path.join(ASM01_OUT_DIR, "04_outliers_box.png"), dpi=150)
    plt.close()
    
    print("\nHoàn thành mô-đun 04_outlier_detection thành công!")

if __name__ == "__main__":
    main()
