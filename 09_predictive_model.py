# Thuật toán Dự đoán (Machine Learning): Ứng dụng mô hình Logistic Regression 
# hoặc Decision Tree để dự báo khả năng mua hàng trong tương lai (future_purchase)
# và rủi ro rời bỏ nền tảng (churn_risk). 
 
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score, roc_curve, precision_recall_fscore_support
import joblib
from config import FINAL_OUT_DIR, SAMPLE_MODEL
from utils import print_section, load_data, save_report

def build_and_evaluate(X, y, preprocessor, model_name, classifier, target_name):
    """Xây dựng và đánh giá mô hình qua Pipeline"""
    pipeline = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('classifier', classifier)
    ])
    
    # Chia Train/Test
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    # Huấn luyện
    pipeline.fit(X_train, y_train)
    
    # Dự đoán
    y_pred = pipeline.predict(X_test)
    y_prob = pipeline.predict_proba(X_test)[:, 1]
    
    # Đánh giá chỉ số
    auc = roc_auc_score(y_test, y_prob)
    precision, recall, f1, _ = precision_recall_fscore_support(y_test, y_pred, average='binary')
    accuracy = (y_pred == y_test).mean()
    
    # Đánh giá 5-Fold Cross Validation trên tập train để xem tính ổn định
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    cv_scores = cross_val_score(pipeline, X_train, y_train, cv=cv, scoring='roc_auc', n_jobs=-1)
    
    metrics = {
        'target': target_name,
        'model': model_name,
        'accuracy': round(accuracy, 4),
        'precision': round(precision, 4),
        'recall': round(recall, 4),
        'f1_score': round(f1, 4),
        'roc_auc': round(auc, 4),
        'cv_roc_auc_mean': round(cv_scores.mean(), 4),
        'cv_roc_auc_std': round(cv_scores.std(), 4)
    }
    
    return pipeline, metrics, X_test, y_test, y_pred, y_prob

