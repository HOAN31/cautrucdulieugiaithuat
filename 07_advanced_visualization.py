# Trực quan hóa nâng cao: Áp dụng biểu đồ Star Glyphs và Chernoff Faces 
# để khắc họa nét đặc trưng trong hành vi của từng nhóm. Đồng thời, 
# sử dụng Treemap và Dendrogram để thể hiện cấu trúc phân cấp của các nhóm này.
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import seaborn as sns
from scipy.cluster.hierarchy import dendrogram, linkage
from sklearn.preprocessing import MinMaxScaler
import plotly.express as px
from config import ASM02_OUT_DIR, FINAL_OUT_DIR
from utils import print_section

def draw_face(ax, title, eye_size, smile_amount, color):
    """Vẽ một khuôn mặt Chernoff tùy chỉnh biểu thị nhóm hành vi"""
    # Vẽ khuôn mặt (Elip)
    face = patches.Ellipse((0.5, 0.5), 0.6, 0.75, color=color, ec='black', lw=2.5)
    ax.add_patch(face)
    
    # Vẽ mắt
    left_eye = patches.Circle((0.4, 0.6), eye_size, color='white', ec='black', lw=1.5)
    right_eye = patches.Circle((0.6, 0.6), eye_size, color='white', ec='black', lw=1.5)
    ax.add_patch(left_eye)
    ax.add_patch(right_eye)
    
    # Vẽ con ngươi mắt
    left_pupil = patches.Circle((0.4, 0.6), eye_size * 0.4, color='black')
    right_pupil = patches.Circle((0.6, 0.6), eye_size * 0.4, color='black')
    ax.add_patch(left_pupil)
    ax.add_patch(right_pupil)
    
    # Vẽ miệng cười (Dựa trên hàm bậc 2 để bẻ cong)
    x = np.linspace(0.38, 0.62, 50)
    y = 0.33 + smile_amount * (x - 0.5)**2
    ax.plot(x, y, color='black', lw=3)
    
    # Mũi
    ax.plot([0.5, 0.5], [0.44, 0.49], color='black', lw=2)
    
    ax.set_xlim(0.1, 0.9)
    ax.set_ylim(0.1, 0.9)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title(title, fontsize=11, fontweight='bold')

