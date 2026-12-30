<p align="center"><img src="images/banner-vi.png" alt="HiTechCloud cho Roo Code"></p>

# Showcase: HiTechCloud cho Roo Code

[English](SHOWCASE.md) · **Tiếng Việt** · [Về README](../../README.vi.md)

Cấu hình MCP, quy tắc, skill và chế độ Ops cho người còn dùng Roo Code.

Tải về: [PowerPoint](hitechcloud-roo-vi.pptx) · [PDF](hitechcloud-roo-vi.pdf)

## Cho tiện ích không còn được phát triển

| Trước đây | Với dự án này |
| --- | --- |
| Roo không đăng nhập OAuth cho máy chủ MCP | Token lấy từ biến môi trường, không ghi ra tệp |
| Cài mới ghi đè chế độ và máy chủ đang có | install.py ghép thêm và giữ các mục khác |
| Chế độ Code có thể đụng tới tài khoản khi sửa mã | Chế độ Ops chỉ có đọc tệp và công cụ MCP |

## Những gì được cài

<img src="images/features-vi.png" alt="Mục MCP; Chế độ HiTechCloud Ops; Quy tắc; 52 skill">

## Từ token đến câu trả lời

<img src="images/flow-vi.png" alt="Tạo token → Đặt biến → Cài đặt → Đổi chế độ">

## Trong repo có gì

| Thành phần | Nhiệm vụ |
| --- | --- |
| .roo/ | mcp.json, quy tắc và skill cho dự án |
| .roomodes | Chế độ HiTechCloud Ops |
| examples/mcp_settings.json | Cùng máy chủ cho cấu hình toàn cục của Roo |
| scripts/install.py | Cài theo dự án hoặc toàn cục, và gỡ cài đặt |

## Cấu hình một dự án

1. Tạo token cá nhân chỉ đọc
2. Đặt HITECHCLOUD_TOKEN rồi khởi động lại trình soạn thảo
3. Chạy install.py project với thư mục của bạn
4. Chọn HiTechCloud Ops và đặt câu hỏi

```bash
export HITECHCLOUD_TOKEN=hbuat_...

git clone --depth 1 \
  https://github.com/hitechcloudvn/hitechcloud-roo.git
cd hitechcloud-roo

python3 scripts/install.py project /path/to/your/project
python3 scripts/install.py global
python3 scripts/install.py global --editor cursor
python3 scripts/install.py uninstall
```

## Điều cần biết

- **Roo Code đã lưu trữ.** Tác giả lưu trữ mã nguồn từ tháng 5/2026; bản cuối là 3.53.0
- **Lựa chọn còn phát triển.** hitechcloud-cline có cùng bộ công cụ cho Cline
- **Để trống alwaysAllow.** Khi đó Roo hỏi bạn trước mỗi lần gọi công cụ

## Xem trước bài giới thiệu

[<img src="images/deck-vi.png" alt="Xem trước bài giới thiệu">](hitechcloud-roo-vi.pdf)