def main():
    print_section("09_predictive_model: Xây dựng mô hình dự báo")
    
    # Lấy mẫu huấn luyện từ cấu hình (Ví dụ: 100K dòng để huấn luyện cực nhanh và ổn định)
    df = load_data(sample_size=min(100000, SAMPLE_MODEL))
    
    # Định nghĩa các đặc trưng
    num_features = [
        'age', 'signup_days_ago', 'sessions_per_week', 'avg_session_minutes',
        'videos_watched', 'quizzes_taken', 'forum_posts', 'completion_rate',
        'courses_enrolled', 'assignments_submitted', 'total_spent_usd', 'total_weekly_minutes',
        'ai_recommend_click', 'ai_recommend_enroll'
    ]
    cat_features = ['country', 'major', 'premium_purchased', 'discount_used']
    
    X = df[num_features + cat_features]
    
    # Tiền xử lý
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), num_features),
            ('cat', OneHotEncoder(handle_unknown='ignore'), cat_features)
        ]
    )
    
    all_metrics = []
    models_to_save = {}
    
    # ------------------------------------------------------------------
    # 1. Dự đoán target: future_purchase (Mua khóa học trong tương lai)
    # ------------------------------------------------------------------
    print("\n--- 1. HUẤN LUYỆN MÔ HÌNH DỰ ĐOÁN: future_purchase ---")
    y_purchase = df['future_purchase']
    
    # Logistic Regression
    lr_clf_p = LogisticRegression(max_iter=1000, random_state=42, n_jobs=-1)
    pipe_lr_p, met_lr_p, X_test_lr_p, y_test_lr_p, y_pred_lr_p, y_prob_lr_p = build_and_evaluate(
        X, y_purchase, preprocessor, 'Logistic Regression', lr_clf_p, 'future_purchase'
    )
    all_metrics.append(met_lr_p)
    models_to_save['lr_purchase'] = pipe_lr_p
    
    # Decision Tree
    dt_clf_p = DecisionTreeClassifier(max_depth=8, min_samples_leaf=20, random_state=42)
    pipe_dt_p, met_dt_p, X_test_dt_p, y_test_dt_p, y_pred_dt_p, y_prob_dt_p = build_and_evaluate(
        X, y_purchase, preprocessor, 'Decision Tree', dt_clf_p, 'future_purchase'
    )
    all_metrics.append(met_dt_p)
    models_to_save['dt_purchase'] = pipe_dt_p
    
    # ------------------------------------------------------------------
    # 2. Dự đoán target: churn_risk (Nguy cơ rời bỏ)
    # ------------------------------------------------------------------
    print("\n--- 2. HUẤN LUYỆN MÔ HÌNH DỰ ĐOÁN: churn_risk ---")
    y_churn = df['churn_risk']
    
    # Logistic Regression
    lr_clf_c = LogisticRegression(max_iter=1000, random_state=42, n_jobs=-1)
    pipe_lr_c, met_lr_c, X_test_lr_c, y_test_lr_c, y_pred_lr_c, y_prob_lr_c = build_and_evaluate(
        X, y_churn, preprocessor, 'Logistic Regression', lr_clf_c, 'churn_risk'
    )
    all_metrics.append(met_lr_c)
    models_to_save['lr_churn'] = pipe_lr_c
    
    # Decision Tree
    dt_clf_c = DecisionTreeClassifier(max_depth=8, min_samples_leaf=20, random_state=42)
    pipe_dt_c, met_dt_c, X_test_dt_c, y_test_dt_c, y_pred_dt_c, y_prob_dt_c = build_and_evaluate(
        X, y_churn, preprocessor, 'Decision Tree', dt_clf_c, 'churn_risk'
    )
    all_metrics.append(met_dt_c)
    models_to_save['dt_churn'] = pipe_dt_c
    
    # ------------------------------------------------------------------
    # 3. Lưu mô hình & Xuất báo cáo
    # ------------------------------------------------------------------
    df_metrics = pd.DataFrame(all_metrics)
    print("\nBảng chỉ số đánh giá các mô hình:")
    print(df_metrics.to_string(index=False))
    
    save_report(df_metrics, os.path.join(FINAL_OUT_DIR, "model_metrics.csv"))
    
    # Lưu các tệp mô hình
    for name, pipe in models_to_save.items():
        model_file = os.path.join(FINAL_OUT_DIR, f"saved_{name}_model.pkl")
        joblib.dump(pipe, model_file)
        print(f"Đã lưu mô hình: {model_file}")
        
    # ------------------------------------------------------------------
    # 4. Trực quan hóa ROC và Confusion Matrix (roc_confusion_curves.png)
    # ------------------------------------------------------------------
    print("\nĐang vẽ biểu đồ chẩn đoán mô hình...")
    sns.set_theme(style="white")
    fig, axes = plt.subplots(2, 2, figsize=(14, 12))
    
    # 4.1 ROC Curve cho future_purchase
    fpr_lr, tpr_lr, _ = roc_curve(y_test_lr_p, y_prob_lr_p)
    fpr_dt, tpr_dt, _ = roc_curve(y_test_dt_p, y_prob_dt_p)
    axes[0, 0].plot(fpr_lr, tpr_lr, color='#3498db', lw=2, label=f"Logistic Regression (AUC = {met_lr_p['roc_auc']:.3f})")
    axes[0, 0].plot(fpr_dt, tpr_dt, color='#e67e22', lw=2, label=f"Decision Tree (AUC = {met_dt_p['roc_auc']:.3f})")
    axes[0, 0].plot([0, 1], [0, 1], color='navy', linestyle='--')
    axes[0, 0].set_title('ROC Curve - Dự đoán future_purchase', fontsize=12, fontweight='bold')
    axes[0, 0].set_xlabel('False Positive Rate (FPR)')
    axes[0, 0].set_ylabel('True Positive Rate (TPR)')
    axes[0, 0].legend(loc="lower right")
    
    # 4.2 ROC Curve cho churn_risk
    fpr_lr_c, tpr_lr_c, _ = roc_curve(y_test_lr_c, y_prob_lr_c)
    fpr_dt_c, tpr_dt_c, _ = roc_curve(y_test_dt_c, y_prob_dt_c)
    axes[0, 1].plot(fpr_lr_c, tpr_lr_c, color='#3498db', lw=2, label=f"Logistic Regression (AUC = {met_lr_c['roc_auc']:.3f})")
    axes[0, 1].plot(fpr_dt_c, tpr_dt_c, color='#e67e22', lw=2, label=f"Decision Tree (AUC = {met_dt_c['roc_auc']:.3f})")
    axes[0, 1].plot([0, 1], [0, 1], color='navy', linestyle='--')
    axes[0, 1].set_title('ROC Curve - Dự đoán churn_risk', fontsize=12, fontweight='bold')
    axes[0, 1].set_xlabel('False Positive Rate (FPR)')
    axes[0, 1].set_ylabel('True Positive Rate (TPR)')
    axes[0, 1].legend(loc="lower right")
    
    # 4.3 Confusion Matrix cho future_purchase (Decision Tree)
    cm_p = confusion_matrix(y_test_dt_p, y_pred_dt_p)
    sns.heatmap(cm_p, annot=True, fmt='d', cmap='Blues', ax=axes[1, 0], cbar=False,
                xticklabels=['Không mua', 'Sẽ mua'], yticklabels=['Không mua', 'Sẽ mua'])
    axes[1, 0].set_title('Confusion Matrix - future_purchase (Decision Tree)', fontsize=12, fontweight='bold')
    axes[1, 0].set_xlabel('Dự đoán')
    axes[1, 0].set_ylabel('Thực tế')
    
    # 4.4 Confusion Matrix cho churn_risk (Decision Tree)
    cm_c = confusion_matrix(y_test_dt_c, y_pred_dt_c)
    sns.heatmap(cm_c, annot=True, fmt='d', cmap='Oranges', ax=axes[1, 1], cbar=False,
                xticklabels=['Ở lại', 'Rời bỏ'], yticklabels=['Ở lại', 'Rời bỏ'])
    axes[1, 1].set_title('Confusion Matrix - churn_risk (Decision Tree)', fontsize=12, fontweight='bold')
    axes[1, 1].set_xlabel('Dự đoán')
    axes[1, 1].set_ylabel('Thực tế')
    
    plt.suptitle('Chẩn đoán hiệu năng Mô hình máy học dự báo LearnX', fontsize=15, fontweight='bold', y=0.98)
    plt.tight_layout()
    plot_file = os.path.join(FINAL_OUT_DIR, "roc_confusion_curves.png")
    plt.savefig(plot_file, dpi=150)
    plt.close()
    print(f"Đã lưu biểu đồ chẩn đoán mô hình: {plot_file}")
    
    print("\nHoàn thành mô-đun 09_predictive_model thành công!")

if __name__ == "__main__":
    main()
