# Kế hoạch nội dung ra mắt — Ẩn Thôn Kỳ Hiệp

> Viết 08/12/2026 cho **chủ dự án**. Chủ dự án đã duyệt quy mô **~1.580 ảnh** (`docs/my-thuat/lang-la-ke-hoach-asset.md` §9.1). Tài liệu này chốt **cụ thể từng map, quái, NPC, boss, trang bị** để: (1) máy chủ biết phải khai dữ liệu gì, (2) mỹ thuật biết phải vẽ gì, theo thứ tự nào.
>
> Mọi tên dưới đây là **tên riêng của game**, không lấy từ Naruto hay Ngọc Rồng (xem §2.1 của kế hoạch asset). Số liệu chỉ số (máu, sát thương, giá) **không** nằm ở đây — chúng thuộc vòng cân bằng KH13.

---

## 1. Khung game (giữ cơ chế Ngọc Rồng, thay vỏ)

| Cơ chế (giữ từ lõi NRO) | Tên trong Ẩn Thôn Kỳ Hiệp |
|---|---|
| Hành tinh (3) | **Làng** (5): Tùng Hoả · Phong Sa · Thuỷ Liên · Thạch Lĩnh · Lôi Vân |
| Sức mạnh / tiềm năng | **Nhẫn lực** / **điểm tu luyện** |
| KI | **Chakra** (đã chốt giữ) |
| Danh hiệu 21 bậc | **Thang 21 bậc nhẫn giả** (§1.1) |
| Ngọc rồng 7 viên | **Bảy Cuộn Thiên Thư** |
| Đại hội võ thuật | **Hội Võ Ngũ Thôn** |
| Bang hội | **Gia tộc** |
| Đệ tử | **Linh thú** (sau ra mắt) |

### 1.1 Thang bậc (thay bảng §7.4 của thiết kế cũ — bảng cũ dùng Genin/Chunin/Jonin/ANBU/Kage/Lục Đạo)

| Bậc | Cấp | Ra mắt có? |
|---|---|---|
| Học Đồ | 1–3 | ✅ |
| Hạ Nhẫn | 4–7 | ✅ |
| Trung Nhẫn | 8–9 | ✅ |
| Thượng Nhẫn | 10–11 | ✅ |
| Tinh Nhuệ | 12–13 | ✅ |
| Ám Vệ | 14–15 | ✅ (vùng cuối khi ra mắt) |
| Trưởng Lão | 16–18 | ⏳ bản cập nhật 1 |
| Ẩn Sĩ | 19–20 | ⏳ bản cập nhật 2 |
| Kỳ Hiệp | 21 | ⏳ bản cập nhật 2 |

**Ra mắt mở tới cấp 15.** Cấp 16–21 là nội dung cập nhật, giống cách game gốc mở dần.

### 1.2 Cách đi của người chơi

Mỗi làng có **làng chính + 2 vùng tân thủ riêng** (cấp 1–7), để 5 làng khác nhau ngay từ đầu. Từ cấp 8 trở đi, người chơi 5 làng **gặp nhau ở vùng chung** (cấp 8–15). Cách này giống game gốc (3 hành tinh tách riêng lúc đầu, về sau dùng chung map) và **tiết kiệm ảnh nhất**: vùng chung vẽ một lần cho cả 5 làng.

---

## 2. Map — 30 map, 8 bộ tile

