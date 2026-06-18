import os
import sys
import zipfile
import shutil

# Reconfigure stdout for UTF-8 encoding in Windows terminal
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        pass

def zip_directory(folder_path, zip_path):
    """Nén đệ quy một thư mục thành tệp zip, giữ nguyên đường dẫn tương đối bên trong"""
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(folder_path):
            # Bỏ qua thư mục ảo v1 hoặc các cache của python
            if 'v1' in root or '__pycache__' in root or '.git' in root:
                continue
            for file in files:
                file_path = os.path.join(root, file)
                # Đường dẫn tương đối từ folder_path
                arcname = os.path.relpath(file_path, os.path.dirname(folder_path))
                zipf.write(file_path, arcname)
    print(f"✅ Đã nén thành công: {zip_path}")

def main():
    masv = "PH64180"
    asm01_zip = f"ITA106_{masv}_Asm01.zip"
    asm02_zip = f"ITA106_{masv}_Asm02.zip"
    final_zip = f"ITA106_{masv}_Final.zip"
    
    print("=== TIẾN HÀNH ĐÓNG GÓI BÀI NỘP LMS ===")
    
    # 1. Sao chép walkthrough.md từ artifacts về thư mục gốc nếu tồn tại
    artifact_walkthrough = r"C:\Users\ACER\.gemini\antigravity\brain\5ff0defa-578b-40e3-968c-c076edb69722\walkthrough.md"
    if os.path.exists(artifact_walkthrough):
        shutil.copyfile(artifact_walkthrough, "walkthrough.md")
        print("✅ Đã sao chép walkthrough.md về thư mục làm việc.")
        
    # 2. Nén Asm01
    if os.path.exists("Asm01"):
        zip_directory("Asm01", asm01_zip)
    else:
        print("❌ Lỗi: Không tìm thấy thư mục Asm01 để nén.")
        
    # 3. Nén Asm02
    if os.path.exists("Asm02"):
        zip_directory("Asm02", asm02_zip)
    else:
        print("❌ Lỗi: Không tìm thấy thư mục Asm02 để nén.")
        
    # 4. Nén tệp Master Final.zip chứa tất cả tài nguyên yêu cầu
    print("\nĐang tạo tệp nén tổng thể Final...")
    with zipfile.ZipFile(final_zip, 'w', zipfile.ZIP_DEFLATED) as master_zip:
        # Thêm các file đơn lẻ ở thư mục gốc
        root_files = [
            "config.py",
            "utils.py",
            "run_all.py",
            "setup_env.py",
            "requirements.txt",
            "README.md",
            "REFACTORING_COMPLETION_REPORT.md",
            "walkthrough.md"
        ]
        
        for file in root_files:
            if os.path.exists(file):
                master_zip.write(file, file)
                print(f"  + Đã thêm vào Final: {file}")
                
        # Thêm 2 tệp zip con
        if os.path.exists(asm01_zip):
            master_zip.write(asm01_zip, asm01_zip)
            print(f"  + Đã thêm vào Final: {asm01_zip}")
        if os.path.exists(asm02_zip):
            master_zip.write(asm02_zip, asm02_zip)
            print(f"  + Đã thêm vào Final: {asm02_zip}")
            
        # Thêm đệ quy thư mục Final
        if os.path.exists("Final"):
            for root, dirs, files in os.walk("Final"):
                if '__pycache__' in root:
                    continue
                for file in files:
                    file_path = os.path.join(root, file)
                    # Bỏ qua tệp tin dữ liệu cồng kềnh nếu nằm nhầm trong Final
                    if file.endswith('.csv') and os.path.getsize(file_path) > 10 * 1024 * 1024:
                        continue
                    arcname = os.path.relpath(file_path, os.getcwd())
                    master_zip.write(file_path, arcname)
            print("  + Đã thêm đệ quy thư mục: Final/")
            
    print(f"\n🎉 HOÀN THÀNH ĐÓNG GÓI! Tệp nén tổng thể: {final_zip}")
    print("Bạn có thể nộp tệp này trực tiếp lên hệ thống LMS.")

if __name__ == "__main__":
    main()
