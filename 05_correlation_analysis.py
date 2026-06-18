#gd1 mô tả, làm sạch, trực quan hóa cơ bản, phát hiện bất thường,
# Phân tích mối quan hệ: Đánh giá sự tương quan giữa thời gian học 
# và tỷ lệ hoàn thành (completion rate), số video đã xem với khả năng 
# mua khóa học, và hiệu quả của gợi ý AI đối với việc đăng ký.
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from config import ASM02_OUT_DIR, SAMPLE_ASM02
from utils import print_section, load_data, save_report

def main():
    print_section("05_correlation_analysis: Phân tích tương quan")
    
    # Đọc mẫu 1M dòng cho phân tích tương quan để đại diện chuẩn xác thống kê
    df = load_data(sample_size=SAMPLE_ASM02)
    
    correlation_results = []
    #phân tích đặc trưng người học cung cấp bằng chứng thống kê
    
    # 1. Mối quan hệ 1: Thời gian học (total_weekly_minutes) và tỷ lệ hoàn thành (completion_rate)
    # Thử nghiệm tương quan Pearson
    coef_pearson, p_pearson = stats.pearsonr(df['total_weekly_minutes'], df['completion_rate'])
    print(f"\n1. Tương quan Pearson giữa Tổng thời gian học/tuần và Tỷ lệ hoàn thành:")
    print(f"   + Hệ số tương quan (r): {coef_pearson:.4f}")
    print(f"   + Giá trị p-value: {p_pearson:.4e}")
    correlation_results.append({
        'pair': 'total_weekly_minutes vs completion_rate',
        'method': 'Pearson',
        'coefficient': round(coef_pearson, 4),
        'p_value': p_pearson,
        'significance': 'Có ý nghĩa thống kê (p < 0.05)' if p_pearson < 0.05 else 'Không có ý nghĩa thống kê'
    })
    
    # 2. Mối quan hệ 2: Số video xem (videos_watched) và khả năng mua khóa học (future_purchase)
    # Vì future_purchase là nhị phân (0/1) và videos_watched là liên tục, ta dùng Point-Biserial correlation
    coef_pb, p_pb = stats.pointbiserialr(df['future_purchase'], df['videos_watched'])
    print(f"\n2. Tương quan Point-Biserial giữa Số video đã xem và Khả năng mua khóa học:")
    print(f"   + Hệ số tương quan (r_pb): {coef_pb:.4f}")
    print(f"   + Giá trị p-value: {p_pb:.4e}")
    correlation_results.append({
        'pair': 'videos_watched vs future_purchase',
        'method': 'Point-Biserial',
        'coefficient': round(coef_pb, 4),
        'p_value': p_pb,
        'significance': 'Có ý nghĩa thống kê (p < 0.05)' if p_pb < 0.05 else 'Không có ý nghĩa thống kê'
    })
    
    # 3. Mối quan hệ 3: Hoạt động gợi ý AI (ai_recommend_click) và việc đăng ký (ai_recommend_enroll)
    # Thử nghiệm Pearson
    coef_ai, p_ai = stats.pearsonr(df['ai_recommend_click'], df['ai_recommend_enroll'])
    print(f"\n3. Tương quan Pearson giữa Click gợi ý AI và Đăng ký từ gợi ý AI:")
    print(f"   + Hệ số tương quan (r): {coef_ai:.4f}")
    print(f"   + Giá trị p-value: {p_ai:.4e}")
    correlation_results.append({
        'pair': 'ai_recommend_click vs ai_recommend_enroll',
        'method': 'Pearson',
        'coefficient': round(coef_ai, 4),
        'p_value': p_ai,
        'significance': 'Có ý nghĩa thống kê (p < 0.05)' if p_ai < 0.05 else 'Không có ý nghĩa thống kê'
    })
    
    # Lưu báo cáo tương quan CSV
    df_corr = pd.DataFrame(correlation_results)
    save_report(df_corr, os.path.join(ASM02_OUT_DIR, "correlation_pairs.csv"))
    
    # --- Vẽ biểu đồ ---
    sns.set_theme(style="whitegrid")
    df_sub = df.sample(n=5000, random_state=42) # Lấy mẫu 5000 dòng để vẽ rõ ràng
    
    # Biểu đồ 1: Thời gian học vs Tỷ lệ hoàn thành (05_study_vs_completion.png)
    print("\nĐang vẽ biểu đồ 05_study_vs_completion.png...")
    plt.figure(figsize=(10, 6))
    sns.regplot(
        data=df_sub, 
        x='total_weekly_minutes', 
        y='completion_rate',
        scatter_kws={'alpha':0.4, 'color':'#3498db', 'edgecolor':None},
        line_kws={'color':'#e74c3c', 'linewidth':2.5}
    )
    plt.title(f'Thời lượng học tập mỗi tuần vs Tỷ lệ hoàn thành (r = {coef_pearson:.3f})', fontsize=13, fontweight='bold')
    plt.xlabel('Tổng thời lượng học mỗi tuần (Phút)')
    plt.ylabel('Tỷ lệ hoàn thành khóa học (0 - 1.0)')
    plt.tight_layout()
    plt.savefig(os.path.join(ASM02_OUT_DIR, "05_study_vs_completion.png"), dpi=150)
    plt.close()
    
    # Biểu đồ 2: Click AI gợi ý vs Đăng ký gợi ý AI (05_ai_click_vs_enroll.png)
    print("Đang vẽ biểu đồ 05_ai_click_vs_enroll.png...")
    plt.figure(figsize=(10, 6))
    # Dùng jitter để hiển thị các giá trị nguyên chồng lấn lên nhau rõ hơn
    sns.regplot(
        data=df_sub, 
        x='ai_recommend_click', 
        y='ai_recommend_enroll',
        x_jitter=0.2, 
        y_jitter=0.2,
        scatter_kws={'alpha':0.3, 'color':'#2ecc71', 'edgecolor':None},
        line_kws={'color':'#9b59b6', 'linewidth':2.5}
    )
    plt.title(f'Số lần Nhấp chuột vs Số lần Đăng ký từ gợi ý AI (r = {coef_ai:.3f})', fontsize=13, fontweight='bold')
    plt.xlabel('Số lần nhấp chuột gợi ý AI (ai_recommend_click)')
    plt.ylabel('Số lần đăng ký khóa học qua gợi ý AI (ai_recommend_enroll)')
    plt.tight_layout()
    plt.savefig(os.path.join(ASM02_OUT_DIR, "05_ai_click_vs_enroll.png"), dpi=150)
    plt.close()
    
    print("\nHoàn thành mô-đun 05_correlation_analysis thành công!")

if __name__ == "__main__":
    main()
 
 