| # | Map | Cấp | Bộ tile | Quái | Ghi chú |
|---|---|---|---|---|---|
| 1 | **Tùng Hoả Thôn** (làng) | — | T1 Tùng Hoả | — | đã có map 1, vẽ nốt theo đợt 4 |
| 2 | Bãi Tập Tùng Hoả | 1–3 | T1 | Sói Rừng, Lợn Rừng | |
| 3 | **Khu Rừng Cổ Thụ** | 4–7 | T6 Rừng | Nhện Độc, Khỉ Rừng | map 6 đợt 4 |
| 4 | **Phong Sa Thôn** | — | T2 Phong Sa | — | |
| 5 | Ốc Đảo Cát | 1–3 | T2 | Bọ Cạp Cát, Rắn Lục | |
| 6 | Hẻm Gió Hú | 4–7 | T2 | Lính Gác Cát, Golem Cát | |
| 7 | **Thuỷ Liên Thôn** | — | T3 Thuỷ Liên | — | |
| 8 | Bến Sương | 1–3 | T3 | Cua Đá, Cá Mập Đầm | |
| 9 | Đầm Lau Mờ | 4–7 | T3 | Thuỷ Xà, Lính Gác Sương | |
| 10 | **Thạch Lĩnh Thôn** | — | T4 Thạch Lĩnh | — | |
| 11 | Mỏ Đá Bỏ Hoang | 1–3 | T4 | Dê Núi, Nhện Đá | |
| 12 | Vách Đá Treo | 4–7 | T4 | Lính Gác Đá, Golem Đá | |
| 13 | **Lôi Vân Thôn** | — | T5 Lôi Vân | — | |
| 14 | Đỉnh Mây Trắng | 1–3 | T5 | Sói Núi, Hổ Lôi | |
| 15 | Đền Sấm | 4–7 | T5 | Lính Gác Mây, Golem Sét | |
| 16 | **Ngã Ba Ngũ Thôn** (trạm nối 5 làng) | 8 | T7 Chung | — | nơi 5 làng gặp nhau, chợ nhỏ |
| 17 | Đồng Cỏ Hoang | 8–9 | T6 Rừng | 3 quái | |
| 18 | Rừng Tre Tối | 8–9 | T6 | 3 quái | |
| 19 | Đầm Lầy Độc | 10–11 | T6 | 3 quái | |
| 20 | Thung Lũng Xương | 10–11 | T8 Phế Tích | 3 quái | |
| 21 | Phế Tích Cổ Thành | 12–13 | T8 | 3 quái | |
| 22 | Hang Pha Lê | 12–13 | T8 | 3 quái | |
| 23 | Biên Ải Phía Bắc | 14–15 | T8 | 3 quái | |
| 24 | Đỉnh Thiên Thư | 14–15 | T7 | 3 quái + boss | vùng cuối ra mắt |
| 25 | **Chợ Ngũ Thôn** | — | T7 | — | thương nhân, ký gửi |
| 26 | **Đấu Trường** (Hội Võ Ngũ Thôn) | — | T7 | — | PvP |
| 27 | **Sảnh Gia Tộc** | — | T7 | — | bang |
| 28 | Phó bản: Hang Ổ Sơn Tặc | 8+ | T8 | phó bản | |
| 29 | Phó bản: Mê Cung Thiên Thư | 12+ | T8 | phó bản | |
| 30 | Khu Luyện Tập (mộc nhân) | 1+ | T1 | mộc nhân | thay "đánh 5 mộc nhân" |

**Ảnh map (~500):** 8 bộ tile × ~40 tile = 320 · nền 4 lớp: 8 bộ × 4 = 32 · vật thể (nhà, cây, đá, cổng…) ~120 · 5 concept + vài ảnh riêng mỗi làng ~30.

---

## 3. Quái — 45 con

| Nhóm | Quái | Số |
|---|---|---:|
| Tùng Hoả + Khu Rừng | Sói Rừng (có), Lợn Rừng, Nhện Độc, Khỉ Rừng | 4 |
| Phong Sa | Bọ Cạp Cát, Rắn Lục, Lính Gác Cát, Golem Cát | 4 |
| Thuỷ Liên | Cua Đá, Cá Mập Đầm, Thuỷ Xà, Lính Gác Sương | 4 |
| Thạch Lĩnh | Dê Núi, Nhện Đá, Lính Gác Đá, Golem Đá | 4 |
| Lôi Vân | Sói Núi, Hổ Lôi, Lính Gác Mây, Golem Sét | 4 |
| Vùng chung cấp 8–15 (8 map × 3) | thú hoang (Gấu Đen, Chồn Lửa, Ếch Độc, Dơi Hang…), người (Sơn Tặc, Cung Thủ Lang Thang, Kiếm Khách Áo Đen…), quái phế tích (Bộ Xương Khô, Tượng Đá Sống, Hồn Pha Lê…) | 24 |
| Mộc nhân luyện tập | Mộc Nhân | 1 |
| **Tổng** | | **45** |

