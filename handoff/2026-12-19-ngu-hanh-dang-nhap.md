# Ngũ Hành Nhẫn Giả · Màn đăng nhập · 19/12/2026

Bản thiết kế để duyệt, gồm giao diện ngang, dọc và luồng tới màn tạo nhân vật. [Màn ngang](../docs/my-thuat/anh-nguon/dang-nhap/man-dang-nhap.png) · [Màn dọc](../docs/my-thuat/anh-nguon/dang-nhap/man-dang-nhap-doc.png) · [MP4](../docs/my-thuat/anh-nguon/dang-nhap/hoat-anh-dang-nhap.mp4) · [GIF](../docs/my-thuat/anh-nguon/dang-nhap/hoat-anh-dang-nhap.gif).

## Tệp giao

Các ảnh nằm trong `docs/my-thuat/anh-nguon/dang-nhap/`. Hậu tố `x4` theo cách đặt tên asset của dự án.

| Tệp | Kích thước | Căn cứ và cách dùng |
|---|---:|---|
| `man-dang-nhap.png` | 1280 × 720 RGB | Bản ngang |
| `man-dang-nhap-doc.png` | 720 × 1280 RGB | Bản dọc, dựng ở 360 × 640 và xuất 2× |
| `logo-wordmark-599x136.png` | 599 × 136 RGBA | Phù hiệu và chữ một dòng, vừa slot logo `/Logo/1.png` theo brief 09 |
| `ui_logo_game_x4.png` | 512 × 256 RGBA | Phù hiệu và chữ xếp hai dòng, theo kích thước asset trong brief 08 và bảng cỡ. Dùng trong bản duyệt |
| `nen-dang-nhap-rong.png` | 1920 × 1080 RGB | Khung cảnh gốc mới từ hai lớp Đợt 3, thêm tiền cảnh cây và sương. Dùng một ảnh phủ khung ngang hoặc cắt theo màn dọc |
| `ui_nen_dangnhap_x4.png` | 1024 × 576 RGB | Kích thước mẫu nền trong brief 08–09 |
| `ui_khung_dangnhap_9o_x4.png` | 40 × 320 RGBA | Tám miếng 40 × 40 theo thứ tự atlas đã duyệt Đợt 1 |
| `ui_khung_dangnhap_long_x4.png` | 40 × 40 RGBA | Miếng thứ chín, màu giấy kem khi ghép khung |
| `ui_o_nhap_thuong_x4.png`, `ui_o_nhap_dang_go_x4.png` | 600 × 84 RGBA mỗi tệp | Cỡ đề xuất, viền đậm hơn ở trạng thái đang gõ |
| `ui_nut_vao_game_x4.png`, `ui_nut_vao_game_nhan_x4.png` | 600 × 96 RGBA mỗi tệp | Cỡ đề xuất cho nút đã ghép. Dùng nắp và thân từ mẫu 3 mảnh thường / nhấn Đợt 1–2 |
| `ui_nut_dang_ky_x4.png`, `ui_nut_quen_mat_khau_x4.png` | 288 × 72 RGBA mỗi tệp | Cỡ đề xuất, hai nút chữ giấy kem viền gỗ |
| `ui_chon_may_chu_x4.png` | 600 × 92 RGBA | Cỡ đề xuất, tấm hàng có mũi tên, chữ do giao diện đặt |
| `ui_thanh_tai_nen_x4.png`, `ui_thanh_tai_day_x4.png` | 400 × 48 RGBA mỗi tệp | Tách nền và phần đầy để cắt theo tiến độ. Tham chiếu cỡ thanh nạp trong brief 08 |
| `hoat-anh-dang-nhap.mp4` | 1280 × 720 | H.264, không âm thanh, ghi từ Playwright |
| `hoat-anh-dang-nhap.gif` | 560 × 316 | Bản nhẹ để xem nhanh, lấy từ MP4 ở 10 fps |

Đối chiếu nguồn kích thước trong [brief 08](../docs/my-thuat/dot-4-ke-hoach-tong-the/08-giao-dien.md), [brief 09](../docs/my-thuat/dot-4-ke-hoach-tong-the/09-chan-dung-thuong-hieu.md), [manifest](../docs/my-thuat/dot-4-ke-hoach-tong-the/manifest-dot-4.json) và [bảng cỡ](../docs/my-thuat/kich-thuoc-anh.json). Không tìm thấy slot riêng được tài liệu xác nhận cho ô nhập và nhóm nút đăng nhập mới. Cỡ các tệp này là kích thước nguồn đề xuất cho Unity.

