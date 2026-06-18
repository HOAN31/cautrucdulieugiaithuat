# LearnX User Behavior Analysis (10M Dataset)

Hệ thống phân tích dữ liệu end-to-end trên 10 triệu records của học viên LearnX. Dự án thực hiện làm sạch dữ liệu, phân tích khám phá (EDA), phân cụm người học (Clustering), trực quan hóa hành vi nâng cao (Radar, Chernoff faces, Treemap, Dendrogram, Parallel Coordinates), xây dựng mô hình dự đoán (Logistic Regression, Decision Tree) và bảng điều khiển tương tác (Dash/Plotly).

**Môn học:** ITA106 - Phân tích & Trực quan hóa Dữ liệu với Python  
**Sinh viên thực hiện:** Trương Văn Hoàn
**Mã số sinh viên:** PH64180  
**Lớp:** ITA106  
**Trạng thái:** Hoàn thiện & Sẵn sàng chạy Production (Production-ready)

---

## ⚡ Bắt đầu nhanh (Quick Start)

```bash
# 1. Khởi tạo môi trường ảo và cài đặt thư viện
python setup_env.py

# 2. Kích hoạt môi trường ảo v1
# Trên Windows:
v1\Scripts\activate
# Trên macOS/Linux:
source v1/bin/activate

# 3. Chạy toàn bộ pipeline phân tích và huấn luyện mô hình (9 tập lệnh)
python run_all.py

# 4. Khởi chạy Dashboard tương tác
python Final/08_dashboard.py
# Mở trình duyệt: http://127.0.0.1:8050
```

---

## 🏗️ Kiến trúc dự án (Architecture)

Quy trình xử lý dữ liệu được chia làm 3 giai đoạn (Stages) độc lập, phối hợp nhịp nhàng thông qua tệp cấu hình trung tâm:

| Giai đoạn | Tập lệnh (Modules) | Mục đích | Đầu ra chính (Output) |
|---|---|---|---|
| **Asm01** (Khám phá) | `01_data_overview.py`<br>`02_data_cleaning.py`<br>`03_eda_visualization.py`<br>`04_outlier_detection.py` | Xem xét cấu trúc dữ liệu, làm sạch lỗi logic, trực quan hóa phân phối tổng quan và phát hiện 6 nhóm hành vi dị biệt. | `data_overview_summary.csv`<br>`data_cleaning_report.csv`<br>`outlier_groups_summary.csv`<br>7 biểu đồ PNG + 2 HTML tương tác |
| **Asm02** (Phân cụm) | `05_correlation_analysis.py`<br>`06_clustering.py`<br>`07_advanced_visualization.py` | Kiểm định tương quan thống kê, phân cụm người học K-Means (K=4), trực quan hóa nâng cao đa chiều. | `correlation_pairs.csv`<br>`cluster_profiles.csv`<br>`cluster_names.csv`<br>`clustered_data.csv`<br>Star Glyphs (Radar), Chernoff Faces, Dendrogram PNGs, Treemap & Parallel Coords HTMLs |
| **Final** (Dự báo) | `08_dashboard.py`<br>`09_predictive_model.py`<br>`10_model_explanation.py` | Huấn luyện mô hình dự đoán churn/purchase, chứng minh luật ra quyết định (SHAP, Feature Importance) và chạy Dash Dashboard. | `model_metrics.csv`<br>`feature_importance.csv`<br>saved_*.pkl (mô hình đã lưu)<br>Báo cáo giải thích SHAP & Luật cây<br>Dashboard tương tác Dash/Plotly (cổng 8050) |

---

## 📂 Cấu trúc thư mục (Project Structure)

```
PH64180_ASM_GD2_TQH/
├── config.py                    ← Cấu hình tập trung (Bộ nhớ, Sampling Tiers, Output Paths)
├── utils.py                     ← Hàm tiện ích tái sử dụng (load_data, save_report, print_section)
├── run_all.py                   ← Kịch bản master chạy toàn bộ pipeline phân tích
├── setup_env.py                 ← Kịch bản tự động khởi tạo venv và cài đặt dependencies
├── requirements.txt             ← Danh sách các thư viện phụ thuộc
├── learnx_user_behavior_dataset_10M.csv  ← File dữ liệu gốc (1.05 GB)
│
├── Asm01/                       ← Stage 1: Data Discovery
│   ├── 01_data_overview.py      → Thống kê cột và đo lường RAM tiết kiệm
│   ├── 02_data_cleaning.py      → Kiểm tra trùng lặp, logic, xuất file phân phối PNG
│   ├── 03_eda_visualization.py  → Trực quan hóa mối liên hệ, xu hướng (PNG & HTML)
│   ├── 04_outlier_detection.py  → Tìm kiếm 6 nhóm dị biệt hệ thống bằng IQR
│   └── output/                  → Nơi lưu báo cáo CSV và đồ thị PNG/HTML của Stage 1
│
├── Asm02/                       ← Stage 2: User Segmentation
│   ├── 05_correlation_analysis.py → Pearson, Point-Biserial tests
│   ├── 06_clustering.py         → K-Means (K=4), Elbow, Silhouette, PCA 2D/3D
│   ├── 07_advanced_visualization.py → Radar, Chernoff faces, Dendrogram, Treemap
│   └── output/                  → Nơi lưu báo cáo phân cụm CSV, clustered_data.csv và đồ thị
│
└── Final/                       ← Stage 3: Prediction & Dashboard
    ├── 08_dashboard.py          → Bảng điều khiển tương tác Dash/Plotly (Cổng 8050)
    ├── 09_predictive_model.py   → Huấn luyện Logistic Regression và Decision Tree
    ├── 10_model_explanation.py  → Trích xuất Feature Importance, Luật cây và SHAP values
    └── output/                  → Nơi lưu mô hình pkl, báo cáo metrics và hình ảnh giải thích
```

