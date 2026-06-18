# Xây dựng Dashboard (Python): Tạo bảng điều khiển chứa bộ lọc tương tác,
# hiển thị trực quan sự phân phối hành vi,kết quả phân cụm và xu hướng học tập.  
import os
import sys
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import joblib
import dash
from dash import dcc, html, Input, Output, State

# Thêm đường dẫn để import config và utils
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import FINAL_OUT_DIR

data_path = os.path.join(FINAL_OUT_DIR, "clustered_data.csv")
dt_purchase_path = os.path.join(FINAL_OUT_DIR, "saved_dt_purchase_model.pkl")
dt_churn_path = os.path.join(FINAL_OUT_DIR, "saved_dt_churn_model.pkl")

# Load dữ liệu
if os.path.exists(data_path):
    df = pd.read_csv(data_path)
    if len(df) > 100000:
        df = df.sample(n=100000, random_state=42).reset_index(drop=True)
else:
    # Dự phòng dữ liệu giả lập nếu chưa chạy pipeline
    np.random.seed(42)
    df = pd.DataFrame({
        'country': np.random.choice(['Vietnam', 'USA', 'India'], 1000),
        'major': np.random.choice(['Data Science', 'Software Engineering'], 1000),
        'premium_purchased': np.random.choice([0, 1], 1000),
        'total_spent_usd': np.random.uniform(10, 300, 1000),
        'completion_rate': np.random.uniform(0.0, 1.0, 1000),
        'churn_risk': np.random.choice([0, 1], 1000),
        'future_purchase': np.random.choice([0, 1], 1000),
        'sessions_per_week': np.random.randint(1, 8, 1000),
        'avg_session_minutes': np.random.uniform(10, 90, 1000),
        'quizzes_taken': np.random.randint(1, 10, 1000),
        'total_weekly_minutes': np.random.uniform(10, 500, 1000),
        'signup_month': np.random.randint(1, 12, 1000),
        'cluster_name': np.random.choice(['Người học tích cực', 'Người dùng thụ động', 'Người học thông thường', 'Người săn chứng chỉ'], 1000),
        'pca1': np.random.randn(1000), 'pca2': np.random.randn(1000)
    })

app = dash.Dash(__name__, external_stylesheets=['https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css'])
app.title = "LearnX Analytics Dashboard"

