# Ngũ Hành Nhẫn Giả — mẫu Đợt 1, 19/12/2026

Đã kiểm xong phù hiệu Tùng Hoả. Đợt 1 dừng ở bước sửa ảnh đứng vì thiếu dải nguồn. Tên game dùng theo đề bài ngày 19/12. Codex chạy `gpt-6.2-sol`, tạo ảnh bằng công cụ ImageGen tích hợp.

| Ảnh | Cỡ và số khung | Số lần làm lại | Kết quả |
|---|---|---:|---|
| [`phu_hieu_tung_hoa.png`](../docs/my-thuat/anh-nguon/dot1-mau/phu_hieu_tung_hoa.png) | 512 × 512 RGBA, 1 khung | 1 | Lần đầu ra ba cụm lá, mỗi cụm có nhiều lá kim. Lần hai đúng ba lá tách bạch phía trên ngọn lửa trên thẻ gỗ lục giác. Nét tối, vân gỗ và màu cam ấm theo §3. Soi trên hai nền, không thấy xoáy lá, chữ hoặc chi tiết nguyên tác. |
| [`xem-truoc.png`](../docs/my-thuat/anh-nguon/dot1-mau/xem-truoc.png) | 1024 × 512 RGB, 1 khung | 0 | Một phù hiệu ghép trên hai nền đặc màu tối và sáng. Đây là bản xem của phần đã có. |
| `player_idle_3f_chroma.png` | Yêu cầu 2172 × 724, 3 khung | 0 | Thiếu dải nguồn để giữ nguyên pixel ngoài phù hiệu. |
| `player_cast_3f_chroma.png` | Yêu cầu 2172 × 724, 3 khung | 0 | Thiếu dải nguồn. |
| `player_run_5f_chroma.png` | Yêu cầu 3620 × 724, 5 khung | 0 | Chờ ảnh đứng đã sửa để khớp nét, màu, trang phục và cỡ đầu. |
| `tile_dat_van_1_x4.png` | Yêu cầu 96 × 96, 1 khung | 0 | Chưa tới bước vẽ theo thứ tự của đề. |
| `ui_hud_khung_trai_x4.png` | Yêu cầu 620 × 164, 1 khung | 0 | Thiếu PNG nguồn của Đợt 4. |
| `ui_khung_popup_9o_x4.png` | Yêu cầu 40 × 320, 1 dải tĩnh 8 ô | 0 | Thiếu PNG nguồn của Đợt 4. |
| `ui_nut_thuong_3manh_x4.png` | Yêu cầu 120 × 96, 1 dải tĩnh 3 mảnh | 0 | Thiếu PNG nguồn của Đợt 4. |

## Kiểm và lý do dừng

- Phù hiệu là ảnh thiết kế nên lấy cỡ vuông 512 px. Ảnh sinh 1254 × 1254 được tách nền bằng `artqa.extract_alpha`, căn lại trên canvas và thu LANCZOS. Lần đầu đo sau khi thu còn 108 pixel nền tím tại mép. Đã khử ám tím ở vùng viền và đo lại.
- Kết quả cổng ảnh. `PASS: 512×512 RGBA, 1 khung, 122719 px alpha=0, 0 px tím có alpha, 31445 màu ở vùng đục.` Ba phép thử làm sai cỡ, làm nền đục và cài một điểm tím có alpha đều bị kiểm tra chặn.
- Cả năm PNG nguồn được liệt kê ở bảng đều vắng trên đĩa, trong `ngu-hanh-nhan-gia` và trong `origin/dot-4-thi-cong`. Hai dải nằm dưới `docs/my-thuat/anh-nguon/vertical-slice-v1/`, ba PNG UI nằm dưới `docs/my-thuat/anh-nguon/dot-4/08-giao-dien/`. Git bỏ qua thư mục `anh-nguon`. Bản repo có sprite đã cắt nhỏ, ảnh chụp và bản sao UI trước khi lắp. Chúng thiếu dữ liệu để đối chiếu từng pixel với các PNG nguồn.
- Thử bước `stage` của `tools/ui-dot4/lap_ba_mau_ui.py` trả mã 2 cùng lỗi `UI-DOT4-SOURCE-MISSING docs/my-thuat/anh-nguon/dot-4/08-giao-dien/ui_hud_khung_trai_x4.png`. Repo cũng thiếu dự án Unity, nên chưa lắp và chưa có ảnh HUD sau đăng nhập của Đợt 1.
- Không tìm thấy tệp skill `karpathy-guidelines` trong các vị trí skill sẵn có. Đã áp dụng phần hướng dẫn được ghi trong mục Cập nhật 19/12 của đề bài, gồm nêu giả định về cỡ phù hiệu và giới hạn sửa trong phần cần bàn giao.

## Prompt đã chạy với ImageGen

Lần đầu

> Use case: logo-brand. Create one original village badge for a hand-painted 2D East-Asian ninja–wuxia fantasy RPG. Center one compact front-facing hexagonal dark reddish-brown wooden tablet with a clean near-black contour, softly beveled amber-orange rim, and unmistakable inlaid gold-orange symbol: an angular three-needle pine sprig above one small stylized three-point flame, with clear negative space between pine and fire. No circles, curves that coil, lettering, numbers, watermark, strings, extra objects or floating particles. Fine hand-painted cel-shaded wood texture and warm highlights from upper left, shapes readable even when reduced to 20 pixels. Full badge contained, ample even padding, square composition on a single flat RGB(246,4,242) magenta key background, no cast shadow outside the badge.

Lần làm lại

> Use case: logo-brand. Draw one original Tùng Hoả village badge from an original East-Asian fantasy ninja-wuxia game. Center a front-facing compact HEXAGONAL dark chestnut WOOD tablet with clean dark outline and subtle hand-painted orange bevel. Insignia: exactly THREE broad separate golden tapered pine needles, all meeting at one junction on a short vertical stem, like a three-pronged pine sprig viewed flat from the front. Count visible needles: one left, one upright, one right. The pine sprig has no side branches and no clusters, just three blades. Separately directly below the sprig, one small and simple warm orange flame with one main point and two short side points. Keep visible dark wood between sprig and flame. Generously spaced, recognizable when the whole icon is 20 px wide. Rich cel-shaded wood texture, top-left light, no typography, spirals, circle outlines, cast shadow, secondary icons or extraneous marks. Square canvas, single flat RGB(246,4,242) magenta key background with enough margin.