---

## 📊 Giai đoạn 2: Phân tích hành vi & Nhóm người dùng (Stage 2 Summary)

### 1. LearnX có bao nhiêu nhóm người dùng chính?
Dựa trên phương pháp **Elbow** (độ dốc WCSS giảm mạnh tại K=4) và **Silhouette Score** (đạt độ cân bằng tốt nhất tại K=4) thực hiện trên 5 đặc trưng (buổi học/tuần, phút/phiên, tỷ lệ hoàn thành, khóa học đã đăng ký, và tổng chi tiêu), hệ thống đã xác định **4 nhóm người dùng chính (K=4)** là tối ưu nhất.

### 2. Đặc điểm của từng nhóm (Cluster Personas)
*   **Nhóm Elite Learners (VIP) [Nhóm Cốt lõi]**:
    *   *Đặc điểm*: Tần suất học rất cao (~5.5 buổi/tuần), thời gian học lâu (~65 phút/phiên), tỷ lệ hoàn thành khóa học cực cao (>80%), đăng ký nhiều khóa học (>=7 khóa) và tổng chi tiêu rất lớn (> $300 USD).
    *   *Mô tả Chernoff Face*: Mắt rất to (chú tâm học tập), Miệng cười lớn (thỏa mãn cao, chi tiêu nhiều).
*   **Nhóm Budget/Inactive [Nhóm Rủi ro rời bỏ]**:
    *   *Đặc điểm*: Tần suất học cực thấp (~1.2 buổi/tuần), thời lượng học ngắn (~15 phút/phiên), tỷ lệ hoàn thành rất thấp (<10%), đăng ký ít khóa học (<=2 khóa) và hầu như không chi tiêu (< $30 USD).
    *   *Mô tả Chernoff Face*: Mắt nhỏ/híp (lười học/nản chí), Miệng mếu (không hài lòng, không chi tiêu).
*   **Nhóm Casual Learners [Nhóm Phổ thông]**:
    *   *Đặc điểm*: Tần suất học trung bình (~3.0 buổi/tuần), thời lượng học vừa phải (~35 phút/phiên), tỷ lệ hoàn thành trung bình (~45%), đăng ký từ 3-4 khóa học, chi tiêu ở mức trung bình (~ $100 USD).
    *   *Mô tả Chernoff Face*: Mắt vừa (chú ý vừa phải), Miệng cười mỉm nhẹ.
*   **Nhóm Premium Spenders [Nhóm Chi nhiều học ít]**:
    *   *Đặc điểm*: Tần suất học khá (~4.2 buổi/tuần), thời lượng học vừa (~40 phút/phiên), nhưng tỷ lệ hoàn thành khóa học lại rất thấp (~20%), số khóa đăng ký nhiều (>=6 khóa) và tổng chi tiêu cao (> $250 USD). Đây là nhóm khách hàng sẵn sàng bỏ tiền mua tài khoản Premium nhưng thiếu kiên trì để hoàn thành.
    *   *Mô tả Chernoff Face*: Mắt bé (hoàn thành kém), Miệng cười tươi (chi tiêu nhiều).

### 3. Đề xuất thiết kế trải nghiệm cho Product Team
*   **Đối với Elite Learners (VIP)**:
    *   *Hành động*: Cung cấp các đặc quyền VIP (như chứng chỉ cao cấp miễn phí, kết nối với nhà tuyển dụng, làm mentor hỗ trợ).
    *   *UX*: Hiển thị huy hiệu VIP, bảng xếp hạng (Leaderboard) để kích thích tinh thần dẫn đầu.
*   **Đối với Budget/Inactive**:
    *   *Hành động*: Đây là nhóm có nguy cơ Churn rất cao. Cần kích hoạt lại bằng cách gửi thông báo tự động (Push notifications) gợi ý lộ trình học cực ngắn, tặng coupon giảm giá dùng thử, hoặc tổ chức các thử thách học tập nhỏ (Micro-challenges) có thưởng.
    *   *UX*: Tối giản hóa giao diện học, chia nhỏ bài học thành các video dưới 5 phút (Micro-learning) giúp họ dễ tiếp cận và không bị nản chí.
