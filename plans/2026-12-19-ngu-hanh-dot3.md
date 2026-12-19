# Ngũ Hành Nhẫn Giả · Đợt 3 · 19/12/2026

Đợt 2 đã được nhận. Đợt này thay hai lớp nền thiếu chiều rộng của map 1 và vẽ ba biến thể đất theo [kế hoạch §4](../docs/my-thuat/lang-la-ke-hoach-asset.md#4-thứ-tự-làm-và-chia-đợt). Vách Linh Thú dùng địa hình tự nhiên, không có tượng hoặc hình khắc mặt người.

## Đầu vào

- Cỡ lấy từ [05-map](../docs/my-thuat/dot-4-ke-hoach-tong-the/05-map.md#61-làng-lá-map-1), [manifest tổng](../docs/my-thuat/dot-4-ke-hoach-tong-the/manifest-dot-4.json), [bảng cỡ](../docs/my-thuat/kich-thuoc-anh.json) và dòng 1a §5 của [sổ dự án](../BAT-DAU-TU-DAY.md#5-còn-gì-chưa-làm). Tên vách theo đề xuất đổi tên §2.4. Mỗi PNG có một khung.
- Mẫu đất `/Users/trananhhh/kn-ngu-hanh-nhan-gia/docs/my-thuat/anh-nguon/dot1-mau/tile_dat_van_1_x4.png`. Tông cỏ lấy từ `docs/my-thuat/map-1-lang-la/anh-da-tao/tile_co_mat_x4.png`. Không đưa nền cũ có tác phẩm khác vào công cụ tạo ảnh.
- Dùng skill `imagegen` để vẽ, xử lý raster để đúng cỡ và khớp mép. Tệp skill `karpathy-guidelines` thiếu trên máy, áp dụng hướng dẫn của đề bài về phạm vi và ghi rõ giả định.

## Tệp và brief theo thứ tự làm

| Tệp | Cỡ x4 | Cách vẽ |
|---|---|---|
| `nen_vach_linhthu_rong_x4.png` | 2976 × 768 | Vách núi đá xám tự nhiên, nhiều tầng đá gãy và thông nhỏ bám sườn, có xa gần bất đối xứng. Thấy trời xanh sáng ở trên, chân núi chìm vào xanh lam. Không tượng, không người, không hình khắc, không kiến trúc. Một dải liên tục. |
| `nen_lang_xa_rong2_x4.png` | 2976 × 576 | Mái ngói đất nung, nhà gỗ tường vữa kem, tháp nhỏ với mái nhiều tầng và cây xanh. Cảnh cùng bảng màu với vách, góc nhìn ngang, phối cảnh xa dịu màu. Tán cây/mái phủ dải trên. Chân làng chìm vào xanh lam. |
| `tile_dat_van_2_x4.png` | 96 × 96 | Lòng đất nâu với hai hoặc ba nhánh rễ gỗ từ phía trên, mảnh dần và chìm vào đất. Nét vân nhìn thấy ở x2. |
| `tile_dat_van_3_x4.png` | 96 × 96 | Đất nâu và ba đến bốn viên cuội xám đất, mỗi viên chiếm khoảng 20–30 px, có mặt sáng/tối tách bạch. |
| `tile_dat_van_4_x4.png` | 96 × 96 | Lòng đất nén có các lớp mảnh ngang, ngắt đoạn và uốn nhẹ. Ít đá hơn tile 3, đủ tương phản để còn đọc được các lớp đá đất. |

## Lưu, kiểm và bàn giao

- Lưu năm PNG và `xem-truoc.png` trong `docs/my-thuat/anh-nguon/dot3/`. Hai nền RGB đặc, hàng đáy `(10, 86, 154)` theo brief. Khung xem 1280 × 720 ghép nền vách, làng và các hàng tile. Mỗi lớp nền xuất hiện một dải ở khung xem. Kiểm mép trái/phải khi cuộn qua chu kỳ.
- Ba ô đất RGBA đục toàn phần như tile 1. Dùng cùng biên với tile 1 trên cả bốn cạnh và giữ độ sáng cả bộ trong khoảng 8% để giảm cảm giác ô bàn cờ. Thử lặp từng tile 3×3 và ghép chéo cả bốn ô.
- Đo cảnh ghép bằng `tools/map-lang-la/do-map.py`, mục tiêu đất phẳng ≤40%. Số đo là của bản ghép. Ghi đạt/chưa đạt và tách khỏi việc đo trong trò chơi.
- Sau lượt tự kiểm, giao toàn bộ ảnh cho một Codex độc lập soát và xử lý các lỗi phát hiện. Ghi ảnh, cỡ, phép đo và số lượt sửa vào `handoff/2026-12-19-ngu-hanh-dot3.md`.
- Phạm vi gồm ảnh Đợt 3, brief, handoff và hai sổ dự án. Không chỉnh ảnh của đợt trước, bảng cỡ, manifest cũ, khoá tài sản hoặc dự án Unity.
