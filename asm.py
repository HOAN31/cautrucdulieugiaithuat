# Import thư viện pandas để xử lý và phân tích dữ liệu dạng bảng (DataFrame)
import pandas as pd
# Import thư viện matplotlib.pyplot để tạo các khung hình và tùy chỉnh biểu đồ cơ bản
import matplotlib.pyplot as plt
# Import thư viện seaborn để vẽ các biểu đồ thống kê trực quan, màu sắc đẹp hơn
import seaborn as sns

# ==========================================
# BƯỚC 1: ĐỌC VÀ KIỂM TRA DỮ LIỆU
# ==========================================

# In ra màn hình thông báo đang đọc dữ liệu để người dùng biết chương trình đang chạy
print("Đang đọc dữ liệu...")
# Đọc toàn bộ dữ liệu từ file CSV vào một biến DataFrame tên là df (Nhớ đổi tên file cho đúng)
df = pd.read_csv('learnx_user_behavior_dataset_10M.csv')

# In ra số lượng dòng (bản ghi) và cột (thuộc tính) của tập dữ liệu
print(f"Số lượng bản ghi: {df.shape[0]} dòng, {df.shape[1]} cột")
# Hiển thị thông tin tổng quan: tên cột, số lượng giá trị khác null, kiểu dữ liệu và dung lượng RAM sử dụng
df.info()

# ==========================================
# BƯỚC 2: LÀM SẠCH VÀ KIỂM TRA DỮ LIỆU (DATA CLEANING & VALIDATION)
# ==========================================

print("\n--- 2.1 KIỂM TRA NULL VÀ DUPLICATES ---")
print("Số lượng dữ liệu thiếu ở mỗi cột:\n", df.isnull().sum())
duplicate_count = df.duplicated().sum()
print(f"Số lượng dòng trùng lặp: {duplicate_count}")

if duplicate_count > 0:
    df.drop_duplicates(inplace=True)
    print("Đã xóa các dòng dữ liệu trùng lặp.")

print("\n--- 2.2 RÀ SOÁT LỖI LOGIC THỰC TẾ (DATA VALIDATION) ---")
# 1. Kiểm tra tuổi vô lý (tuổi < 0)
invalid_age = df[df['age'] <= 0]
print(f"- Số dòng có tuổi <= 0: {len(invalid_age)}")

# 2. Kiểm tra tỷ lệ hoàn thành vô lý (completion_rate < 0 hoặc > 1)
invalid_completion = df[(df['completion_rate'] < 0) | (df['completion_rate'] > 1.0)]
print(f"- Số dòng có tỷ lệ hoàn thành vô lý (> 1 hoặc < 0): {len(invalid_completion)}")

# 3. Kiểm tra thời gian âm (avg_session_minutes < 0)
invalid_time = df[df['avg_session_minutes'] < 0]
print(f"- Số dòng có thời gian học âm: {len(invalid_time)}")

# 4. Kiểm tra chi tiêu âm (total_spent_usd < 0)
invalid_spent = df[df['total_spent_usd'] < 0]
print(f"- Số dòng có chi tiêu âm: {len(invalid_spent)}")

# Xử lý: Gom tất cả các chỉ mục (index) bị lỗi và xóa (nếu có)
invalid_indices = pd.concat([invalid_age, invalid_completion, invalid_time, invalid_spent]).index.unique()
if len(invalid_indices) > 0:
    df.drop(index=invalid_indices, inplace=True)
    print(f"\n=> Đã làm sạch! Đã xóa {len(invalid_indices)} dòng chứa dữ liệu logic vô lý.")
else:
    print("\n=> Tuyệt vời! Rà soát cẩn thận cho thấy dữ liệu hoàn toàn hợp lý về mặt logic, không có giá trị bất thường.")

# ==========================================
# ==========================================
# BƯỚC 3: TẠO BIẾN MỚI VÀ LẤY MẪU (SAMPLING)
# ==========================================

# Tạo cột mới 'total_weekly_minutes' bằng cách nhân số phiên học/tuần với thời gian trung bình/phiên
df['total_weekly_minutes'] = df['sessions_per_week'] * df['avg_session_minutes']
# Tạo cột mới 'signup_month' để nhóm người dùng theo tháng đăng ký (chia lấy phần nguyên số ngày cho 30)
df['signup_month'] = df['signup_days_ago'] // 30

# Do 10 triệu dòng quá nặng để vẽ biểu đồ, ta dùng hàm sample() để lấy ngẫu nhiên 100,000 dòng
# Tham số random_state=42 giúp kết quả lấy ngẫu nhiên luôn giống nhau ở mọi lần chạy (đảm bảo tính nhất quán)
df_sample = df.sample(n=100000, random_state=42)

# ==========================================
# ==========================================
# BƯỚC 4: TRỰC QUAN HÓA DỮ LIỆU (TÁCH RỜI TỪNG BIỂU ĐỒ)
# ==========================================

# Thiết lập giao diện có nền lưới trắng (whitegrid)
sns.set_theme(style="whitegrid")
print("\nĐang hiển thị các biểu đồ (Hãy tắt cửa sổ biểu đồ hiện tại để xem biểu đồ tiếp theo)...")