20 con đầu **đúng như brief 03 đợt 4** (đã có prompt). 25 con vùng chung cần brief mới. Mỗi con 5 tệp (1 master + 4 dải) → **~225 ảnh**.

## 4. NPC — 35

| Nhóm | NPC | Số |
|---|---|---:|
| Mỗi làng (× 5) | Trưởng Làng · Thầy Huấn Luyện (bán đồ cơ bản) · Thợ Rèn · Y Sĩ · Người Giao Việc · Lính Gác Cổng | 30 |
| Chung | Thương Nhân Chợ · Quản Lý Đấu Trường · Người Dẫn Phó Bản · Quản Lý Gia Tộc · Lão Tiều Phu (Khu Rừng) | 5 |

Mỗi NPC: master + chân dung → **~70 ảnh**. Tùng Hoả: 7 NPC đã có brief (đổi thiết kế theo §2.2 kế hoạch asset).

## 5. Boss — 20

| Nhóm | Boss | Số |
|---|---|---:|
| Boss làng (1 mỗi làng) | Nhân Gia Mặt Nạ (Tùng Hoả, 2 pha) · Kiếm Khách Phong (Phong Sa) · Thất Đao Thuỷ Liên · Golem Thạch Vương (Thạch Lĩnh) · Song Đao Lôi (Lôi Vân) | 5 |
| Boss tân thủ (1 mỗi làng) | Học Viên Đào Tẩu + 4 con tương tự mỗi làng | 5 |
| Boss vùng chung | Vua Sơn Tặc, Mẹ Nhện Khổng Lồ, Thủ Lĩnh Bộ Xương, Hồn Thiên Thư… (1 cho mỗi 2 map + 2 phó bản) | 8 |
| Boss sự kiện | Boss Hội Võ, Boss Bảy Cuộn Thiên Thư | 2 |

~6 tệp mỗi boss → **~120 ảnh**. Lịch boss dùng `boss.yaml` + `lichboss.go` có sẵn.

## 6. Vật phẩm

| Nhóm | Số | Ghi chú |
|---|---:|---|
| Trang bị: 5 làng × 5 ô (áo, quần, găng, giày, phù hiệu) × **6 cấp** (cấp 1, 4, 8, 10, 12, 14) | 150 icon | cần KH8 chốt 6 cấp. Ô thứ 5 = **phù hiệu** (thay ra-đa) |
| Ngoại hình theo bậc (đồ mặc hiện lên người): 5 làng × 3 bậc (Học Đồ, Trung Nhẫn, Tinh Nhuệ) × 5 dải | 75 dải | cần máy chủ gửi ngoại hình theo làng + bậc (`hinhdang.go`) |
| Cải trang | 30 (icon + 5 dải) | nguồn thu chính kiểu Ngọc Rồng; ra mắt tối thiểu 10, còn lại cập nhật |
| Thuốc, nguyên liệu nâng cấp, đá ép, đồ nhiệm vụ, đồ sự kiện, Bảy Cuộn Thiên Thư | ~120 icon | |

## 7. Kỹ năng và hiệu ứng

20 chiêu (4 × 5 làng) **giữ như KH8 đã chốt**, icon đã có đủ. Đổi tên các chiêu dịch từ nguyên tác (Hào Hoả Cầu → Liệt Diệm Châu, Y Liệu → Hồi Xuân Thuật…); 4 làng còn lại rà tên khi viết brief. Hiệu ứng: mỗi chiêu 1–3 dải + hiệu ứng chung (trúng đòn, chết, hồi sinh, lên cấp, boss xuất hiện) → **~40 dải**.

