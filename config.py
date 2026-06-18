import os

# Đường dẫn tệp dữ liệu gốc và các thư mục đầu ra
DATASET_PATH = "learnx_user_behavior_dataset_10M.csv"

ASM01_OUT_DIR = os.path.join("Asm01", "output")
ASM02_OUT_DIR = os.path.join("Asm02", "output")
FINAL_OUT_DIR = os.path.join("Final", "output")

# Đảm bảo các thư mục đầu ra tồn tại
os.makedirs(ASM01_OUT_DIR, exist_ok=True)
os.makedirs(ASM02_OUT_DIR, exist_ok=True)
os.makedirs(FINAL_OUT_DIR, exist_ok=True)

# Định nghĩa các phân tầng lấy mẫu (Sampling Tiers)
SAMPLE_ASM01 = 1_000_000      # 1M dòng cho phân tích khám phá (EDA, outliers)
SAMPLE_ASM02 = 1_000_000      # 1M dòng cho phân cụm (Clustering)
SAMPLE_SILHOUETTE = 5_000     # 5K dòng cho tính điểm Silhouette nhanh
SAMPLE_MODEL = 500_000        # 500K dòng cho huấn luyện mô hình dự báo
SAMPLE_DASHBOARD = 200_000    # 200K dòng để Dashboard chạy nhanh, mượt mà

# Bản đồ kiểu dữ liệu để tối ưu hóa bộ nhớ (Dtype Optimization)
DTYPE_MAP = {
    'user_id': 'int32',
    'age': 'int8',
    'country': 'category',
    'major': 'category',
    'signup_days_ago': 'int16',
    'sessions_per_week': 'int8',
    'avg_session_minutes': 'float32',
    'videos_watched': 'int16',
    'quizzes_taken': 'int16',
    'forum_posts': 'int16',
    'completion_rate': 'float32',
    'courses_enrolled': 'int8',
    'assignments_submitted': 'int16',
    'premium_purchased': 'int8',
    'total_spent_usd': 'float32',
    'discount_used': 'int8',
    'ai_recommend_click': 'int16',
    'ai_recommend_enroll': 'int16',
    'churn_risk': 'int8',
    'future_purchase': 'int8'
}
