# Ngũ Hành Nhẫn Giả — Đợt 1: bộ mẫu duyệt (10/12/2026, chạy lại 19/12/2026, Codex trên máy host-share)

## Cập nhật 19/12
- Chạy trên máy Mac host-share (máy người khác share). Chỉ làm trong thư mục repo này; không đụng dự án nào khác trên máy, không đọc/sửa cấu hình Codex hay git của chủ máy.
- Đường dẫn dùng dấu `/`, Python là `python3`. Thiếu thư viện Python thì cài vào venv riêng trong repo (`.venv`, không commit).
- Làm theo skill karpathy-guidelines: nói rõ giả định, chỉ sửa đúng chỗ cần.
- Không dừng để hỏi; tự quyết theo đề. Chủ dự án đã duyệt: "duyệt cả 9 đề xuất và 10 câu ở §8 theo đúng đề xuất"; "làm từng ảnh một, kiểm từng ảnh, sai thì làm lại ngay".
- Game là game ninja tự sáng tác: không dùng tên, nhân vật, hình ảnh, nhạc hay cốt truyện của Naruto.

## Bối cảnh
Chủ dự án đã duyệt `docs/my-thuat/lang-la-ke-hoach-asset.md`: tên game **Ngũ Hành Nhẫn Giả**; duyệt cả 9 đề xuất và 10 câu ở §8 **theo đúng đề xuất kèm theo**. Giờ làm **chỉ bộ mẫu** (§4 dòng "1 — BỘ MẪU DUYỆT"), rồi DỪNG để chủ xem ảnh.

## Skill
imagegen của Codex để tạo ảnh. Đọc §2 (bản quyền), §2.2 (thiết kế thay thế), §3 (phong cách), §5 (cách giao) của kế hoạch trước khi vẽ.

## Việc (đúng thứ tự, TỪNG ẢNH MỘT)
0. Chuẩn bị tối thiểu cho đợt này (phần Đợt 0 mà bộ mẫu cần): prompt của 4 ảnh dưới đây không còn chữ "Naruto", tên nhân vật/làng/ký hiệu nguyên tác; ảnh tham chiếu dùng phải không còn ký hiệu xoáy lá (nếu còn thì không dùng làm tham chiếu).
1. **Phù hiệu làng mới** (theo §2.2 + §8): vẽ, rồi sửa phù hiệu trên `player_idle_3f` và `player_cast_3f`.
2. **`player_run_5f`**: dải nhân vật chạy 5 khung, cùng nét/màu/trang phục với `player_idle_3f` đã sửa.
3. **`tile_dat_van_1`**: 1 tile đất có vân.
4. **3 HUD**: đã có trên nhánh `dot-4-thi-cong`; đổi hoa văn xoáy giữa khung thành phù hiệu mới hoặc hoa văn trơn (§8 câu 7). Lắp thử bằng `tools/ui-dot4/lap_ba_mau_ui.py` và chụp HUD sau đăng nhập nếu chạy được game; không chạy được thì ghi rõ lý do.

## Kiểm sau MỖI ảnh (bắt buộc, trước khi sang ảnh tiếp)
Mở ảnh ra xem và ghi vào nhật ký: đúng kích thước và số khung theo §1; nền trong suốt thật (alpha, không còn nền chroma/viền); cùng phong cách với ảnh chuẩn §3; KHÔNG dính nguyên tác Naruto (không xoáy lá, không băng trán làng gốc, không nhân vật/núi Hokage, không chữ). Sai điểm nào thì làm lại ngay ảnh đó (tối đa 3 lần; vẫn sai thì ghi lại và dừng).

## Trả về
- Ảnh trong `docs/my-thuat/anh-nguon/dot1-mau/` + bản xem gộp `docs/my-thuat/anh-nguon/dot1-mau/xem-truoc.png` (cả bộ trên nền tối và nền sáng).
- Nhật ký kiểm từng ảnh: `handoff/2026-12-10-ngu-hanh-dot1-mau.md` (ảnh, cỡ, lần làm lại, lý do).
- Commit vào nhánh `ngu-hanh-nhan-gia` (repo CÔNG KHAI: không commit bí mật, keystore, env, .venv). Rồi `git push origin ngu-hanh-nhan-gia` (chỉ nhánh này, không force, không đụng main). Push bị từ chối vì máy không có quyền thì ghi rõ lỗi vào lời cuối, không tự đăng nhập hay đổi remote. Không làm sang Đợt 2.
- Lời cuối ≤12 dòng tiếng Việt, kèm đường dẫn tuyệt đối tới `xem-truoc.png`.