## 8. Nhiệm vụ chính — viết lại 36 mốc

36 mốc của thiết kế cũ **chép cốt truyện Naruto** (Madara, Kaguya…) → **phải viết lại toàn bộ** thành truyện riêng: *Bảy Cuộn Thiên Thư bị đánh cắp khỏi Đỉnh Thiên Thư; năm làng vốn thù nhau phải hợp sức truy tìm; kẻ đứng sau là Nhân Gia Mặt Nạ — một cựu trưởng lão Tùng Hoả.* Ra mắt cần **mốc 1–24** (tới cấp 15). Đây là việc viết lời thoại, không tốn ảnh.

## 9. Giao diện (~100 ảnh)

HUD, hộp thoại, nút (đợt 4) + các bảng: túi đồ, cửa hàng, nâng cấp, nhiệm vụ, gia tộc, xếp hạng, bạn bè, thư, đấu trường, bản đồ thế giới, chọn làng 5 ô, đăng nhập, cài đặt.

---

## 10. Tổng ảnh — khớp mức đã duyệt

| Hạng mục | Ảnh |
|---|---:|
| Map | ~500 |
| Quái | ~225 |
| NPC | ~70 |
| Boss | ~120 |
| Trang bị (150 icon + 75 dải) | ~225 |
| Cải trang | ~180 |
| Vật phẩm khác | ~120 |
| Hiệu ứng | ~40 |
| Giao diện | ~100 |
| **Tổng** | **~1.580** |

## 11. Thứ tự làm (mỗi giai đoạn chơi được trọn, rồi mới sang giai đoạn sau)

| Giai đoạn | Nội dung | Ảnh | Việc máy chủ phải có |
|---|---|---:|---|
| **GĐ1 — Tùng Hoả trọn** | map 1–3, 30 · 4 quái · 7 NPC · 2 boss · trang bị Tùng Hoả cấp 1–8 · giao diện chính | ~250 (gồm 92 ảnh P1 đã lên kế hoạch) | mở map 6, nhiều NPC (KH9), quái thứ hai, bộ đóng gói hiệu ứng, lên cấp |
| **GĐ2 — 4 làng còn lại** | map 4–15 · 16 quái · 24 NPC · 8 boss · trang bị 4 làng · ngoại hình theo làng | ~550 | ngoại hình theo làng, chọn làng 5 ô |
| **GĐ3 — Vùng chung cấp 8–15** | map 16–24 · 24 quái · 8 boss · trang bị cấp 10–14 | ~450 | map chung, phó bản |
| **GĐ4 — Tính năng xã hội + kiếm tiền** | chợ, đấu trường, gia tộc, phó bản · cải trang · giao diện các bảng | ~330 | ký gửi, PvP, gia tộc, cửa hàng cải trang |

Mỗi giai đoạn theo đúng nhịp: **mẫu → lắp thử + chụp game → duyệt → làm loạt**, và **một Codex khác soát** từng lô.

---

## 12. Việc máy chủ phải làm theo (không phải ảnh)

1. `banDo.go`: 5 map → 30 map (bảng điểm đi, va chạm từng map).
2. `quai.yaml`: 1 → 45 quái; `boss.yaml`: 3 → 20 boss.
3. NPC nhiều con (KH9): hiện máy chủ chỉ nhận 1 NPC.
4. KH8: chốt 6 cấp trang bị + ô phù hiệu; `vat-pham.yaml` 5 → ~300 mẫu.
5. Lên cấp theo thang 21 bậc (hiện **chưa có lên cấp**, theo kiểm 04/10).
6. Đổi mọi tên hiển thị có nguồn gốc Naruto: `lang.yaml`, `npc.go` (Iruka), `chieu.yaml`, tên map trong `banDo.go`, `vat-pham.yaml` ("Áo ninja Làng Lá"…).

*Tài liệu này là đề xuất của điều phối dựa trên mức 1.580 ảnh đã duyệt; tên quái, NPC, boss vùng chung có thể đổi khi viết brief, miễn giữ số lượng.*
