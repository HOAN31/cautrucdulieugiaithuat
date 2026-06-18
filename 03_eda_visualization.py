import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from config import ASM01_OUT_DIR, SAMPLE_ASM01
from utils import print_section, load_data

def main():
    print_section("03_eda_visualization: Trực quan hóa dữ liệu EDA")
    
    # Đọc mẫu 1M dòng
    df = load_data(sample_size=SAMPLE_ASM01)
    
    # Thiết lập giao diện vẽ
    sns.set_theme(style="whitegrid")
    
    # 1. 03_age_vs_spent.png - Scatter plot tuổi vs chi tiêu (sử dụng mẫu 5000 dòng để vẽ nhanh, rõ ràng)
    print("- Đang vẽ: 03_age_vs_spent.png")
    plt.figure(figsize=(10, 6))
    df_sub = df.sample(n=5000, random_state=42)
    sns.scatterplot(data=df_sub, x='age', y='total_spent_usd', alpha=0.6, color='#2ecc71', edgecolor=None)
    plt.title('Mối quan hệ giữa Tuổi và Tổng chi tiêu (Mẫu 5,000 dòng)', fontsize=13, fontweight='bold')
    plt.xlabel('Tuổi')
    plt.ylabel('Tổng chi tiêu (USD)')
    plt.savefig(os.path.join(ASM01_OUT_DIR, "03_age_vs_spent.png"), dpi=150, bbox_inches='tight')
    plt.close()
    
    # 2. 03_major_distribution.png - Phân phối chuyên ngành học
    print("- Đang vẽ: 03_major_distribution.png")
    plt.figure(figsize=(10, 6))
    sns.countplot(data=df, y='major', hue='major', palette='viridis', order=df['major'].value_counts().index, legend=False)
    plt.title('Số lượng học viên theo Chuyên ngành học', fontsize=13, fontweight='bold')
    plt.xlabel('Số học viên')
    plt.ylabel('Chuyên ngành')
    plt.savefig(os.path.join(ASM01_OUT_DIR, "03_major_distribution.png"), dpi=150, bbox_inches='tight')
    plt.close()
    
    # 3. 03_country_distribution.png - Phân phối theo Quốc gia
    print("- Đang vẽ: 03_country_distribution.png")
    plt.figure(figsize=(10, 6))
    sns.countplot(data=df, x='country', hue='country', palette='coolwarm', order=df['country'].value_counts().index, legend=False)
    plt.title('Số lượng học viên theo Quốc gia', fontsize=13, fontweight='bold')
    plt.xlabel('Quốc gia')
    plt.ylabel('Số học viên')
    plt.xticks(rotation=45)
    plt.savefig(os.path.join(ASM01_OUT_DIR, "03_country_distribution.png"), dpi=150, bbox_inches='tight')
    plt.close()
    
    # 4. 03_premium_vs_spent.png - Chi tiêu của Premium vs Free
    print("- Đang vẽ: 03_premium_vs_spent.png")
    plt.figure(figsize=(8, 6))
    sns.boxplot(data=df, x='premium_purchased', y='total_spent_usd', palette='Set2', hue='premium_purchased', legend=False)
    plt.title('So sánh Chi tiêu giữa nhóm Free (0) và Premium (1)', fontsize=13, fontweight='bold')
    plt.xlabel('Trạng thái tài khoản Premium')
    plt.ylabel('Tổng chi tiêu (USD)')
    plt.xticks([0, 1], ['Free Member', 'Premium Member'])
    plt.savefig(os.path.join(ASM01_OUT_DIR, "03_premium_vs_spent.png"), dpi=150, bbox_inches='tight')
    plt.close()
    
    # 5. 03_sessions_distribution.png - Tần suất học mỗi tuần
    print("- Đang vẽ: 03_sessions_distribution.png")
    plt.figure(figsize=(10, 6))
    sns.countplot(data=df, x='sessions_per_week', hue='sessions_per_week', palette='crest', legend=False)
    plt.title('Số buổi học truy cập mỗi tuần', fontsize=13, fontweight='bold')
    plt.xlabel('Số buổi học/tuần')
    plt.ylabel('Số lượng')
    plt.savefig(os.path.join(ASM01_OUT_DIR, "03_sessions_distribution.png"), dpi=150, bbox_inches='tight')
    plt.close()
    
    # 6. 03_quizzes_vs_completion.png - Mối liên hệ làm quiz và hoàn thành khóa học (Mẫu 5000 dòng)
    print("- Đang vẽ: 03_quizzes_vs_completion.png")
    plt.figure(figsize=(10, 6))
    sns.regplot(data=df_sub, x='quizzes_taken', y='completion_rate', scatter_kws={'alpha':0.4, 'color':'#9b59b6'}, line_kws={'color':'#e74c3c'})
    plt.title('Liên quan giữa số bài kiểm tra làm và tỷ lệ hoàn thành (Mẫu 5,000 dòng)', fontsize=13, fontweight='bold')
    plt.xlabel('Số bài kiểm tra đã làm (Quizzes Taken)')
    plt.ylabel('Tỷ lệ hoàn thành (Completion Rate)')
    plt.savefig(os.path.join(ASM01_OUT_DIR, "03_quizzes_vs_completion.png"), dpi=150, bbox_inches='tight')
    plt.close()
    
    # 7. 03_heatmap_correlation.png - Heatmap tương quan các biến số
    print("- Đang vẽ: 03_heatmap_correlation.png")
    plt.figure(figsize=(12, 10))
    numeric_cols = [
        'age', 'signup_days_ago', 'sessions_per_week', 'avg_session_minutes',
        'videos_watched', 'quizzes_taken', 'forum_posts', 'completion_rate',
        'courses_enrolled', 'assignments_submitted', 'total_spent_usd', 'total_weekly_minutes'
    ]
    corr_matrix = df[numeric_cols].corr()
    sns.heatmap(corr_matrix, annot=True, cmap='RdBu_r', fmt='.2f', vmin=-1, vmax=1, linewidths=0.5)
    plt.title('Bản đồ nhiệt tương quan (Correlation Heatmap)', fontsize=14, fontweight='bold')
    plt.savefig(os.path.join(ASM01_OUT_DIR, "03_heatmap_correlation.png"), dpi=150, bbox_inches='tight')
    plt.close()
    
    # ====================================================
    # 8. Interactive Plotly Plots (HTML)
    # ====================================================
    print("\n--- BẮT ĐẦU TẠO BIỂU ĐỒ TƯƠNG TÁC (HTML) ---")
    
    # Tải mẫu 10,000 dòng cho biểu đồ tương tác để tệp HTML nhẹ hơn và mượt mà hơn
    df_plotly_sub = df.sample(n=10000, random_state=42)
    
    # 8.1 03_interactive_scatter.html - Scatter Plot tương tác
    print("- Đang tạo: 03_interactive_scatter.html")
    fig_scatter = px.scatter(
        df_plotly_sub,
        x='avg_session_minutes',
        y='completion_rate',
        color='premium_purchased',
        hover_data=['age', 'major', 'country', 'total_spent_usd'],
        labels={
            'avg_session_minutes': 'Thời lượng trung bình mỗi phiên (Phút)',
            'completion_rate': 'Tỷ lệ hoàn thành khóa học (0 - 1.0)',
            'premium_purchased': 'Tài khoản Premium (1=Có, 0=Không)'
        },
        title='Phân tích thời lượng học tập trung bình vs Tỷ lệ hoàn thành (Mẫu 10,000 học viên)'
    )
    fig_scatter.update_layout(title_font_size=16, template='plotly_white')
    fig_scatter.write_html(os.path.join(ASM01_OUT_DIR, "03_interactive_scatter.html"))
    
    # 8.2 03_sunburst.html - Biểu đồ phân cấp tương tác
    print("- Đang tạo: 03_sunburst.html")
    # Tổng hợp dữ liệu trước khi vẽ sunburst để biểu đồ gọn và vẽ nhanh
    sun_data = df.groupby(['country', 'major', 'premium_purchased']).size().reset_index(name='học_viên_số_lượng')
    # Áp dụng nhãn rõ nghĩa cho Premium
    sun_data['premium_purchased'] = sun_data['premium_purchased'].map({1: 'Premium User', 0: 'Free User'})
    
    fig_sun = px.sunburst(
        sun_data,
        path=['country', 'major', 'premium_purchased'],
        values='học_viên_số_lượng',
        color='học_viên_số_lượng',
        color_continuous_scale='YlGnBu',
        title='Cấu trúc phân cấp học viên: Quốc gia -> Ngành học -> Trạng thái Premium'
    )
    fig_sun.update_layout(title_font_size=16)
    fig_sun.write_html(os.path.join(ASM01_OUT_DIR, "03_sunburst.html"))
    
    print("\nHoàn thành mô-đun 03_eda_visualization thành công!")

if __name__ == "__main__":
    main()
