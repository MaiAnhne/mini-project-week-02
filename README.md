# Tuần 02 – Đóng gói ứng dụng bằng Docker

Triển khai giao diện Next.js, máy chủ FastAPI, Nginx và ba dịch vụ dữ liệu bằng Docker Compose.

## Khởi động bằng Docker Compose

Mở Docker Desktop và PowerShell tại thư mục `week-02`. Nếu đang chạy tuần khác, dừng hệ thống đó trước vì hai tuần dùng chung cổng và tên container.

```powershell
cd src
if (!(Test-Path .env)) { Copy-Item .env.example .env }
$env:COMPOSE_PROJECT_NAME = "week02"
```

Mở `.env`, thay `SECRET_KEY`, mật khẩu quản trị và thông tin kết nối cơ sở dữ liệu. Tên dự án trên dành cho lần chạy mới. Nếu dùng lại dữ liệu cũ, chọn đúng tên dự án trước khi khởi động. Ví dụ, với dữ liệu của dự án `auth_api_demo`, đặt `$env:COMPOSE_PROJECT_NAME = "auth_api_demo"` thay cho `week02`. Dùng cùng cửa sổ PowerShell cho các lệnh tiếp theo.

```powershell
docker compose config --quiet
docker compose up -d --build --wait
docker compose ps
Invoke-RestMethod http://localhost/api/health/services
```

Khi cả sáu container báo `healthy`, mở [Swagger](http://localhost/api/docs). Thử đăng ký, đăng nhập và xem hồ sơ trên [trang xác thực](http://localhost/).

## Xem nhật ký và dừng ứng dụng

```powershell
docker compose logs --tail 50 backend
docker compose down
```

Lệnh dừng trên giữ các volume dữ liệu. Xem [cấu trúc, kiểm thử và triển khai](src/README.md) để chạy từng phần hoặc sao lưu dữ liệu.