app.layout = html.Div(className="container-fluid p-4", style={'backgroundColor': '#f8f9fa'}, children=[
    # Tiêu đề
    html.Div(className="bg-dark text-white p-3 rounded mb-4 d-flex justify-content-between align-items-center", children=[
        html.H3("🎓 LearnX Analytics Dashboard", className="m-0 fw-bold"),
        html.Span("FPT Polytechnic | Sinh viên: Trần Quốc Hùng (PH64180)", className="text-info")
    ]),
    
    # Bộ lọc
    html.Div(className="card p-3 mb-4 border-0 shadow-sm", children=[
        html.H6("Bộ lọc dữ liệu", className="text-secondary fw-bold"),
        html.Div(className="row g-3", children=[
            html.Div(className="col-md-4", children=[
                html.Label("Quốc gia:"),
                dcc.Dropdown(id="f-country", options=[{'label': 'Tất cả', 'value': 'ALL'}] + [{'label': c, 'value': c} for c in sorted(df['country'].unique())], value='ALL')
            ]),
            html.Div(className="col-md-4", children=[
                html.Label("Chuyên ngành:"),
                dcc.Dropdown(id="f-major", options=[{'label': 'Tất cả', 'value': 'ALL'}] + [{'label': m, 'value': m} for m in sorted(df['major'].unique())], value='ALL')
            ]),
            html.Div(className="col-md-4", children=[
                html.Label("Premium Status:"),
                dcc.RadioItems(id="f-premium", options=[{'label': 'Tất cả ', 'value': 'ALL'}, {'label': 'Premium ', 'value': 1}, {'label': 'Free ', 'value': 0}], value='ALL', inline=True, className="pt-2")
            ])
        ])
    ]),
    
    # Thẻ KPI
    html.Div(className="row g-3 mb-4", children=[
        html.Div(className="col-md-3", children=[html.Div(className="card p-3 border-0 shadow-sm bg-primary text-white", children=[html.Small("TỔNG HỌC VIÊN"), html.H3(id="kpi-users")])]),
        html.Div(className="col-md-3", children=[html.Div(className="card p-3 border-0 shadow-sm bg-success text-white", children=[html.Small("DOANH THU TRUNG BÌNH"), html.H3(id="kpi-spent")])]),
        html.Div(className="col-md-3", children=[html.Div(className="card p-3 border-0 shadow-sm bg-warning text-dark", children=[html.Small("TỶ LỆ HOÀN THÀNH TB"), html.H3(id="kpi-completion")])]),
        html.Div(className="col-md-3", children=[html.Div(className="card p-3 border-0 shadow-sm bg-danger text-white", children=[html.Small("TỶ LỆ CHURN (RỜI BỎ)"), html.H3(id="kpi-churn")])])
    ]),
    
    # Biểu đồ
    html.Div(className="row g-4 mb-4", children=[
        html.Div(className="col-md-6", children=[html.Div(className="card p-3 border-0 shadow-sm", children=[html.H6("Phân bố Quốc gia & Ngành học"), dcc.Graph(id="g-tree", style={'height': '300px'})])]),
        html.Div(className="col-md-6", children=[html.Div(className="card p-3 border-0 shadow-sm", children=[html.H6("Xu hướng đăng ký học viên mới"), dcc.Graph(id="g-trend", style={'height': '300px'})])]),
        html.Div(className="col-md-6", children=[html.Div(className="card p-3 border-0 shadow-sm", children=[html.H6("Không gian Phân cụm PCA 2D"), dcc.Graph(id="g-pca", style={'height': '300px'})])]),
        html.Div(className="col-md-6", children=[html.Div(className="card p-3 border-0 shadow-sm", children=[html.H6("Radar Profiles hành vi các cụm"), dcc.Graph(id="g-radar", style={'height': '300px'})])])
    ]),
    
    # Dự đoán
    html.Div(className="card p-4 border-0 shadow-sm mb-4", children=[
        html.H5("🔮 Dự đoán hành vi học viên (Real-time Predictor)", className="fw-bold text-dark border-bottom pb-2"),
        html.Div(className="row g-4", children=[
            html.Div(className="col-md-8", children=[
                html.Div(className="row g-3", children=[
                    html.Div(className="col-md-6", children=[html.Label("Số buổi học/tuần:"), dcc.Slider(id="p-sessions", min=0, max=10, step=1, value=4)]),
                    html.Div(className="col-md-6", children=[html.Label("Thời lượng học/phiên (phút):"), dcc.Slider(id="p-duration", min=5, max=120, step=5, value=40)]),
                    html.Div(className="col-md-6", children=[html.Label("Tỷ lệ hoàn thành (%):"), dcc.Slider(id="p-completion", min=0, max=100, step=5, value=50)]),
                    html.Div(className="col-md-6", children=[html.Label("Tổng tiền chi tiêu ($):"), dcc.Slider(id="p-spent", min=0, max=500, step=10, value=100)])
                ]),
                html.Button("🔮 Bắt đầu dự báo", id="btn-predict", className="btn btn-dark w-100 mt-4")
            ]),
            html.Div(className="col-md-4", children=[
                html.Div(id="predict-output", className="alert alert-secondary h-100 d-flex flex-column justify-content-center text-center", children=[
                    html.H6("Chưa thực hiện dự báo", className="text-muted m-0")
                ])
            ])
        ])
    ])
])

