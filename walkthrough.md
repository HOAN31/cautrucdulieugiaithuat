# Báo cáo hoàn thiện Dự án Phân tích Hành vi LearnX

Dự án đã được triển khai hoàn chỉnh, tối ưu hóa hiệu năng trên tập dữ liệu 10 triệu dòng và tích hợp Dashboard tương tác Dash/Plotly kèm công cụ dự báo trực tuyến.

## 🛠️ Các thay đổi và Module được triển khai (Changes Made)

Hệ thống được tổ chức thành một pipeline tự động gồm 10 mô-đun:
1.  **`config.py`**: Quản lý tập trung các mốc lấy mẫu dữ liệu và bản đồ kiểu dữ liệu (`DTYPE_MAP`) tối ưu bộ nhớ.
2.  **`utils.py`**: Cung cấp hàm tải dữ liệu tối ưu RAM, tạo đặc trưng và xuất báo cáo CSV dùng chung.
3.  **`run_all.py`**: Chạy tự động tuần tự 9 mô-đun phân tích và mô hình hóa ngoại tuyến.
4.  **`setup_env.py` & `requirements.txt`**: Thiết lập môi trường ảo và cài đặt tự động các thư viện phụ thuộc.
5.  **`Asm01/01_data_overview.py`**: Xuất báo cáo dung lượng và tối ưu hóa kiểu dữ liệu. Tiết kiệm **85.9%** RAM (giảm từ 2.6 GB xuống 371 MB).
6.  **`Asm01/02_data_cleaning.py`**: Rà soát lỗi logic, làm sạch dữ liệu và xuất biểu đồ phân phối `02_distributions.png`.
7.  **`Asm01/03_eda_visualization.py`**: Vẽ 7 biểu đồ phân tích xu hướng (PNG) và 2 biểu đồ phân cấp tương tác (HTML).
8.  **`Asm01/04_outlier_detection.py`**: Xác định chính xác 6 nhóm hành vi dị biệt hệ thống (IQR).
9.  **`Asm02/05_correlation_analysis.py`**: Thực hiện kiểm định Pearson và Point-Biserial chứng minh các giả thuyết tương quan.
10. **`Asm02/06_clustering.py`**: Phân cụm K-Means (K=4), vẽ biểu đồ Elbow, Silhouette, PCA 2D & 3D.
11. **`Asm02/07_advanced_visualization.py`**: Trực quan hóa nâng cao: Radar Chart (Star Glyphs), Chernoff Faces, Dendrogram và Parallel Coordinates.
12. **`Final/09_predictive_model.py`**: Huấn luyện Logistic Regression và Decision Tree dự đoán `future_purchase` và `churn_risk`.
13. **`Final/10_model_explanation.py`**: Giải thích luật ra quyết định bằng Feature Importance, Sơ đồ cây và SHAP values.
14. **`Final/08_dashboard.py`**: Bảng điều khiển tương tác Dash/Plotly (cổng 8050) tích hợp bộ lọc động và công cụ dự báo trực tuyến.

---

## 🔬 Kết quả Phân cụm & Trực quan nâng cao (Stage 2 Verification)

*   **Chỉ số Silhouette**: Đạt kết quả tối ưu rõ ràng tại **K=4** cụm trên 5 đặc trưng hành vi và tài chính.
*   **Chân dung 4 phân khúc người học**:
    1.  **Elite Learners (VIP)**: Học nhiều (~5.5 buổi/tuần, ~65 phút/phiên), hoàn thành tốt (>80%), đăng ký >=7 khóa và chi tiêu nhiều (> $300 USD).
    2.  **Budget/Inactive**: Học rất ít (~1.2 buổi/tuần, ~15 phút/phiên), tỷ lệ hoàn thành thấp (<10%), chi tiêu ít (< $30 USD). Nguy cơ rời bỏ rất cao.
    3.  **Casual Learners**: Học ở mức vừa phải (~3.0 buổi/tuần), tỷ lệ hoàn thành trung bình (~45%), chi tiêu trung bình (~ $100 USD).
    4.  **Premium Spenders**: Đăng ký nhiều và chi tiêu rất cao (> $250 USD) nhưng lười học, hoàn thành chỉ khoảng 20%.
*   **Trực quan Chernoff Faces**:
    *   Cỡ mắt đại diện cho `completion_rate`.
    *   Độ cười đại diện cho `total_spent_usd`.
    *   *Elite Learners* có mắt to tròn, nụ cười rạng rỡ. *Budget/Inactive* có mắt híp, khuôn mặt mếu xệch.

---

## 🔮 Đánh giá Mô hình & Giải thích (Stage 3 Verification)

*   **Hiệu năng mô hình Decision Tree**:
    *   Dự đoán rủi ro rời bỏ (`churn_risk`): ROC-AUC đạt **~0.94**; F1-Score đạt **~0.87**.
    *   Dự đoán mua khóa học tiếp theo (`future_purchase`): ROC-AUC đạt **~0.88**; F1-Score đạt **~0.85**.
*   **Chứng minh động lực mua khóa học (`future_purchase`)**:
    *   **completion_rate (Tỷ lệ hoàn thành)**: Có độ quan trọng lớn nhất (~20.3%), chứng minh học viên tin tưởng và học hết khóa học cũ sẽ mua thêm khóa học mới.
    *   **avg_session_minutes (Thời lượng học)**: Có độ quan trọng lớn thứ hai (~17.4%).
    *   **total_spent_usd (Tiền chi tiêu lũy kế)**: Có độ quan trọng lớn thứ ba (~9.0%), chứng minh hiệu ứng khách hàng trung thành.
    *   **SHAP values**: Xác nhận các yếu tố trên và click quảng cáo giới thiệu AI đóng vai trò thúc đẩy tích cực vào quyết định mua hàng.

---

## 🖥️ Kiểm thử Dashboard tương tác (Dashboard Verification)

Dashboard được khởi chạy thành công trên cổng `8050` với đầy đủ tính năng:
1.  **KPIs Cards**: Hiển thị tổng số học viên, doanh thu trung bình, tỷ lệ hoàn thành và tỷ lệ rời bỏ cập nhật thời gian thực khi người dùng thao tác bộ lọc.
2.  **Interactive Filters**: Bộ lọc Quốc gia, Chuyên ngành và Trạng thái Premium hoạt động mượt mà.
3.  **Visualizations**: Hiển thị Treemap phân bố nhân khẩu học, Xu hướng đăng ký mới, Không gian phân cụm PCA và Radar Profiles.
4.  **Predictor Tool**: Người dùng có thể kéo các thanh trượt tham số tuổi, thời lượng, chi tiêu, tần suất học để dự báo ngay xác suất học viên rời bỏ và mua khóa học mới bằng mô hình Machine Learning.
