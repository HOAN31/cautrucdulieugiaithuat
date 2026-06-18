import os
import pandas as pd
import numpy as np
import sys
from config import DATASET_PATH, ASM01_OUT_DIR, DTYPE_MAP
from utils import print_section, save_report

def main():
    print_section("01_data_overview: Tổng quan dữ liệu & Tối ưu hóa bộ nhớ")
    
    # 1. Đọc thử dữ liệu mà KHÔNG tối ưu hóa kiểu dữ liệu (chỉ đọc 1000 dòng để lấy kiểu mặc định)
    df_temp = pd.read_csv(DATASET_PATH, nrows=1000)
    default_dtypes = df_temp.dtypes
    
    # 2. Đọc toàn bộ 10 triệu dòng có và không có ép kiểu tối ưu hóa để so sánh dung lượng RAM
    # (Để tránh tràn RAM, ta ước tính dung lượng RAM mặc định bằng cách nhân dung lượng mẫu 100K dòng)
    print("Đang đọc mẫu 100,000 dòng để ước tính dung lượng bộ nhớ...")
    df_sample_default = pd.read_csv(DATASET_PATH, nrows=100000)
    mem_sample_default = df_sample_default.memory_usage(deep=True).sum()
    estimated_total_mem_default = mem_sample_default * 100  # Nhân 100 lần lên cho 10 triệu dòng
    
    # Đọc thực tế toàn bộ dữ liệu có tối ưu hóa kiểu dữ liệu
    print("Đang đọc toàn bộ dữ liệu 10M dòng với kiểu dữ liệu tối ưu hóa...")
    df_optimized = pd.read_csv(DATASET_PATH, dtype=DTYPE_MAP)
    actual_total_mem_optimized = df_optimized.memory_usage(deep=True).sum()
    
    # 3. Tính toán thông tin các cột
    print("\nĐang tính toán thống kê chi tiết các cột dữ liệu...")
    column_info_list = []
    for col in df_optimized.columns:
        non_null_cnt = int(df_optimized[col].notnull().sum())
        null_cnt = int(df_optimized[col].isnull().sum())
        unique_cnt = int(df_optimized[col].nunique())
        
        orig_dtype = str(default_dtypes[col])
        opt_dtype = str(df_optimized[col].dtype)
        
        # Ước tính dung lượng bộ nhớ cột gốc (tính trên 10M dòng)
        mem_col_sample_orig = df_sample_default[col].memory_usage(deep=True)
        # Giảm dung lượng index trong memory_usage bằng cách chỉ lấy dung lượng dữ liệu thực tế
        if isinstance(df_sample_default[col], pd.Series):
            mem_col_sample_orig = df_sample_default[col].memory_usage(index=False, deep=True)
        estimated_col_mem_orig = mem_col_sample_orig * 100
        
        # Dung lượng thực tế cột tối ưu
        opt_col_mem = df_optimized[col].memory_usage(index=False, deep=True)
        
        column_info_list.append({
            'column_name': col,
            'dtype_original': orig_dtype,
            'dtype_optimized': opt_dtype,
            'non_null_count': non_null_cnt,
            'null_count': null_cnt,
            'unique_values': unique_cnt,
            'est_memory_mb_original': round(estimated_col_mem_orig / (1024 * 1024), 2),
            'memory_mb_optimized': round(opt_col_mem / (1024 * 1024), 2),
            'memory_saving_percent': round((1 - opt_col_mem / max(1, estimated_col_mem_orig)) * 100, 2)
        })
        
    df_cols = pd.DataFrame(column_info_list)
    
    # 4. Tạo bảng báo cáo tổng quan dữ liệu
    summary_data = {
        'metric': [
            'Tổng số dòng (rows)', 
            'Tổng số cột (columns)', 
            'Dung lượng RAM ước tính mặc định (MB)', 
            'Dung lượng RAM thực tế tối ưu hóa (MB)',
            'Tỷ lệ tiết kiệm RAM tổng thể (%)'
        ],
        'value': [
            len(df_optimized),
            len(df_optimized.columns),
            round(estimated_total_mem_default / (1024 * 1024), 2),
            round(actual_total_mem_optimized / (1024 * 1024), 2),
            round((1 - actual_total_mem_optimized / estimated_total_mem_default) * 100, 2)
        ]
    }
    df_summary = pd.DataFrame(summary_data)
    
    # In kết quả ra màn hình
    print("\n--- BÁO CÁO TỔNG QUAN HỆ THỐNG ---")
    for idx, row in df_summary.iterrows():
        print(f"- {row['metric']}: {row['value']}")
        
    # Lưu báo cáo vào các tệp tin CSV
    save_report(df_summary, os.path.join(ASM01_OUT_DIR, "data_overview_summary.csv"))
    save_report(df_cols, os.path.join(ASM01_OUT_DIR, "column_info.csv"))
    
    print("\nHoàn thành mô-đun 01_data_overview thành công!")

if __name__ == "__main__":
    main()
