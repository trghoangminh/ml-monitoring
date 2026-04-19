#!/bin/bash

echo "=============================================="
echo "KHỞI ĐỘNG HẠ TẦNG (INFRASTRUCTURE)"
echo "=============================================="
# Fix lỗi PATH trên MacOS
export PATH=$PATH:/Applications/Docker.app/Contents/Resources/bin:/usr/local/bin

# Tắt project cũ nếu có
docker compose down

# Bật hệ thống backend (DB, MLFlow, MinIO, Grafana)
docker compose up --build -d postgres minio minio-init mlflow prometheus grafana

echo "Chờ 15s để hệ thống sẵn sàng..."
sleep 15

echo "=============================================="
echo "📦 CÀI ĐẶT THƯ VIỆN & TRAIN MODEL (INSTALL & TRAIN)"
echo "=============================================="
# Cài đặt thư viện python 
python3 -m pip install -r scripts/requirements.txt
python3 -m pip install boto3

# Chạy file train model, tắt lỗi proxy MacOS ẩn
echo "Đang train model..."
HTTPS_PROXY="" HTTP_PROXY="" no_proxy="*" python3 scripts/training.py

echo "=============================================="
echo "KHỞI CHẠY API & EVIDENTLY (RUN)"
echo "=============================================="
# Bật FastAPI app và Evidently lên
docker compose up --build -d api evidently

echo "Chờ 10s để API bật hoàn toàn..."
sleep 10

echo "=============================================="
echo "BẮN THỬ TEST METRICS LÊN GRAFANA (MINI SIMULATOR)"
echo "=============================================="
chmod +x scripts/test_dashboard.sh
./scripts/test_dashboard.sh

echo "=============================================="
echo "ĐỂ CHẠY ADVANCED SIMULATOR (MÔ PHỎNG DRIFT LIÊN TỤC)"
echo "=============================================="
echo "Bạn có thể mở một Terminal khác và chạy các lệnh sau:"
echo "  cd simulations"
echo "  python3 -m pip install -r requirements.txt"
echo "  python3 run_simulation.py -n 300 -s moderate_drift --analyze"
echo "  (hoặc chạy lệnh tương tác: python3 scenarios.py)"
echo ""

echo "=============================================="
echo "=============================================="
echo "1. API Web Docs:       http://localhost:8000/docs"
echo "2. MLFlow Registry:    http://localhost:5001"
echo "3. Grafana Dashboard:  http://localhost:3000 (admin / admin)"
echo "4. Evidently UI:       http://localhost:8001"
echo "5. MinIO Console:      http://localhost:9001 (minio / minio123)"
echo "6. Prometheus:         http://localhost:9090"