# --- Biểu đồ 1: Phân phối thời gian học ---
plt.figure(figsize=(10, 6))
sns.histplot(df_sample['total_weekly_minutes'], bins=50, kde=True, color='skyblue')
plt.title('Phân phối Tổng thời gian học mỗi tuần', fontsize=14, fontweight='bold')
plt.xlabel('Tổng thời gian (Phút)')
plt.ylabel('Số lượng người dùng')
plt.tight_layout()
plt.show() 

# --- Biểu đồ 2: Tần suất truy cập mỗi tuần ---
plt.figure(figsize=(10, 6))
# Đã fix lỗi cảnh báo palette bằng cách thêm hue và legend=False
sns.countplot(data=df_sample, x='sessions_per_week', hue='sessions_per_week', palette='viridis', legend=False)
plt.title('Tần suất truy cập mỗi tuần', fontsize=14, fontweight='bold')
plt.xlabel('Số phiên học/tuần')
plt.ylabel('Số lượng')
plt.tight_layout()
plt.show() 

# --- Biểu đồ 3: Phân phối tỷ lệ hoàn thành ---
plt.figure(figsize=(10, 6))
sns.histplot(df_sample['completion_rate'], bins=40, kde=True, color='lightgreen')
plt.title('Phân phối tỷ lệ hoàn thành khóa học', fontsize=14, fontweight='bold')
plt.xlabel('Tỷ lệ hoàn thành (0 - 1.0)')
plt.ylabel('Số lượng')
plt.tight_layout()
plt.show() 

# --- Biểu đồ 4: Xu hướng học theo thời gian ---
plt.figure(figsize=(10, 6))
trend_data = df_sample.groupby('signup_month')['user_id'].count()
sns.lineplot(x=trend_data.index, y=trend_data.values, marker='o', color='coral')
plt.title('Xu hướng đăng ký tài khoản (Theo tháng trước đây)', fontsize=14, fontweight='bold')
plt.gca().invert_xaxis() # Lật ngược trục X 
plt.xlabel('Số tháng trước đây')
plt.ylabel('Số người đăng ký mới')
plt.tight_layout()
plt.show()

# ==========================================
# BƯỚC 5: PHÁT HIỆN HÀNH VI BẤT THƯỜNG (OUTLIERS)
# (Lưu ý: Phần này dùng biến df gốc 10 triệu dòng để đếm chính xác, không dùng df_sample)
# ==========================================

# In ra tiêu đề phần phân tích bất thường
print("\n=== KẾT QUẢ PHÂN TÍCH HÀNH VI BẤT THƯỜNG ===")

# Sử dụng hàm quantile(0.25) để tìm giá trị Tứ phân vị thứ nhất (Q1 - 25% người dùng học ít hơn mức này)
Q1 = df['total_weekly_minutes'].quantile(0.25)
# Sử dụng hàm quantile(0.75) để tìm giá trị Tứ phân vị thứ ba (Q3 - 75% người dùng học ít hơn mức này)
Q3 = df['total_weekly_minutes'].quantile(0.75)
# Tính Khoảng tứ phân vị (Interquartile Range - IQR) là khoảng cách giữa Q3 và Q1
IQR = Q3 - Q1
# Tính toán Ngưỡng trên (Upper Bound). Theo công thức thống kê, vượt qua mức này được xem là dị biệt
upper_bound = Q3 + 1.5 * IQR

# Lọc các dòng trong tập dữ liệu có tổng thời gian học lớn hơn ngưỡng trên đã tính
power_learners = df[df['total_weekly_minutes'] > upper_bound]
# Dùng hàm len() để đếm số người dùng, định dạng {:,} để chèn dấu phẩy phân cách hàng nghìn cho dễ đọc
print(f"1. Nhóm 'Học cực kỳ nhiều' (> {upper_bound:.2f} phút/tuần): {len(power_learners):,} người")

# Thiết lập bộ lọc kết hợp (&): Đăng ký từ 5 khóa trở lên, nhưng xem tối đa 2 video, và hoàn thành dưới 5%
hoarders = df[(df['courses_enrolled'] >= 5) & (df['videos_watched'] <= 2) & (df['completion_rate'] < 0.05)]
# In ra số lượng người dùng thỏa mãn điều kiện tích trữ (mua/đăng ký nhưng bỏ xó)
print(f"2. Nhóm 'Đăng ký nhiều nhưng không học': {len(hoarders):,} người")

# Dùng hàm quantile(0.99) để tìm mức chi tiêu chuẩn lọt vào Top 1% (những "khách VIP")
top_1_percent_spent = df['total_spent_usd'].quantile(0.99)
# Lọc những người dùng có tổng chi tiêu lọt Top 1% NHƯNG tỷ lệ hoàn thành khóa học lại quá thấp (<10%)
abnormal_spenders = df[(df['total_spent_usd'] >= top_1_percent_spent) & (df['completion_rate'] < 0.10)]
# In ra số lượng nhóm khách hàng vung tiền nhiều nhưng học ít
print(f"3. Nhóm 'Chi tiêu bất thường' (Chi > {top_1_percent_spent:.2f} USD nhưng ít học): {len(abnormal_spenders):,} người")