@app.callback(
    [Output("kpi-users", "children"), Output("kpi-spent", "children"), Output("kpi-completion", "children"), Output("kpi-churn", "children"),
     Output("g-tree", "figure"), Output("g-trend", "figure"), Output("g-pca", "figure"), Output("g-radar", "figure")],
    [Input("f-country", "value"), Input("f-major", "value"), Input("f-premium", "value")]
)
def update_charts(country, major, premium):
    dff = df.copy()
    if country != 'ALL': dff = dff[dff['country'] == country]
    if major != 'ALL': dff = dff[dff['major'] == major]
    if premium != 'ALL': dff = dff[dff['premium_purchased'] == int(premium)]
    
    total = len(dff)
    if total > 0:
        spent = f"${dff['total_spent_usd'].mean():.1f}"
        completion = f"{dff['completion_rate'].mean()*100:.1f}%"
        churn = f"{(dff['churn_risk'].sum() / total)*100:.1f}%"
        
        # 1. Treemap
        fig_tree = px.treemap(dff.groupby(['country', 'major']).size().reset_index(name='count'), path=['country', 'major'], values='count')
        # 2. Signup Trend
        trend_df = dff.groupby('signup_month').size().reset_index(name='new_users').sort_values('signup_month', ascending=False)
        fig_trend = px.line(trend_df, x='signup_month', y='new_users', markers=True)
        fig_trend.update_xaxes(autorange="reverse")
        # 3. PCA Scatter
        fig_pca = px.scatter(dff.sample(n=min(2000, total), random_state=42), x='pca1', y='pca2', color='cluster_name', opacity=0.6)
        # 4. Radar Chart
        features = ['sessions_per_week', 'avg_session_minutes', 'completion_rate', 'quizzes_taken', 'total_spent_usd']
        categories = ['Buổi học/Tuần', 'Phút/Phiên', 'Tỷ lệ Hoàn thành', 'Số Quiz', 'Tổng chi tiêu']
        fig_radar = go.Figure()
        colors = {'Người học tích cực': '#e74c3c', 'Người dùng thụ động': '#2ecc71', 'Người học thông thường': '#f1c40f', 'Người săn chứng chỉ': '#3498db'}
        profile = dff.groupby('cluster_name')[features].mean().fillna(0)
        # Scale đơn giản về [0, 1] để vẽ
        for col in profile.columns:
            mx = profile[col].max()
            if mx > 0: profile[col] = profile[col] / mx
        for cname in profile.index:
            vals = profile.loc[cname].values.tolist()
            vals += vals[:1]
            fig_radar.add_trace(go.Scatterpolar(r=vals, theta=categories + [categories[0]], fill='toself', name=cname, line=dict(color=colors.get(cname, '#999999'))))
    else:
        spent, completion, churn = "$0.0", "0.0%", "0.0%"
        fig_tree, fig_trend, fig_pca, fig_radar = px.treemap(), px.line(), px.scatter(), go.Figure()
        
    for fig in [fig_tree, fig_trend, fig_pca, fig_radar]:
        fig.update_layout(margin=dict(t=10, l=10, r=10, b=10), template="plotly_white")
        
    return f"{total:,}", spent, completion, churn, fig_tree, fig_trend, fig_pca, fig_radar

@app.callback(
    Output("predict-output", "children"),
    Input("btn-predict", "n_clicks"),
    [State("p-sessions", "value"), State("p-duration", "value"), State("p-completion", "value"), State("p-spent", "value")]
)
def predict_metrics(n_clicks, sessions, duration, completion, spent):
    if n_clicks is None:
        return html.H6("Chưa thực hiện dự báo", className="text-muted m-0")
    try:
        model_purchase = joblib.load(dt_purchase_path)
        model_churn = joblib.load(dt_churn_path)
        
        # Tạo DataFrame giả lập các đặc trưng còn lại
        input_data = pd.DataFrame([{
            'age': 25, 'signup_days_ago': 180, 'sessions_per_week': int(sessions),
            'avg_session_minutes': float(duration), 'videos_watched': int(sessions*5),
            'quizzes_taken': 8, 'forum_posts': 4, 'completion_rate': float(completion/100.0),
            'courses_enrolled': 3, 'assignments_submitted': 6, 'total_spent_usd': float(spent),
            'total_weekly_minutes': float(sessions * duration), 'ai_recommend_click': 5,
            'ai_recommend_enroll': 2, 'country': 'Vietnam', 'major': 'Data Science',
            'premium_purchased': 1, 'discount_used': 1
        }])
        
        prob_p = model_purchase.predict_proba(input_data)[0][1]
        prob_c = model_churn.predict_proba(input_data)[0][1]
        
        c_churn = "alert-danger" if prob_c > 0.5 else "alert-success"
        c_purchase = "alert-success" if prob_p > 0.5 else "alert-warning"
        
        return html.Div([
            html.Div(className=f"alert {c_churn} py-2 mb-2", children=[
                html.Small("Xác suất rời bỏ (Churn Risk):"),
                html.H5(f"{prob_c*100:.1f}%", className="m-0 fw-bold")
            ]),
            html.Div(className=f"alert {c_purchase} py-2 m-0", children=[
                html.Small("Xác suất mua hàng tiếp theo:"),
                html.H5(f"{prob_p*100:.1f}%", className="m-0 fw-bold")
            ])
        ])
    except Exception as e:
        return html.Div(className="alert alert-warning py-2 m-0", children=f"Lỗi tải mô hình pkl: {str(e)}")

if __name__ == "__main__":
    app.run(debug=True, port=8050)

 