## Chữ, vật liệu, hoạt ảnh

- Chữ logo là chuỗi NFC `NGŨ HÀNH NHẪN GIẢ` vẽ từ font Noto Serif, có lớp đổ màu kim loại và vân đồng. Ghép phù hiệu Tùng Hoả đã duyệt bằng PNG nguyên mẫu. Tiêu đề dùng Noto Serif, nhãn và nút dùng Be Vietnam Pro. Cả hai font theo SIL Open Font License 1.1. Bộ giao chứa điểm ảnh kết xuất. [Giấy phép Noto Serif](https://raw.githubusercontent.com/google/fonts/main/ofl/notoserif/OFL.txt) · [Giấy phép Be Vietnam Pro](https://raw.githubusercontent.com/google/fonts/main/ofl/bevietnampro/OFL.txt).
- HTML/CSS/JS dựng và chạy offline. Bản ghi đi từ cảnh có sương và hạt bay → logo sáng dần → bảng trượt nhẹ → gõ tên và mật khẩu đã che → nút co 0,97 → chọn máy chủ → tải → mờ vào khung tạo nhân vật với tư thế đứng tĩnh. Bảng vào 200 ms, thoát 160 ms, easing không bật nảy. Tên máy chủ và tài khoản trong video để minh họa.
- Giữ cấu trúc ngang một bên cảnh và logo, một bên bảng đăng nhập. Bản dọc xếp logo trên bảng, cùng thứ tự trường và nút. Hai PNG cho thấy trạng thái trống trước khi người chơi gõ. Dùng lại màu giấy kem, viền gỗ cam và nút đã duyệt.

## Soát và sửa

- Codex độc lập `gpt-6.2-sol` soát cả 17 PNG và giải mã MP4/GIF. Chữ Việt, độ đọc trên điện thoại, cỡ tệp và tạo hình nhận diện đạt. Lượt đưa đi soát còn cây tiền cảnh lặp, logo nháy ở khung đầu, một khung nút mất nền khi nhấn và chuyển cuối quá gắt.
- Đã thay cây góc phải bằng cây nhỏ khác dáng, giữ trạng thái mở trước khi trang vẽ và cắt đoạn nạp đầu khỏi bản ghi. Nền nút thường giữ nguyên khi lớp màu nhấn hiện lên. Hàng máy chủ được chọn có viền đồng đậm trong 220 ms. Hai đoạn mờ 160/200 ms quanh cảnh cuối được chuẩn lại khi xuất MP4 để hiện đủ khung trung gian. Nhân vật ở khung cuối lấy từ tạo hình người chơi Tùng Hoả đã duyệt.
- Bản cuối giải mã đủ 299 khung, 25 fps, **11,96 giây**, MP4 2.050.582 byte. GIF 1.771.519 byte. Kiểm bằng khung giải mã xác nhận mở chỉ có cảnh, logo lên trước bảng, nút giữ nền suốt lượt bấm, nền tối dần và khung tạo nhân vật sáng dần rồi đứng yên. Playwright mở cả hai bố cục, kiểm nội dung và font, không báo lỗi tải tệp hay lỗi trang.

## Khi dựng trong Unity

1. Dùng ảnh 599 × 136 nếu tiếp tục slot logo hiện tại. Khi dựng bố cục theo bản duyệt, dùng logo 512 × 256. Nạp ảnh nền rộng như một lớp phủ có vùng cắt ngang/dọc, sau đó điều chỉnh lớp sương và hạt bay theo tỉ lệ màn hình.
2. Dựng khung từ tám viền và lòng giấy. Dùng tệp nút có chữ làm mẫu duyệt, đưa nhãn nút vào phần chữ của client để giữ dấu, vị trí và khả năng hiển thị theo cỡ. Nối ô nhập với bộ gõ, ẩn/hiện mật khẩu, kiểm focus và bàn phím điện thoại.
3. Nối Vào game, Đăng ký, Quên mật khẩu và chọn máy chủ với luồng thật. Đổ tiến độ thật vào thanh tải và dùng khung cuối để so bố cục màn tạo nhân vật. Kiểm màn ngang, dọc, hiệu ứng chuyển và glyph tiếng Việt trong Game View.
