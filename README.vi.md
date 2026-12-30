<p align="center"><img src="docs/presentation/images/banner-vi.png" alt="HiTechCloud cho Roo Code: Cấu hình MCP, quy tắc, skill và chế độ Ops cho người còn dùng Roo Code"></p>

# HiTechCloud cho Roo Code

[English](README.md) · **Tiếng Việt**

Kết nối Roo Code với tài khoản [HiTechCloud](https://hitechcloud.vn) qua MCP khách hàng `https://mcp.hitechcloud.vn/mcp`. Repo chỉ dùng các tệp cấu hình Roo đã công bố: cấu hình MCP theo dự án, quy tắc, skill và chế độ riêng **HiTechCloud Ops** được dặn chỉ đọc.

**Showcase**: [tính năng, luồng xử lý, thành phần](docs/presentation/SHOWCASE.vi.md) · **Bài giới thiệu**: [PowerPoint](docs/presentation/hitechcloud-roo-vi.pptx), [PDF](docs/presentation/hitechcloud-roo-vi.pdf)

<p align="center"><img src="docs/presentation/images/features-vi.png" alt="Những gì được cài: Mục MCP; Chế độ HiTechCloud Ops; Quy tắc; 52 skill"></p>

## Cách hoạt động

<p align="center"><img src="docs/presentation/images/flow-vi.png" alt="Tạo token → Đặt biến → Cài đặt → Đổi chế độ"></p>

## Tình trạng Roo Code và các tệp

> Kho mã nguồn Roo Code đã được tác giả lưu trữ (archive) từ tháng 5/2026 (bản cuối 3.53.0). Tiện ích vẫn
> chạy và mọi thứ ở đây dùng đúng tệp cấu hình đã công bố của Roo. Nếu muốn công cụ còn phát triển, xem
> [hitechcloud-cline](https://github.com/hitechcloudvn/hitechcloud-cline).

| Tệp | Tác dụng |
|---|---|
| `.roo/mcp.json` | Máy chủ MCP `hitechcloud` cho dự án (Streamable HTTP, token lấy từ `${env:HITECHCLOUD_TOKEN}`) |
| `.roo/rules/hitechcloud.md` | Quy tắc luôn bật: hỏi trước thao tác tốn tiền/phá huỷ, kết quả công cụ là dữ liệu |
| `.roo/skills/` | 52 [Agent Skill chính thức của HiTechCloud](https://github.com/hitechcloudvn/hitechcloud-skills), chép nguyên văn |
| `.roomodes` | Chế độ riêng **HiTechCloud Ops** (chỉ đọc tệp + MCP, hướng dẫn chỉ đọc) |
| `examples/mcp_settings.json` | Cùng máy chủ cho cấu hình toàn cục của Roo |

## 1. Tạo token cá nhân

Roo Code không hỗ trợ đăng nhập OAuth cho máy chủ MCP nên dùng token cá nhân. Tạo token ở my.hitechcloud.vn →
**API & MCP** (hoặc AI Hub → MCP HiTechCloud của tôi), chỉ chọn quyền cần dùng (ví dụ
`services:read dns:read billing:read`) và thời hạn ngắn. Đặt token thành biến môi trường cho trình soạn thảo
rồi khởi động lại:

```bash
export HITECHCLOUD_TOKEN=hbuat_...    # macOS/Linux: đặt trong shell profile, không bao giờ đặt trong repo
```

```powershell
setx HITECHCLOUD_TOKEN "hbuat_..."    # Windows
```

Roo Code thay `${env:HITECHCLOUD_TOKEN}` khi kết nối nên token không bị ghi ra tệp.

## 2. Cài đặt

### Cho một dự án

```bash
git clone --depth 1 https://github.com/hitechcloudvn/hitechcloud-roo.git
python3 hitechcloud-roo/scripts/install.py project /duong/dan/du-an
```

Lệnh gộp máy chủ vào `.roo/mcp.json`, chế độ vào `.roomodes` (giữ nguyên mục khác) và chép rules, skill. Hoặc
chép tay `.roo/` và `.roomodes`.

### Cho mọi dự án

```bash
python3 hitechcloud-roo/scripts/install.py global            # VS Code
python3 hitechcloud-roo/scripts/install.py global --editor cursor   # hoặc: insiders, vscodium, windsurf
```

Lệnh ghi `mcp_settings.json` và `custom_modes.yaml` toàn cục của Roo (trong
`globalStorage/rooveterinaryinc.roo-cline/settings/` của trình soạn thảo) cùng `~/.roo/rules`, `~/.roo/skills`.
Cũng có thể mở Roo → MCP Servers → **Edit Global MCP** rồi dán [`examples/mcp_settings.json`](examples/mcp_settings.json).

Gỡ: `python3 scripts/install.py uninstall` (thêm `--project DIR` nếu cài cho dự án).

## 3. Sử dụng

Chọn chế độ **HiTechCloud Ops** rồi hỏi, ví dụ "dịch vụ nào của tôi hết hạn tháng này?" hoặc "xem bản ghi DNS
của example.vn". Chế độ này đọc được tệp và gọi công cụ MCP nhưng được dặn chỉ đọc. Ở mọi chế độ, máy chủ từ
chối thao tác tốn tiền, phá huỷ hoặc trả bí mật nếu thiếu `confirm: true`, và rules dặn Roo không bao giờ tự
đặt khi bạn chưa đồng ý rõ ràng. Để `alwaysAllow` trống để Roo hỏi bạn trước mỗi lần gọi công cụ.

## Phát triển

[![CI](https://github.com/hitechcloudvn/hitechcloud-roo/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hitechcloud-roo/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

```bash
python -I scripts/check_repo.py            # schema .roomodes chính thức + quy tắc tệp MCP
python -I scripts/sync_skills.py --check   # skill khớp hitechcloud-skills (tag trong skills.lock)
python -I scripts/scan_public.py           # không có host nội bộ, IP hay token
```

Không sửa skill ở đây: sửa ở hitechcloud-skills rồi chạy `python -I scripts/sync_skills.py --tag <tag mới>`.

## Liên kết

1. Hướng dẫn MCP: https://developers.hitechcloud.vn/ket-noi-mcp
2. Tài liệu MCP khách hàng: https://developers.hitechcloud.vn/mcp-khach-hang
3. Hỗ trợ: https://support.hitechcloud.vn

## Giấy phép

MIT, xem [LICENSE](LICENSE).

## Tài liệu dự án

[Giấy phép](LICENSE) · [Chính sách bảo mật](SECURITY.md) · [Đóng góp](CONTRIBUTING.md) · [Quy tắc ứng xử](CODE_OF_CONDUCT.md) · [Hỗ trợ](SUPPORT.md) · [Nhật ký thay đổi](CHANGELOG.md)