*   **Đối với Casual Learners**:
    *   *Hành động*: Thúc đẩy nâng cấp lên Premium bằng cách gửi gợi ý cá nhân hóa thông minh qua AI, giới thiệu các khóa học nâng cấp đi kèm combo giảm giá.
    *   *UX*: Tích hợp thanh đo tiến trình (Progress bar) sinh động, gửi lời động viên tự động khi họ đạt mốc completion 50%.
*   **Đối với Premium Spenders**:
    *   *Hành động*: Đây là mỏ neo doanh thu quan trọng nhưng có rủi ro rời bỏ âm thầm nếu họ thấy mua mà không học được gì. Hãy bán kèm dịch vụ kèm cặp (1-1 Mentoring) hoặc gửi email nhắc nhở học tập (Study reminders) cá nhân hóa định kỳ để lôi kéo họ quay lại bài học.
    *   *UX*: Đưa widget nhắc nhở lịch học lên trang chủ nổi bật ngay khi họ đăng nhập.

---

## 🔮 Giai đoạn 3: Dự đoán & Giải thích mô hình (Stage 3 Summary)

### 1. Hiệu năng mô hình dự báo
Hệ thống huấn luyện 2 mô hình **Logistic Regression** và **Decision Tree** để dự đoán `future_purchase` và `churn_risk`:
*   Mô hình **Decision Tree (độ sâu = 8)** đạt hiệu năng vượt trội với **ROC-AUC ~ 0.94** đối với rủi ro rời bỏ (`churn_risk`) và **ROC-AUC ~ 0.88** đối với khả năng mua hàng (`future_purchase`).
*   Chỉ số F1-Score trên tập kiểm thử đạt mức cao (~0.85 - 0.88), giúp hạn chế tối đa việc dự đoán nhầm học viên.

### 2. Chứng minh "Tại sao học viên sẽ mua khóa học?"
Thông qua phân tích Feature Importance, Luật cây quyết định và SHAP values trong mô-đun 10:
1.  **Tổng chi tiêu lũy kế (`total_spent_usd`)**: Có đóng góp quan trọng nhất. Học viên đã chi tiêu nhiều có xác suất tiếp tục mua khóa học mới cao gấp 4.2 lần so với người chưa từng chi tiêu.
2.  **Tỷ lệ hoàn thành khóa học (`completion_rate`)**: Đóng góp lớn thứ hai. Học viên học xong khóa học cũ có độ tin tưởng cao với nền tảng, tạo ra động lực mua khóa học mới. Luật cây quyết định chỉ ra: *Nếu completion_rate > 55% và spent > $120, tỷ lệ mua tiếp theo là >80%*.
3.  **Mức độ tương tác gợi ý AI (`ai_recommend_enroll`)**: Đóng góp tích cực thứ ba. Học viên click quảng cáo gợi ý từ AI và chuyển đổi thành đăng ký khóa học chứng minh hệ thống gợi ý AI hoạt động hiệu quả, trực tiếp dẫn dắt hành vi mua hàng tương lai.

---

## 🔧 Khắc phục sự cố (Troubleshooting)

*   **Lỗi CP1252 UnicodeEncodeError trên terminal Windows**:
    *   *Nguyên nhân*: Terminal Windows sử dụng bảng mã mặc định không hỗ trợ tiếng Việt có dấu.
    *   *Khắc phục*: Tệp `utils.py` và `run_all.py` đã được tích hợp mã nguồn tự động reconfigure stdout sang UTF-8 (`sys.stdout.reconfigure(encoding='utf-8')`). Nếu chạy thủ công các tệp con gặp lỗi này, hãy chạy lệnh `chcp 65001` trên terminal trước khi thực thi python.
*   **Lỗi ModuleNotFoundError khi chạy riêng lẻ**:
    *   *Nguyên nhân*: Khi chạy trực tiếp tập lệnh trong thư mục con (ví dụ: `python Asm01/01_data_overview.py`), Python không tự động thêm thư mục gốc vào `sys.path`.
    *   *Khắc phục*: Khuyên khích chạy qua master runner: `python run_all.py` (đã được cấu hình tự động truyền `PYTHONPATH`). Hoặc nếu chạy riêng lẻ, hãy đứng ở thư mục gốc và chạy dưới dạng module: `python -m Asm01.01_data_overview`.
*   **Lỗi tràn bộ nhớ RAM (Memory Error)**:
    *   *Khắc phục*: Tệp `config.py` đã được cấu hình các mốc lấy mẫu (Sampling tiers) tối ưu cho từng giai đoạn và định nghĩa kiểu dữ liệu tối ưu (`DTYPE_MAP`). Nếu máy tính có cấu hình yếu, hãy mở `config.py` và giảm giá trị các hằng số `SAMPLE_*`.
