import subprocess
import os
import sys
import time

# Reconfigure stdout for UTF-8 encoding in Windows terminal
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        pass

from utils import print_section

def run_script(script_path):
    """Chạy một kịch bản python bằng subprocess và in log"""
    print(f"\n>>> ĐANG CHẠY: {script_path}...")
    start_time = time.time()
    
    # Thiết lập PYTHONPATH để import được config và utils từ thư mục gốc
    env = os.environ.copy()
    env["PYTHONPATH"] = os.getcwd()
    
    # Sử dụng python tương ứng với môi trường hiện tại
    result = subprocess.run([sys.executable, script_path], capture_output=False, env=env)
    
    elapsed = time.time() - start_time
    if result.returncode == 0:
        print(f"✅ THÀNH CÔNG: {script_path} (Thời gian chạy: {elapsed:.2f}s)")
        return True
    else:
        print(f"❌ THẤT BẠI: {script_path} với mã lỗi {result.returncode} (Thời gian chạy: {elapsed:.2f}s)")
        return False

def main():
    print_section("LearnX 10M Dataset Analytics - Master Pipeline")
    print("Bắt đầu chạy tuần tự toàn bộ quy trình phân tích...")
    
    start_pipeline = time.time()
    
    # Danh sách các tập lệnh phân tích theo thứ tự thực hiện logic
    pipeline_scripts = [
        # Stage 1: Khám phá dữ liệu
        os.path.join("Asm01", "01_data_overview.py"),
        os.path.join("Asm01", "02_data_cleaning.py"),
        os.path.join("Asm01", "03_eda_visualization.py"),
        os.path.join("Asm01", "04_outlier_detection.py"),
        
        # Stage 2: Phân cụm & Trực quan nâng cao
        os.path.join("Asm02", "05_correlation_analysis.py"),
        os.path.join("Asm02", "06_clustering.py"),
        os.path.join("Asm02", "07_advanced_visualization.py"),
        
        # Stage 3: Huấn luyện mô hình & Giải thích
        os.path.join("Final", "09_predictive_model.py"),
        os.path.join("Final", "10_model_explanation.py")
    ]
    
    success_count = 0
    for script in pipeline_scripts:
        if not os.path.exists(script):
            print(f"⚠️ CẢNH BÁO: Không tìm thấy file {script}. Bỏ qua...")
            continue
            
        success = run_script(script)
        if success:
            success_count += 1
        else:
            print("🛑 Dừng pipeline do lỗi nghiêm trọng ở mô-đun trước.")
            sys.exit(1)
            
    total_elapsed = time.time() - start_pipeline
    
    print("\n" + "=" * 50)
    print(" TỔNG KẾT PIPELINE HOÀN THÀNH ")
    print("=" * 50)
    print(f"- Đã chạy thành công: {success_count}/{len(pipeline_scripts)} kịch bản phân tích ngoại tuyến.")
    print(f"- Tổng thời gian thực thi pipeline: {total_elapsed:.2f} giây.")
    print("\n👉 Bước tiếp theo: Khởi động Dashboard bằng lệnh:")
    print("   python Final/08_dashboard.py")
    print("   Truy cập trên trình duyệt: http://127.0.0.1:8050")
    print("=" * 50 + "\n")

if __name__ == "__main__":
    main()
