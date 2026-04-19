# Các câu lệnh Setup, Train và Run Project

Dưới đây là tổng hợp các lệnh bạn cần chạy (từ thư mục gốc `ml-monitoring`) để khởi động toàn bộ model từ đầu sau khi clone:

## 1. Chạy các Service hạ tầng (Infrastructure)
Lệnh này sẽ tiến hành build và chạy các container kho lưu trữ cần thiết như Database, MinIO, MLFlow, Prometheus, và Grafana trong background:
```bash
docker compose up --build -d postgres minio minio-init mlflow prometheus grafana
```

## 2. Cài đặt thư viện Python nội bộ và Train Model
Chạy các dòng lệnh sau trên Terminal để cài thư viện python (cần `boto3` bổ sung) và huấn luyện model, đồng thời đẩy version model này lên hệ thống MLFlow Registry:
```bash
python3 -m pip install -r scripts/requirements.txt
python3 -m pip install boto3
HTTPS_PROXY="" HTTP_PROXY="" no_proxy="*" python3 scripts/training.py
```
*(**Chú ý**: MacOS thường bị dính lưu proxy ngầm định ở `urllib3` ngăn chặn script gọi localhost của MLFlow/MinIO S3 , do đó ta cài thêm biến môi trường `no_proxy="*"` khi chạy script).*

## 3. Khởi trạy API Server & Evidently (Drift Detection)
Sau khi thiết lập model trong MLFlow xong và có version là `Production`, bật Model Deploy API và hệ thống báo cáo Evidently:
```bash
docker compose up --build -d api evidently
```

## 4. Bắn thử test metric cho Dashboard (Mô phỏng Request)
Chạy script dưới đây để ném thử fake dữ liệu / request vào model API, từ đó Prometheus lấy được thông số đẩy lên màn hình Grafana:
```bash
chmod +x scripts/test_dashboard.sh
./scripts/test_dashboard.sh
```
chmod +x run.sh, 
./run.sh

---

# Các Local URL Ứng Dụng (Giao diện)

Sau khi các services hoàn tất chạy (kết xuất ra chữ `Up/Healthy` trên terminal), bạn có thể nhấp vào các liên kết sau để xem giao diện cụ thể:

- **1. FastAPI (Model Serving Web API Docs)**: [http://localhost:8000/docs](http://localhost:8000/docs)
  *(Xem và test giao diện backend qua swaggerUI với endpoints `/health` và test data với `/predict`)*
  
- **2. MLFlow (Model Registry & Thông số Experiment)**: [http://localhost:5001](http://localhost:5001)
  *(Đã cấu hình lại từ port `5000` thành `5001` để tránh lỗi đụng chạm bị máy tính MacOS lấy mất cổng 5000 cho service AirPlay / Control Center mặc định)*
  
- **3. Grafana Dashboard (Giám sát Metrics & Data Drift)**: [http://localhost:3000](http://localhost:3000)
  *(Tài khoản đăng nhập thiết lập sẵn: `admin` / Mật khẩu: `admin`)*
  
- **4. Evidently AI Interface (Báo cáo trực quan ML)**: [http://localhost:8001](http://localhost:8001)
  *(Báo cáo Data Quality và trượt dữ liệu của Evidently)*
  
- **5. MinIO Console (Quản lý File Model S3 Object Sorage)**: [http://localhost:9001](http://localhost:9001)
  *(Tài khoản: `minio` / Mật khẩu: `minio123`)*
  
- **6. Prometheus (Bảng Raw Metrics Server)**: [http://localhost:9090](http://localhost:9090)
  *(Xem log và truy xuất câu lệnh biểu đồ gốc PQL)*
