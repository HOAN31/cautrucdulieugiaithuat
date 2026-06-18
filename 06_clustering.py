# Thuật toán Phân cụm: Bắt buộc sử dụng K-Means hoặc 
# DBSCAN để phân tách người dùng thành các nhóm đặc trưng 
# (ví dụ: Power Learners, Casual Learners, Certificate Hunters, Passive Users).
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.decomposition import PCA
from config import ASM02_OUT_DIR, FINAL_OUT_DIR, SAMPLE_ASM02, SAMPLE_SILHOUETTE
from utils import print_section, load_data, save_report

def main():
    print_section("06_clustering: Phân cụm người học bằng K-Means")
    
    # Đọc mẫu 100,000 dòng để phân cụm vừa nhanh vừa ổn định phân bố
    df = load_data(sample_size=100000)
    
    # 1. Chuẩn hóa các đặc trưng quan trọng (Sử dụng quizzes_taken thay cho courses_enrolled để tìm Certificate Hunters)
    features = ['sessions_per_week', 'avg_session_minutes', 'completion_rate', 'quizzes_taken', 'total_spent_usd']
    X = df[features]
    
    print("\nĐang chuẩn hóa các đặc trưng phân cụm...")
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # 2. Elbow Method (Tính WCSS từ K=2 đến K=8)
    print("Đang tính toán Elbow Method...")
    wcss = []
    k_range = range(2, 9)
    for k in k_range:
        kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
        kmeans.fit(X_scaled)
        wcss.append(kmeans.inertia_)
        
    # Vẽ và lưu biểu đồ Elbow
    plt.figure(figsize=(8, 5))
    plt.plot(k_range, wcss, marker='o', linestyle='--', color='#2c3e50')
    plt.title('Phương pháp Khuỷu tay (Elbow Method) chọn K', fontsize=12, fontweight='bold')
    plt.xlabel('Số cụm K')
    plt.ylabel('WCSS (Trong cụm Sum of Squares)')
    plt.xticks(k_range)
    plt.tight_layout()
    elbow_path = os.path.join(ASM02_OUT_DIR, "06_elbow_curve.png")
    plt.savefig(elbow_path, dpi=150)
    plt.close()
    print(f"   -> Đã lưu biểu đồ Elbow: {elbow_path}")
    
    # 3. Silhouette Analysis (Chạy trên mẫu 5000 dòng để tránh treo máy)
    print("Đang tính toán Silhouette Scores (Lấy mẫu 5,000 dòng để tăng tốc)...")
    sil_scores = []
    # Lấy mẫu 5,000 dòng từ X_scaled
    np.random.seed(42)
    indices = np.random.choice(X_scaled.shape[0], SAMPLE_SILHOUETTE, replace=False)
    X_sil_sample = X_scaled[indices]
    
    for k in k_range:
        kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
        labels = kmeans.fit_predict(X_sil_sample)
        score = silhouette_score(X_sil_sample, labels)
        sil_scores.append(score)
        print(f"   + Silhouette Score cho K={k}: {score:.4f}")
        
    # Vẽ và lưu biểu đồ Silhouette
    plt.figure(figsize=(8, 5))
    plt.plot(k_range, sil_scores, marker='s', linestyle='-', color='#e74c3c')
    plt.title('Điểm Silhouette cho từng K (Mẫu 5,000 dòng)', fontsize=12, fontweight='bold')
    plt.xlabel('Số cụm K')
    plt.ylabel('Silhouette Score')
    plt.xticks(k_range)
    plt.tight_layout()
    sil_path = os.path.join(ASM02_OUT_DIR, "06_silhouette_score.png")
    plt.savefig(sil_path, dpi=150)
    plt.close()
    print(f"   -> Đã lưu biểu đồ Silhouette: {sil_path}")
    
    # 4. Huấn luyện mô hình K-Means với K=4 tối ưu
    print("\nHuấn luyện mô hình K-Means với K=4...")
    optimal_k = 4
    kmeans = KMeans(n_clusters=optimal_k, random_state=42, n_init=10)
    df['cluster'] = kmeans.fit_predict(X_scaled)
    
    # Đặt tên cho các cụm bám sát yêu cầu đề bài FPT Polytechnic:
    # - Power Learners: học nhiều và hoàn thành khóa
    # - Casual Learners: học ít/vừa
    # - Certificate Hunters: làm nhiều quiz
    # - Passive Users: ít hoạt động
    
    means = df.groupby('cluster')[features].mean()
    print("\nBảng chỉ số trung bình của các cụm ban đầu:")
    print(means)
    
    # Ánh xạ động nhãn cụm dựa trên các chỉ số trung bình thực tế:
    # 1. Power Learners: cụm có tỷ lệ hoàn thành (completion_rate) cao nhất
    power_cluster = means['completion_rate'].idxmax()
    
    # 2. Passive Users: cụm có tỷ lệ hoàn thành (completion_rate) thấp nhất
    passive_cluster = means['completion_rate'].idxmin()
    
    # 3. Certificate Hunters: cụm làm nhiều quiz nhất trong các cụm còn lại
    remaining = [c for c in range(optimal_k) if c not in [power_cluster, passive_cluster]]
    if means.loc[remaining[0], 'quizzes_taken'] > means.loc[remaining[1], 'quizzes_taken']:
        cert_cluster = remaining[0]
        casual_cluster = remaining[1]
    else:
        cert_cluster = remaining[1]
        casual_cluster = remaining[0]
        
    cluster_mapping = {
        power_cluster: 'Người học tích cực',
        passive_cluster: 'Người dùng thụ động',
        cert_cluster: 'Người săn chứng chỉ',
        casual_cluster: 'Người học thông thường'
    }
        
    print("\nÁnh xạ nhãn cụm động phát hiện được:")
    for cid, name in cluster_mapping.items():
        print(f"  + Cluster {cid} -> {name}")
        
    df['cluster_name'] = df['cluster'].map(cluster_mapping)
    
    # 5. Lưu báo cáo đặc trưng các cụm
    profile = df.groupby('cluster_name')[features].mean().reset_index()
    # Thêm số lượng học viên
    cluster_counts = df['cluster_name'].value_counts().reset_index()
    cluster_counts.columns = ['cluster_name', 'user_count']
    profile = pd.merge(profile, cluster_counts, on='cluster_name')
    
    save_report(profile, os.path.join(ASM02_OUT_DIR, "cluster_profiles.csv"))
    
    df_names = pd.DataFrame(list(cluster_mapping.items()), columns=['cluster_id', 'cluster_name'])
    save_report(df_names, os.path.join(ASM02_OUT_DIR, "cluster_names.csv"))
    
    # 6. Trực quan hóa Cụm bằng PCA 2D và 3D
    print("\nĐang vẽ biểu đồ phân cụm bằng PCA...")
    pca = PCA(n_components=3)
    X_pca = pca.fit_transform(X_scaled)
    df['pca1'] = X_pca[:, 0]
    df['pca2'] = X_pca[:, 1]
    df['pca3'] = X_pca[:, 2]
    
    # Biểu đồ PCA 2D (06_pca_2d.png)
    plt.figure(figsize=(10, 8))
    sns.scatterplot(
        data=df, 
        x='pca1', 
        y='pca2', 
        hue='cluster_name', 
        palette='Set1', 
        alpha=0.5,
        edgecolor=None
    )
    plt.title('Trực quan hóa Phân cụm Học viên qua PCA 2D', fontsize=13, fontweight='bold')
    plt.xlabel('Thành phần chính 1 (PCA 1)')
    plt.ylabel('Thành phần chính 2 (PCA 2)')
    plt.legend(title='Nhóm học viên')
    plt.tight_layout()
    pca2d_path = os.path.join(ASM02_OUT_DIR, "06_pca_2d.png")
    plt.savefig(pca2d_path, dpi=150)
    plt.close()
    
    # Biểu đồ PCA 3D (06_pca_3d.png)
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    colors_map = {'Người học tích cực': '#e74c3c', 'Người dùng thụ động': '#2ecc71', 'Người học thông thường': '#f1c40f', 'Người săn chứng chỉ': '#3498db'}
    
    # Vẽ từng nhóm riêng biệt để hiển thị đúng nhãn truyền thuyết
    df_sub_pca = df.sample(n=5000, random_state=42) # Lấy 5000 dòng để 3D không bị lag
    for name, group in df_sub_pca.groupby('cluster_name'):
        ax.scatter(
            group['pca1'], 
            group['pca2'], 
            group['pca3'], 
            label=name, 
            c=colors_map[name], 
            alpha=0.6, 
            edgecolors='none', 
            s=20
        )
        
    ax.set_title('Trực quan hóa Phân cụm Học viên qua PCA 3D (Mẫu 5,000 dòng)', fontsize=13, fontweight='bold')
    ax.set_xlabel('PCA 1')
    ax.set_ylabel('PCA 2')
    ax.set_zlabel('PCA 3')
    ax.legend()
    plt.tight_layout()
    pca3d_path = os.path.join(ASM02_OUT_DIR, "06_pca_3d.png")
    plt.savefig(pca3d_path, dpi=150)
    plt.close()
    
    # 7. Lưu dữ liệu đã phân cụm cho các phần tiếp theo dùng chung
    # Lưu vào Asm02/output và Final/output
    os.makedirs(FINAL_OUT_DIR, exist_ok=True)
    df.to_csv(os.path.join(ASM02_OUT_DIR, "clustered_data.csv"), index=False)
    df.to_csv(os.path.join(FINAL_OUT_DIR, "clustered_data.csv"), index=False)
    print(f"Đã lưu tệp dữ liệu phân cụm: {os.path.join(ASM02_OUT_DIR, 'clustered_data.csv')}")
    
    print("\nHoàn thành mô-đun 06_clustering thành công!")

if __name__ == "__main__":
    main()