def main():
    print_section("07_advanced_visualization: Trực quan hóa nâng cao")
    
    # Đọc dữ liệu phân cụm
    data_path = os.path.join(ASM02_OUT_DIR, "clustered_data.csv")
    if not os.path.exists(data_path):
        raise FileNotFoundError(f"Không tìm thấy tệp dữ liệu phân cụm tại: {data_path}. Vui lòng chạy 06_clustering.py trước.")
        
    df = pd.read_csv(data_path)
    features = ['sessions_per_week', 'avg_session_minutes', 'completion_rate', 'quizzes_taken', 'total_spent_usd']
    
    # ====================================================
    # 1. Star Glyphs (Radar Chart) (PNG 1)
    # ====================================================
    print("- Đang vẽ: 07_radar_chart.png")
    scaler = MinMaxScaler()
    profile_raw = df.groupby('cluster_name')[features].mean()
    profile_scaled = pd.DataFrame(scaler.fit_transform(profile_raw), columns=features, index=profile_raw.index)
    
    categories = ['Truy cập/Tuần', 'Thời lượng/Phiên', 'Tỷ lệ Hoàn thành', 'Bài kiểm tra (Quiz)', 'Tổng chi tiêu']
    N = len(categories)
    angles = [n / float(N) * 2 * np.pi for n in range(N)]
    angles += angles[:1] # Đóng kín vòng tròn
    
    fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))
    
    colors_map = {
        'Người học tích cực': '#e74c3c', 
        'Người dùng thụ động': '#2ecc71', 
        'Người học thông thường': '#f1c40f', 
        'Người săn chứng chỉ': '#3498db'
    }
    
    for cluster_name in profile_scaled.index:
        values = profile_scaled.loc[cluster_name].values.tolist()
        values += values[:1]
        ax.plot(angles, values, linewidth=2, linestyle='solid', label=cluster_name, color=colors_map[cluster_name])
        ax.fill(angles, values, color=colors_map[cluster_name], alpha=0.1)
        
    plt.xticks(angles[:-1], categories, size=10, fontweight='bold')
    ax.set_rlabel_position(0)
    plt.yticks([0.25, 0.5, 0.75, 1.0], ["0.25", "0.50", "0.75", "1.0"], color="grey", size=8)
    plt.ylim(0, 1.1)
    plt.title('Radar Chart (Star Glyphs) - Đặc trưng các Cụm học viên', size=13, fontweight='bold', y=1.1)
    plt.legend(loc='upper right', bbox_to_anchor=(1.3, 1.1))
    plt.tight_layout()
    plt.savefig(os.path.join(ASM02_OUT_DIR, "07_radar_chart.png"), dpi=150)
    plt.close()
    
    # ====================================================
    # 2. Chernoff Faces (PNG 2)
    # ====================================================
    print("- Đang vẽ: 07_chernoff_faces.png")
    fig, axes = plt.subplots(1, 4, figsize=(16, 5))
    face_colors = ['#ffcccc', '#d1f2d9', '#fef5d1', '#d4e6f1']
    
    # Ta vẽ tương ứng 4 chân dung học viên
    # Power Learners: Mắt to (tập trung học và hoàn thành khóa), Cười tươi (thích học)
    draw_face(axes[0], "Người học tích cực\n(Học nhiều & Hoàn thành)", eye_size=0.06, smile_amount=0.8, color='#ffcccc')
    # Passive Users: Mắt híp (ít học), Mếu (ít hoạt động)
    draw_face(axes[1], "Người dùng thụ động\n(Học ít, Ít hoạt động)", eye_size=0.03, smile_amount=-0.6, color='#d1f2d9')
    # Casual Learners: Mắt vừa (học vừa), Cười nhẹ
    draw_face(axes[2], "Người học thông thường\n(Học vừa, Trình độ ổn)", eye_size=0.045, smile_amount=0.2, color='#fef5d1')
    # Certificate Hunters: Mắt bé (ít xem video), Cười tươi (làm cực kỳ nhiều quiz)
    draw_face(axes[3], "Người săn chứng chỉ\n(Làm nhiều quizzes)", eye_size=0.035, smile_amount=0.6, color='#d4e6f1')
    
    plt.suptitle("Biểu diễn Chernoff Faces các Phân nhóm Học viên LearnX", fontsize=15, fontweight='bold', y=1.05)
    plt.tight_layout()
    plt.savefig(os.path.join(ASM02_OUT_DIR, "07_chernoff_faces.png"), dpi=150)
    plt.close()
    
    # ====================================================
    # 3. Dendrogram (Hierarchical Tree) (PNG 3)
    # ====================================================
    print("- Đang vẽ: 07_dendrogram.png")
    # Lấy ngẫu nhiên mẫu 100 học viên
    np.random.seed(42)
    df_dendro_sample = df.sample(n=100, random_state=42)
    X_dendro = MinMaxScaler().fit_transform(df_dendro_sample[features])
    
    # Tính liên kết Ward
    linked = linkage(X_dendro, method='ward')
    
    plt.figure(figsize=(12, 6))
    dendrogram(
        linked,
        orientation='top',
        labels=df_dendro_sample['cluster_name'].values,
        distance_sort='descending',
        show_leaf_counts=True
    )
    plt.title('Biểu đồ cây Dendrogram Phân cụm Phân cấp (Mẫu 100 Học viên)', fontsize=12, fontweight='bold')
    plt.xlabel('Nhãn cụm học viên')
    plt.ylabel('Euclidean Distance (Ward Linkage)')
    plt.xticks(rotation=90, fontsize=8)
    plt.tight_layout()
    plt.savefig(os.path.join(ASM02_OUT_DIR, "07_dendrogram.png"), dpi=150)
    plt.close()
    
    # ====================================================
    # 4. Treemap (HTML 1)
    # ====================================================
    print("- Đang tạo: 07_treemap.html")
    tree_data = df.groupby(['country', 'major', 'cluster_name']).size().reset_index(name='học_viên_số_lượng')
    fig_tree = px.treemap(
        tree_data,
        path=['country', 'major', 'cluster_name'],
        values='học_viên_số_lượng',
        color='học_viên_số_lượng',
        color_continuous_scale='RdBu_r',
        title='Treemap phân bổ học viên theo Quốc gia, Ngành học và Phân cụm'
    )
    fig_tree.write_html(os.path.join(ASM02_OUT_DIR, "07_treemap.html"))
    
    # ====================================================
    # 5. Parallel Coordinates (HTML 2)
    # ====================================================
    print("- Đang tạo: 07_parallel_coordinates.html")
    # Lấy mẫu 1000 dòng vẽ để trang HTML tương tác nhanh, không bị lag
    df_pc_sub = df.sample(n=1000, random_state=42).copy()
    
    # Parallel coordinates yêu cầu màu sắc là dạng số
    # Ánh xạ tên cụm thành ID số
    cluster_id_map = {name: i for i, name in enumerate(profile_scaled.index)}
    df_pc_sub['cluster_id'] = df_pc_sub['cluster_name'].map(cluster_id_map)
    
    fig_pc = px.parallel_coordinates(
        df_pc_sub,
        dimensions=features,
        color='cluster_id',
        color_continuous_scale=px.colors.diverging.Tealrose,
        color_continuous_midpoint=1.5,
        title='Đồ thị Tọa độ song song (Parallel Coordinates) so sánh hành vi các cụm (Mẫu 1000 dòng)'
    )
    fig_pc.write_html(os.path.join(ASM02_OUT_DIR, "07_parallel_coordinates.html"))
    
    print("\nHoàn thành mô-đun 07_advanced_visualization thành công!")

if __name__ == "__main__":
    main()
