import os
import subprocess
import sys

# Reconfigure stdout for UTF-8 encoding in Windows terminal
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        pass

def main():
    print("=== LEARNX PIPELINE ENVIRONMENT SETUP ===")
    
    # 1. Tạo virtual environment v1
    venv_name = "v1"
    if not os.path.exists(venv_name):
        print(f"Đang khởi tạo virtual environment '{venv_name}'...")
        try:
            subprocess.run([sys.executable, "-m", "venv", venv_name], check=True)
            print(f"✅ Đã tạo venv '{venv_name}' thành công.")
        except subprocess.CalledProcessError as e:
            print(f"❌ Lỗi khởi tạo venv: {e}")
            sys.exit(1)
    else:
        print(f"Virtual environment '{venv_name}' đã tồn tại.")

    # 2. Xác định đường dẫn pip và python trong venv
    if os.name == "nt": # Windows
        pip_path = os.path.join(venv_name, "Scripts", "pip.exe")
        python_path = os.path.join(venv_name, "Scripts", "python.exe")
    else: # Unix/macOS
        pip_path = os.path.join(venv_name, "bin", "pip")
        python_path = os.path.join(venv_name, "bin", "python")

    if not os.path.exists(pip_path):
        print("❌ Lỗi: Không tìm thấy pip trong virtual environment. Có thể venv khởi tạo bị lỗi.")
        sys.exit(1)

    # 3. Nâng cấp pip và cài đặt thư viện từ requirements.txt
    print("\nĐang nâng cấp pip trong venv...")
    try:
        subprocess.run([pip_path, "install", "--upgrade", "pip"], check=True)
    except subprocess.CalledProcessError:
        print("Cảnh báo: Không thể nâng cấp pip. Tiếp tục cài đặt các thư viện...")

    print("\nĐang cài đặt các thư viện phụ thuộc từ requirements.txt...")
    if os.path.exists("requirements.txt"):
        try:
            subprocess.run([pip_path, "install", "-r", "requirements.txt"], check=True)
            print("\n✅ CÀI ĐẶT THÀNH CÔNG TẤT CẢ THƯ VIỆN!")
            print(f"\n👉 Để kích hoạt môi trường venv và bắt đầu chạy dự án:")
            if os.name == "nt":
                print(f"   Kích hoạt:  {venv_name}\\Scripts\\activate")
            else:
                print(f"   Kích hoạt:  source {venv_name}/bin/activate")
            print("   Chạy pipeline: python run_all.py")
            print("   Chạy dashboard: python Final/08_dashboard.py")
        except subprocess.CalledProcessError as e:
            print(f"\n❌ Lỗi khi cài đặt thư viện: {e}")
            print("Gợi ý: Thử cài đặt thủ công: pip install pandas numpy matplotlib seaborn scikit-learn plotly dash scipy")
    else:
        print("❌ Lỗi: Không tìm thấy tệp requirements.txt.")

if __name__ == "__main__":
    main()
