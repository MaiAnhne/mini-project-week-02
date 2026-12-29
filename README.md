# Tuần 02 – DevOps và Docker

Đóng gói frontend, backend và ba dịch vụ dữ liệu.

Mốc gốc `64cb649fe31c894f3bd8ea1d09d485cb47b542e7`. Xem [hướng dẫn chi tiết](src/README.md).

## Chạy trong PowerShell

Từ thư mục tuần, tạo cấu hình riêng rồi thay các giá trị mẫu trong `src/.env` trước khi chạy.

```powershell
cd src
if (!(Test-Path .env)) { Copy-Item .env.example .env }
```

Dùng môi trường Python riêng cho mỗi tuần.

```powershell
python -m venv .venv
./.venv/Scripts/Activate.ps1
python -m pip install -r requirements.txt
python -m pytest -q
docker compose up -d --build
```

Mở [ứng dụng](http://localhost/).
