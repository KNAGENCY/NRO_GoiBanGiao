# Soát đối kháng: kế hoạch nội dung ra mắt (CHỈ ĐỌC)

## Bối cảnh
Điều phối vừa viết `docs/superpowers/specs/2026-12-08-noi-dung-ra-mat-an-thon-ky-hiep.md` (30 map, 45 quái, 35 NPC, 20 boss, ~1.580 ảnh) cho game **Ẩn Thôn Kỳ Hiệp** chạy trên lõi giao thức Ngọc Rồng (máy chủ Go `server/`, client Unity `D:\NRO_Project`). Bạn là người soát độc lập, mặc định "chưa đạt": tìm chỗ sai, chỗ không làm được, chỗ còn dính bản quyền Naruto.

## Đọc
- Tài liệu cần soát (trên).
- `docs/my-thuat/lang-la-ke-hoach-asset.md` §2 (bản quyền), §8 (đã chốt), §9 (so game gốc).
- `docs/superpowers/specs/2026-07-23-naruto-tren-loi-nro-design.md` (thiết kế cũ: thang 21 bậc, 36 nhiệm vụ), `docs/superpowers/specs/2026-09-03-kh8-kho-noi-dung-design.md`.
- Máy chủ: `server/kho-noi-dung/*.yaml` (đặc biệt ghi chú đầu `lang.yaml`: client cũ chỉ gửi id làng 0/1/2), `server/internal/game/banDo.go`, `lang.go`, `hinhdang.go`, `npc.go`, `boss.go`.
- Client (chỉ đọc): `D:\NRO_Project\Assets\Scripts` nếu cần kiểm giới hạn (số map, số NPC, id mob, id ảnh).

## Kiểm
1. **Khả thi với client/giao thức**: giới hạn số map/tile/bg/mob/npc/effect id; làng 0/1/2 trong gói tạo nhân vật vs 5 làng; map chung nhiều làng; ô trang bị thứ 5 (ra-đa) đổi thành phù hiệu có được không.
2. **Nhất quán số**: tổng từng bảng khớp §10 (đếm lại bằng tay/script), số quái theo map khớp bảng quái, GĐ1–4 cộng lại ≈ 1.580.
3. **Bản quyền**: còn tên/khái niệm nào là của Naruto (hoặc Dragon Ball) không — tên làng, bậc, chiêu, NPC, boss, cốt truyện, "Bảy Cuộn Thiên Thư" có quá sát "7 viên ngọc rồng" không.
4. **Thiếu**: thứ một game kiểu Ngọc Rồng cần lúc ra mắt mà tài liệu bỏ sót (vd nạp/cửa hàng, quà đăng nhập, sự kiện, bản đồ thế giới, âm thanh).

## Tệp được sửa
Chỉ `handoff/2026-12-08-soat-noi-dung-ra-mat.md`. Không sửa tài liệu được soát.

## Bàn giao
Danh sách phát hiện, xếp nặng → nhẹ, mỗi mục: chỗ (tệp:dòng), vì sao sai, đề xuất sửa, mức (chặn / nên sửa / góp ý). Kết luận cuối: ĐẠT / CHƯA ĐẠT.
