import os
import sys
import pandas as pd
import numpy as np

# Reconfigure stdout for UTF-8 encoding in Windows terminal
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        pass

from config import DATASET_PATH, DTYPE_MAP

def print_section(title):
    """In tiêu đề phân đoạn rõ ràng trong terminal"""
    print("\n" + "=" * 50)
    print(f" {title.upper()} ")
    print("=" * 50)

def load_data(sample_size=None, random_state=42):
    """
    Đọc dữ liệu với tối ưu hóa bộ nhớ RAM và tùy chọn lấy mẫu ngẫu nhiên (Sampling).
    """
    if not os.path.exists(DATASET_PATH):
        raise FileNotFoundError(f"Không tìm thấy tập dữ liệu tại: {DATASET_PATH}")
        
    print(f"Đang đọc dữ liệu từ {DATASET_PATH}...")
    
    # Đọc dữ liệu áp dụng DTYPE_MAP để tiết kiệm bộ nhớ RAM (>80% RAM saving)
    df = pd.read_csv(DATASET_PATH, dtype=DTYPE_MAP)
    
    # Feature Engineering dùng chung cho toàn bộ pipeline
    if 'total_weekly_minutes' not in df.columns:
        df['total_weekly_minutes'] = (df['sessions_per_week'] * df['avg_session_minutes']).astype('float32')
    if 'signup_month' not in df.columns:
        df['signup_month'] = (df['signup_days_ago'] // 30).astype('int16')
        
    if sample_size is not None and sample_size < len(df):
        print(f"Đang lấy mẫu ngẫu nhiên {sample_size:,} dòng (random_state={random_state})...")
        df = df.sample(n=sample_size, random_state=random_state).reset_index(drop=True)
    else:
        print(f"Đã tải toàn bộ tập dữ liệu gồm {len(df):,} dòng.")
        
    return df

def save_report(df, filepath):
    """Lưu DataFrame báo cáo thành tệp CSV"""
    dir_name = os.path.dirname(filepath)
    if dir_name:
        os.makedirs(dir_name, exist_ok=True)
    df.to_csv(filepath, index=False)
    print(f"Đã xuất báo cáo: {filepath}")
