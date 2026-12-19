# Ngũ Hành Nhẫn Giả · Thầy Huấn Luyện · 19/12/2026

Chủ dự án duyệt làm sớm Thầy Huấn Luyện Mộc Sư Phụ để thay hình NPC ở map 1. Lượt này giao hình toàn thân và chân dung. Hình mới đi cùng nhân vật người chơi Đợt 1–2 trong [kế hoạch §1.4, §2.2, §4 và §8](../docs/my-thuat/lang-la-ke-hoach-asset.md).

## Skill và đầu vào

- Dùng `imagegen` tích hợp và kiểm từng ảnh. Chưa tìm được tệp skill `karpathy-guidelines`. Giữ phạm vi ở hai ảnh và tệp bàn giao, ghi rõ quyết định hình học, đo trước khi chốt.
- Cùng thư mục gốc `/Users/trananhhh/kn-ngu-hanh-nhan-gia/`, lấy khung 1 của `docs/my-thuat/anh-nguon/dot1-mau/player_idle_3f_chroma.png` làm thước sạch, `docs/my-thuat/anh-nguon/dot1-mau/phu_hieu_tung_hoa.png` làm mẫu phù hiệu và `docs/my-thuat/anh-nguon/dot2/player_la_portrait_chroma.png` làm mẫu chân dung. Thước số đo lấy từ [brief 02](../docs/my-thuat/dot-4-ke-hoach-tong-the/02-npc.md).
- Các mục số 1–2 trong [02-npc.json](../docs/my-thuat/dot-4-ke-hoach-tong-the/02-npc.json) và [manifest tổng](../docs/my-thuat/dot-4-ke-hoach-tong-the/manifest-dot-4.json) quy định 1254 × 1254, một khung mỗi ảnh, chân dung đích 200 × 200. Giữ cỡ slot đang dùng theo §1.4. Tên `_chroma` theo §1.4, bản giao PNG RGBA alpha thật như bộ Đợt 1–2.

## Thứ tự vẽ

1. `master_thay_huan_luyen_x4_chroma.png` · 1254 × 1254 · một khung đứng nhìn phải. Thầy trung niên tóc ngắn pha bạc, búi nhỏ thấp ở gáy, ria mỏng, khăn vắt vai, áo dài nâu xám, thước gỗ và phù hiệu Tùng Hoả trên ngực. Hai giày đặt cùng mốc chân, thước gỗ cao hơn mốc đó. Mục tiêu cao 688 px, tóc đến cằm 266–271 px, mặt 96–99 px theo thước.
2. `thay_huan_luyen_portrait_chroma.png` · 1254 × 1254 · một khung đầu và vai nhìn phải. Cùng diện mạo, trang phục, khăn và phù hiệu với ảnh toàn thân. Đọc rõ khi thu 200 × 200.

## Nơi lưu và nghiệm thu

- Lưu hai ảnh và `xem-truoc.png` trong `docs/my-thuat/anh-nguon/npc-thay-huan-luyen/`. Bản xem có hai nền, thầy và người chơi dùng cùng tỉ lệ từ pixel nguồn và đứng cùng đường đất.
- Đo cỡ, alpha, số khung, hai vùng đế giày ở cạnh dưới, cỡ đầu và khả năng đọc chân dung ở 200 px. Kiểm bộ tạo hình bằng mắt, gồm phần trán, mũi, tóc, áo và phù hiệu. Chạy cổng ảnh phù hợp và kiểm thử phần ảnh dùng lại. Một Codex độc lập soát trước khi chốt.
- Ghi prompt, số lần sửa, kết quả và chỗ còn lệch trong `handoff/2026-12-19-ngu-hanh-thay-huan-luyen.md`. Giữ nguyên ảnh các đợt cũ, manifest, bảng cỡ, `asset-lock.json` và `D:\NRO_Project`.
