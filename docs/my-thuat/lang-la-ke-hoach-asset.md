# Kế hoạch asset "Làng Lá + Khu rừng" — giao Codex tạo ảnh

> Viết 08/12/2026 cho **chủ dự án** (không cần biết lập trình). Đây là **kế hoạch**, chưa tạo/sửa ảnh nào, chưa đụng Unity.
>
> **Nguồn đã đọc** (bản trên nhánh `dot-4-thi-cong`, chưa gộp `main` — đọc bằng `git show dot-4-thi-cong:<đường>`):
> `docs/my-thuat/dot-4-ke-hoach-tong-the/` (README §3.0–3.1, `_KHUON-DOT-4.md`, 00..09 brief + JSON, `manifest-dot-4.json`, `PROMPT-CHO-AGENT.md`) · `docs/my-thuat/kich-thuoc-anh.json` (907 tên, 216 tên mới của bước 0) · `tools/ui-dot4/lap_ba_mau_ui.py` · `docs/my-thuat/dot-4-ke-hoach-tong-the/xu_ly_ui_dot4.py` · `BAT-DAU-TU-DAY.md` · quy tắc giao Codex `~/.claude/skills/duan/references/to-chuc.md` + `quy-chuan-tao-anh.md`.
> Mọi con số dưới đây đếm bằng máy từ `manifest-dot-4.json` (lọc `uu_tien = P1`, bỏ `trang_thai = da_co`).

---

## 0. Đọc trong 2 phút

- **Cần làm 86 ảnh** cho Làng Lá + Khu rừng (đã bỏ chân dung trùng theo chốt D1) **+ 6 ảnh phát sinh vì bản quyền** = **≈ 92 ảnh** (3 ảnh HUD đã vẽ xong → **còn 89 phải vẽ**), chia **9 đợt**, ước **~40 lượt Codex**, **~10–12 ngày làm việc** (chưa tính thời gian chủ dự án duyệt và phần code lắp).
- **Vấn đề lớn nhất không phải kỹ thuật mà là bản quyền:** **cả 97/97 prompt P1** đang có chữ "Naruto"; ảnh nhân vật **đang chạy trong game** đeo băng trán **có ký hiệu xoáy lá của Làng Lá nguyên tác**; NPC đang chạy là **Iruka** (đúng tên, sẹo mũi, tóc đuôi ngựa của nhân vật gốc); kế hoạch còn có Hokage Đệ Tam, ông Tazuna, núi khắc mặt Hokage, băng trán Làng Sương Mù + khăn quấn mặt kiểu Zabuza, băng trán bị gạch kiểu ninja đào tẩu, tên chiêu Hào Hoả Cầu / Y Liệu… → **phải xử lý ở Đợt 0 trước khi vẽ bất cứ thứ gì**, vì ảnh tham chiếu đang chứa ký hiệu nguyên tác thì ảnh mới sẽ chép theo.
- **Bộ mẫu đầu** để duyệt: 3 ảnh HUD (**đã vẽ và lắp thử** trên nhánh `dot-4-thi-cong`, còn thiếu ảnh chụp HUD sau đăng nhập) + **1 phù hiệu làng mới** + **1 dải nhân vật chạy 5 khung** + **1 tile đất**.
- Repo GitHub đang **công khai** → tên tệp và tài liệu cũng lộ ra ngoài; nên đổi luôn tên tệp nội bộ cho ảnh chưa vẽ (§2.4).

---

## 1. Danh sách asset theo nhóm (P1 Làng Lá + Khu rừng)

### 1.1 Bảng tổng

| # | Nhóm | Số ảnh | Đã có sẵn dùng lại | Ghi chú |
|---|---|---:|---|---|
| 1 | Map / tileset (Làng Lá 6 + Khu rừng 28) | **34** (+1 concept rừng, không lắp) | 51 ảnh map 1 | rừng lắp sau khi máy chủ mở map 6 (C8) |
| 2 | Nhân vật người chơi + hoạt ảnh | **2** (+2 sửa phù hiệu, do bản quyền) | idle 3f, cast 3f | thước chuẩn của cả bộ |
| 3 | NPC | **7** (+2 thiết kế lại Iruka) | — | lắp sau KH9 (máy chủ mới nhận 1 NPC) |
| 4 | Quái (Lợn Rừng, Nhện Độc, Khỉ Rừng) | **15** | Sói Rừng 5 file | pipeline quái thứ hai chưa có |
| 5 | Boss | **7** | — | 3 ảnh đầu là thí nghiệm bắt buộc |
| 6 | Item / trang bị | **1** (icon phi tiêu luyện tập) | 4 icon `vp_` + 1 `vk_` | |
| 7 | Icon: kỹ năng · app | **1** (icon app) | 4 icon chiêu Lá | icon chiêu: ảnh sạch, chỉ đổi **tên chiêu** |
| 8 | HUD / giao diện | **10** (3 đã có mẫu) | 63 UI cũ | không cần code, thấy 100 % thời gian |
| 9 | Hiệu ứng | **8** | `hu_anthan` | lắp chờ bộ đóng gói EffectData (C6) |
| 10 | Chân dung | **1** (người chơi Lá) | Iruka (phải làm lại) | NPC + boss: P2 theo 09 |
| | **Tổng** | **86** + 6 phát sinh = **92** | | |

Phát sinh vì bản quyền (không có trong manifest): **phù hiệu làng mới** (1, ảnh thiết kế, không lắp) · **sửa phù hiệu trên `player_idle_3f` + `player_cast_3f`** (2) · **thiết kế lại NPC Iruka**: master + chân dung (2) · **concept Khu rừng** (1, manifest để P2 nhưng phải vẽ trước bộ map rừng).

**Quy ước chung cho mọi nhóm:**
- **Hai kiểu tệp** (`_KHUON-DOT-4.md` §A): *tĩnh alpha* = PNG RGBA nền trong thật (icon, UI, tile, vật thể map); *dải chroma* = PNG nền tím phẳng **RGB(246,4,242)**, n ô bằng nhau xếp ngang, số ô ghi trong tên `_<n>f` (mọi thứ chuyển động + master + chân dung).
- **Cỡ ghi là cỡ x4** (mức nét nhất). Client có 4 mức `x1..x4`; x1 = ¼ cỡ x4.
- **Nơi lưu ảnh nguồn:** `D:\NRO_GoiBanGiao\docs\my-thuat\anh-nguon\dot-4\<hạng mục>\` (ngoài git — phải tự sao lưu).
- **Bảng cỡ:** mọi ảnh *tĩnh* dưới đây **đã có tên đúng cỡ** trong `kich-thuoc-anh.json` (đã kiểm từng tên). Ảnh *dải chroma* không nằm trong bảng cỡ — chúng được kiểm bằng `kiem-dai-nhan-vat.py` + `artqa review` (đúng thiết kế, không phải thiếu).

### 1.2 Map / tileset — 34 ảnh (+1 concept)

| Phần | Tên tệp (tên mới đề xuất ở §2.4) | Cỡ x4 | Kiểu | Lắp vào Unity |
|---|---|---|---|---|
| Làng Lá — nền vẽ lại | `nen_nuihokage_rong2_x4.png` → **đổi nội dung** (§2.2) | 2976×768 | PNG **đặc** (không alpha) | `res\x{1..4}\bg\b02` + `b12` (thay bản 1536 lặp 1,9 lần) |
| | `nen_lang_xa_rong2_x4.png` | 2976×576 | PNG đặc | `bg\b01` + `b11` |
| Làng Lá — 4 tile đất có vân | `tile_dat_van_1..4_x4.png` | 96×96 | alpha | `res\x{n}\t\1$<k>.png` (slot 60–68/83–88, khai sàn qua `tile_set_overlay`) bằng `tools\map-lang-la\lap-anh-dot-2.py` |
| Khu rừng — 4 lớp nền | `map_rung_nen_troi / _nui / _langxa / _gan_x4.png` | 2976×384 / ×768 / ×576 / ×288 | PNG đặc, đáy nhoà về màu nối | `bg\b1{0..3}` của map 6 |
| Khu rừng — 14 tile | `map_rung_tile_{co_mat, co_sang_da, da_sang_co, datlat, dat_1, dat_2, dat_giua, dat_day, vach_trai, vach_phai, chan_vach, ke_da, bac_thang, bac_thang_dinh}_x4.png` | 96×96 | alpha, lặp 4 phía | bộ tile map 6 (công cụ lắp map tham số hoá **chưa có**) |
| Khu rừng — 10 vật thể | `map_rung_cay_co_thu_1/2` 768×768 · `cay_nho` 384×384 · `bui_ram`, `goc_cay`, `tang_da` 288×192 · `cay_do` 576×192 · `cau_go` 480×192 · `bien_chi_duong` 192×288 · `bui_co` 192×96 (`_x4.png`) | bội 96 | alpha, chân chạm mép dưới | `res\x{n}\mapBackGround\<AnhID ≥ 500>.png` (bg-item, chỉ nối cuối bảng −31) |
| Concept rừng (không lắp) | `concept_khu_rung.png` | tự do (16:9) | — | chỉ làm "ảnh đích" để đo `do-map.py` |

Số khung: 1. Màu nối rừng lấy theo 05 §3.3 (đề xuất, chốt sau concept — D7).

### 1.3 Nhân vật người chơi — 2 ảnh (+2 sửa)

| Tên tệp | Ô × số khung | Cỡ cả dải | Trạng thái |
|---|---|---|---|
| `player_run_5f_chroma.png` | 724×724 × **5** | 3620×724 | vẽ lại (C1 đã chốt: 5 khung = cf 2→6) |
| `player_hit_death_getup_3f_chroma.png` | 724×724 × 3 (cả 3 **đứng**) | 2172×724 | vẽ lại |
| `player_idle_3f_chroma.png` | 724×724 × 3 | 2172×724 | **sửa phù hiệu băng trán** (giữ nguyên hình học từng pixel ngoài phù hiệu) |
| `player_cast_3f_chroma.png` | 724×724 × 3 | 2172×724 | **sửa phù hiệu** như trên |

Luật bắt buộc (7 luật 05/09): cùng cỡ đầu với `idle_0` (mặt 96–99 px, tóc→cằm 266–271 px trong ô 724), **lệch ≤ ±5 %** (closure đã chặn); chân chạm đáy ô; đứng thẳng; quay phải; không màu tím trong hình. Cao nhân vật trong game 246 px x4 ≈ 2,56 ô.
**Lắp:** `tools\artqa\task6b_closure.py` cắt 3 mảnh đầu/thân/chân → `sprites/<id>/x1..x4` (Small27041–27074) → `tools\nhan-vat\chep-sprite-client.py --that` → `D:\NRO_Project\Assets\Resources\res\x{n}\...`; đổi byte ⇒ reviewer độc lập **ký lại `asset-lock.json`**, tăng `vsData`.

### 1.4 NPC — 7 master (+2 Iruka)

| Tên trong manifest | Tên mới đề xuất | Ô / cỡ | Ghi chú |
|---|---|---|---|
| `master_hokage3_x4_chroma.png` | `master_truong_lang_x4_chroma.png` | 724×868, 1 khung | **đổi thiết kế** (§2.2) |
| `master_nguoi_giao_nv_x4_chroma.png` | giữ | 724×868 | bỏ băng trán ký hiệu Lá, đổi áo giáp |
| `master_thay_hocvien_x4_chroma.png` | giữ | 724×868 | như trên |
| `master_tho_ren_x4_chroma.png` | giữ | 724×868 | sạch |
| `master_y_ta_x4_chroma.png` | giữ | 724×868 | sạch (bỏ chữ "Hidden Leaf" trong prompt) |
| `master_linh_gac_x4_chroma.png` | giữ | 724×868 | bỏ băng gạc ngang mũi + túi kunai |
| `master_ong_tazuna_x4_chroma.png` | `master_lao_tieu_phu_x4_chroma.png` | 724×868 | **đổi nhân vật** (§2.2) |
| *(mới)* `master_iruka_x4_chroma.png` → `master_thay_huan_luyen_x4_chroma.png` | | 1254×1254, 1 khung (giữ đúng cỡ bản đang chạy) | **thiết kế lại NPC đang chạy** |
| *(mới)* `iruka_portrait_chroma.png` → `thay_huan_luyen_portrait_chroma.png` | | 1254×1254 → máy nhồi 200×200 | |

Cùng cỡ đầu người chơi; ô 724×868 (đội nón) **chưa ai chạy thử qua pipeline** (C9). **Lắp:** pipeline NPC qua `component_placement` **chưa có** + máy chủ mới nhận 1 NPC (KH9) → vẽ trước, lắp sau. 7 dòng `cd_*_x4.png` 200×200 của 02 **bỏ khỏi P1** (D1: chân dung vẽ theo 09, ở P2).

### 1.5 Quái — 15 ảnh (3 con × 5 tệp)

Mỗi con (`lon_rung`, `nhen_doc`, `khi_rung`):

| Tệp | Ô × khung | Cỡ |
|---|---|---|
| `master_<con>_x4_chroma.png` (không lắp, mẫu thiết kế) | 1254×1254 × 1 | 1254×1254 |
| `<con>_idle_2f_chroma.png` | 724×724 × 2 | 1448×724 |
| `<con>_run_4f_chroma.png` | 724×724 × 4 | 2896×724 |
| `<con>_pounce_2f_chroma.png` | 724×724 × 2 | 1448×724 |
| `<con>_hit_death_2f_chroma.png` | 724×724 × 2 | 1448×724 |

Thứ tự khung cố định (idle 2 · run 4 · pounce 2 · hit_death 2). **Lắp:** `assetpack` mob (`EffectData` 5 hành động) — pipeline nhận **con thứ hai** (một tỉ lệ chung, atlas nhiều hàng) **chưa có**; mob id phải ký trong `asset-lock`; map 6 chưa vào được. Không vi phạm bản quyền (thú rừng chung chung).

### 1.6 Boss — 7 dải

| Boss | Tệp | Ô × khung | Cỡ |
|---|---|---|---|
| Kẻ Lạ Mặt (pha 1, **chỉ đổi đầu** trên thân học viên) | `boss_la_ke_la_mat_idle_3f_chroma.png` | 724 × 3 | 2172×724 |
| Mặt Nạ Vỡ (pha 2, người lớn) | `boss_la_mat_na_vo_{idle_3f, run_4f, melee_4f, cast_3f, hit_death_getup_3f}_chroma.png` | **880**×880 × 3/4/4/3/3 | 2640/3520/3520/2640/2640 × 880 |
| Học Viên Đào Tẩu (chỉ đổi đầu) | `boss_smu_hoc_vien_dao_tau_idle_3f_chroma.png` | 724 × 3 | 2172×724 |

⚠️ **Lệch phát hiện khi đối chiếu:** người chơi đã chốt **chạy 5 khung** (cf 2→6, vòng `gameTick % 5 + 2`) nhưng boss pha 2 vẫn ghi `run_4f` "cf 3–6" → một cf sẽ phải dùng lại khung. **Đề nghị đổi thành `boss_la_mat_na_vo_run_5f_chroma.png` 4400×880** cho đồng bộ (cần chủ dự án gật, §8 câu 5).
3 chân dung boss của 04 **bỏ khỏi P1** (D1 + C7: thoại boss là bong bóng, không có avatar). **Lắp:** part id ≥ 2192 (nới `PHASE_ONE_ADDITIONS`), `sinh-lai-sprite` cho nhân vật thứ hai **chưa có**; **3 dải idle là thí nghiệm bắt buộc** trước khi vẽ 4 dải còn lại.

### 1.7 Item / trang bị — 1 ảnh

`vp_kunai_luyentap_x4.png` → đề xuất `vp_phitieu_luyentap_x4.png` · **64×64** x4 (vẽ 1024×1024 rồi máy thu) · alpha · 1 khung · **Lắp:** `SmallImage` → `Small<id>` id mới nối từ **27083** sau khi dọn hai sprite lạ `Small27083/27084` trong client (việc bước 0 còn treo) · server mẫu id 4 trong `server/kho-noi-dung/vat-pham.yaml`. Đổi thiết kế: §2.2.

### 1.8 Icon — kỹ năng + app

| Tệp | Cỡ | Kiểu | Lắp |
|---|---|---|---|
| `skill_icons_leaf_4_chroma.png` (đã có, **không vẽ lại**) | 1983×793, 4 ô | dải | Small27079–27082 — ảnh sạch (cú đá, cầu lửa, bàn tay sáng, người ngồi thiền), chỉ đổi **tên chiêu** trong `chieu.yaml` |
| `ui_icon_app_x4.png` | 512×512 (vẽ 1024) | PNG **đục** (alpha = 255 toàn bộ) | Unity Player Settings → icon; thay `D:\NRO_Project\Assets\Resources\appicon.png` (đang là rồng Dragon Ball) |

Icon app vẽ **theo phù hiệu mới** (§2.3), **không** theo `TOT-naruto-logo.png` (lá + xoáy ốc = phái sinh ký hiệu Làng Lá nguyên tác).

### 1.9 HUD / giao diện — 10 ảnh (vẽ **đúng cỡ**, thay thẳng file client)

| Tệp | Cỡ x4 | Thay file client (`res\x2,x3,x4\mainimage\`) | Trạng thái |
|---|---|---|---|
| `ui_hud_khung_trai_x4.png` | 620×164 | `myTexture2dpanel.png` | **đã vẽ + lắp thử**, thiếu chụp HUD sau login |
| `ui_khung_popup_9o_x4.png` | 40×320 | `myTexture2dimgPopup.png` | **đã vẽ + lắp thử, PASS Game View** |
| `ui_nut_thuong_3manh_x4.png` | 120×96 | `btn0left/mid/right.png` (cắt 3 mảnh) | **đã vẽ + lắp thử, PASS Game View** |
| `ui_nut_nhan_3manh_x4.png` | 120×96 | `btn1left/mid/right.png` | cần vẽ |
| `ui_hud_o_kynang_x4.png` / `_chon_x4.png` | 112×112 | `myTexture2dskill.png` / `skill2.png` | cần vẽ |
| `ui_menu_o_x4.png` / `_chon_x4.png` | 230×230 | `myTexture2dbtMenu1.png` / `btMenu2.png` | cần vẽ |
| `ui_hud_nut_chat_x4.png` / `_nhan_x4.png` | 124×124 | `myTexture2dchat.png` / `chat2.png` | cần vẽ |

Kiểu: tĩnh alpha · 1 khung · client dùng **x2–x4** (không x1) · lắp bằng mẫu `tools\ui-dot4\lap_ba_mau_ui.py` (có backup + `rollback`, nhánh `dot-4-thi-cong`). Bảng chất liệu UI: gỗ sơn mài `#3A2418–#5A3A22`, dây/viền cam `#E8722A–#F2A445`, giấy `#F1E2C0`, nét `#1B1410`. ⚠️ Khung HUD mẫu có **một hoa văn xoáy nhỏ ở giữa** (prompt cho phép "leaf-swirl emblem") → khi duyệt, đổi thành phù hiệu mới hoặc hoa văn trơn (§8 câu 7).

### 1.10 Hiệu ứng — 8 dải

| Tệp (tên mới đề xuất) | Ô × khung | Cỡ | Neo / lặp |
|---|---|---|---|
| `hu_la_cuoclienhoan_6f_chroma.png` (giữ) | 384 × 6 | 2304×384 | trên mục tiêu, 1 lần |
| `hu_la_haohoacau_bay_3f` → `hu_la_lietdiem_bay_3f_chroma.png` | 192 × 3 | 576×192 | đạn bay, lặp |
| `hu_la_haohoacau_no_6f` → `hu_la_lietdiem_no_6f_chroma.png` | 384 × 6 | 2304×384 | 1 lần |
| `hu_la_ylieu_8f` → `hu_la_hoixuan_8f_chroma.png` | 384 × 8 | 3072×384 | lặp (khung cuối nối khung đầu) |
| `hu_la_tuchakra_8f_chroma.png` (giữ — đã chốt giữ chữ "chakra") | 384 × 8 | 3072×384 | lặp |
| `hu_trungdon_5f_chroma.png` | 192 × 5 | 960×192 | 1 lần |
| `hu_chet_vongsang_8f_chroma.png` | 384 × 8 | 3072×384 | lặp |
| `hu_hoisinh_6f_chroma.png` | 384 × 6 | 2304×384 | 1 lần |

Mảng màu đặc, **không quầng mờ** (soft alpha > 15 % = FAIL), mỗi ô chia hết cho 4, ≤ 1020 px. **Lắp:** `res\x{n}\effectdata\<id>\{data,img.png}` — bộ đóng gói EffectData cho `hu_` **chưa có**, effect_id chưa chốt (C6).

### 1.11 Chân dung — 1 ảnh

`nguoi_choi_la_portrait_chroma.png` · 1 ô 1254×1254 (máy nhồi về mã `cd_nguoi_choi_la_x4.png` **200×200** — đã có trong bảng cỡ) · đầu + vai, 3/4 quay phải, **cùng khuôn mặt** dải idle (sau khi sửa phù hiệu) · lắp vào ô avatar HUD (sửa `_single_frame_spec` để nhận tên mới). Dòng `player_la_portrait_chroma.png` của 01 là **trùng** → bỏ (D1).

---

## 2. BẢN QUYỀN — phải xử lý trước khi vẽ

**Vì sao:** game thương mại không được dùng nhân vật, tên riêng, ký hiệu, trang phục đặc trưng hay tên chiêu của Naruto (Masashi Kishimoto / Shueisha / Studio Pierrot). Một prompt viết "Naruto ninja aesthetic" + ảnh tham chiếu có ký hiệu Làng Lá sẽ khiến máy vẽ **sao chép gần đúng** — đúng thứ có thể bị gỡ khỏi Google Play hoặc bị kiện. Ý tưởng chung (ninja, làng ẩn, ngũ hành, lửa/nước/sét, phi tiêu, cuộn giấy, kết ấn) thì **ai cũng dùng được**; thứ cấm là **cách thể hiện riêng** của tác phẩm.

### 2.1 Kết quả rà (đếm bằng máy trên 97 prompt P1 + nội dung ảnh đang chạy)

| Chỗ dính | Ở đâu | Mức |
|---|---|---|
| Chữ **"Naruto"** trong khoá phong cách ("Naruto ninja aesthetic", "Naruto-style MMO") | **97/97** prompt P1 · 503 lần trong 06 · tài liệu, `CLAUDE.md`, khoá client `naruto-hp-*.png`, `naruto/ui/*` | 🔴 |
| "like classic **Dragon Ball** 2D sprites" | mọi prompt nhân vật/NPC/boss | 🟠 (tên thương hiệu khác trong prompt) |
| **Băng trán có ký hiệu xoáy lá** (Konoha) | **ảnh đang chạy**: `player_idle_3f`, `player_cast_3f` (thước chuẩn!), Iruka · prompt: "Hidden Leaf" 22 ảnh, "leaf spiral emblem" 15 ảnh, "forehead protector/headband" 32 ảnh | 🔴 |
| **Iruka** — tên + sẹo ngang mũi + tóc đuôi ngựa + áo chunin | NPC **đang chạy** (master + chân dung), máy chủ (`npc.go`), menu `ui_menu_o` | 🔴 |
| **Hokage Đệ Tam** — nón Hokage trắng-đỏ, tẩu thuốc, râu dê | `master_hokage3`, `cd_hokage3`, 09 `hokage3_portrait` | 🔴 |
| **Núi khắc mặt các đời thủ lĩnh** (núi Hokage) | `nen_nuihokage_rong2` (và bản 1536 đang chạy ở `bg\b02/b12`) | 🔴 |
| **Ông Tazuna** — tên + nón rơm, kính tròn, bình rượu, khăn cổ | `master_ong_tazuna`, `cd_ong_tazuna` | 🔴 |
| **Băng trán Làng Sương Mù** (4 vạch sóng) + **khăn quấn nửa mặt** kiểu Zabuza | boss `hoc_vien_dao_tau` (+ ảnh `XAU-boss-zabuza.png`, tên `boss_zabuza_x4.png` trong bảng cỡ) | 🔴 |
| **Băng trán bị gạch ngang** (dấu ninja đào tẩu) + mặt nạ sứ trắng "like an **ANBU** mask" | boss `mat_na_vo`, `ke_la_mat` | 🔴 |
| Áo giáp **chunin** xanh rêu nhiều túi + ống chân quấn băng + dép hở ngón (bộ đồng phục đặc trưng) | người chơi, 5 NPC, boss | 🟠 (từng món chung chung, **cả bộ** thì nhận ra ngay) |
| Tên chiêu dịch thẳng từ nguyên tác: **Hào Hoả Cầu** (Gōkakyū), **Y Liệu** (Iryō ninjutsu), "Tụ Chakra" | `chieu.yaml`, tên tệp `hu_la_haohoacau_*`, `hu_la_ylieu_*` | 🟠 |
| **Kunai có vòng ở chuôi** đúng kiểu nguyên tác | `vp_kunai_luyentap`, `vk_kunai_*` lô 343 | 🟡 (vật thật, nhưng kiểu dáng nên khác) |
| Cấu trúc **5 làng ẩn = Lá/Cát/Sương Mù/Đá/Mây + danh hiệu Kage** (Kazekage, Mizukage…) | toàn bộ thế giới game, bảng cỡ (`npc_cat_kazekage`…), 04/09 | 🟠 (bản dịch nguyên văn 5 làng + 5 Kage) |
| Ảnh tham chiếu mang IP: `TOT-naruto-logo.png` (lá + xoáy), `XAU-boss-zabuza.png`, `master_iruka`, `iruka_portrait` | gắn kèm cho icon app, nền map, NPC | 🔴 (máy vẽ sẽ chép theo) |
| P2 sau này: Kakashi, Chú bán mì (Teuchi), `vp_mi_ramen`, `vp_thu_hokage`, `tp_anbu_*`, `ui_bac_anbu/kage` | 09, bảng cỡ | 🔴 (chưa vẽ, đổi tên ngay để khỏi vẽ nhầm) |

`chakra` là khái niệm có thật (yoga), rủi ro thấp — **đã chốt 08/12: giữ chữ "chakra"** (thanh HUD, chiêu "Tụ Chakra").

### 2.2 Thiết kế thay thế (phong cách riêng: ninja + võ hiệp phương Đông)

| Thay cho | Đề xuất mới (tên hiển thị · mô tả cho prompt) |
|---|---|
| Băng trán ký hiệu xoáy lá | **Dải khăn trán vải đỏ-cam, giữa có thẻ gỗ khắc "phù hiệu Tùng Hoả"** (cành thông ba lá trên ngọn lửa, hình lục giác) — không kim loại, không xoáy ốc |
| Áo chunin xanh rêu | **Áo chẽn vải bố nâu-ô liu cài chéo kiểu võ phục**, đai lưng cam, xà cạp vải sậm, giày vải cột dây (thay dép hở ngón) |
| Iruka | **Thầy Huấn Luyện "Mộc Sư Phụ"** — tóc ngắn búi củ tỏi, ria mép mỏng, khăn vắt vai, cầm thước gỗ; không sẹo mũi |
| Hokage Đệ Tam | **Trưởng Làng "Lão Tùng"** — râu trắng dài tới ngực, mũ mão sơn mài đen viền cam (kiểu quan văn), gậy trúc đầu rồng, không tẩu |
| Núi khắc mặt Hokage | **Vách Linh Thú** — vách núi khắc **5 linh thú hộ làng** (hổ, hạc, rùa, cá chép, hươu) giữa thác nước nhỏ |
| Ông Tazuna | **Lão Tiều Phu** ở bìa rừng — áo tơi lá, rìu vác vai, giỏ củi; giữ vai "người dẫn vào Khu rừng" |
| Người giao NV / thầy học viện / lính gác | giữ vai, **bỏ băng trán ký hiệu**, mặc đồng phục mới ở trên; lính gác bỏ băng gạc ngang mũi, thay **mũ nan + giáo ngắn** |
| Kẻ Lạ Mặt (mặt nạ sứ ANBU) | **mặt nạ gỗ sơn mài đỏ đen hình mặt cáo nứt**, khăn trùm đầu xám |
| Mặt Nạ Vỡ (băng trán bị gạch, mặt nạ sứ vỡ) | giữ ý "mặt nạ vỡ" nhưng là **mảnh mặt nạ cáo gỗ** ở nửa mặt; **bỏ băng trán gạch**, thay **vòng xích sắt đứt ở cổ tay** làm dấu "kẻ phản làng"; áo choàng đen viền đỏ sẫm |
| Học Viên Đào Tẩu (băng trán Sương Mù + khăn kiểu Zabuza) | **khăn trán lam có thẻ "phù hiệu Thuỷ Liên"** (bông sen trên sóng tròn), **mạng che mặt bằng lưới đen** thay băng quấn; tóc xám lam buộc túm |
| Hào Hoả Cầu | **Liệt Diệm Châu** (cầu lửa xoáy) |
| Y Liệu | **Hồi Xuân Thuật** (lá xanh xoáy quanh người) |
| Cước Liên Hoàn | giữ (từ võ thuật chung "liên hoàn cước") |
| Kunai luyện tập | **Phi tiêu luyện tập** — lưỡi hình lá liễu, chuôi quấn vải, **tua rua đỏ thay vòng chuôi** |
| 5 Kage | **Chưởng Môn / Trưởng Lão** của từng làng |
| Tên 5 làng | giữ hệ ngũ hành, đổi tên — gợi ý: **Tùng Hoả** (Lá) · **Phong Sa** (Cát) · **Thuỷ Liên** (Sương Mù) · **Thạch Lĩnh** (Đá) · **Lôi Vân** (Mây) — chủ dự án chốt |

**Cách viết prompt mới:** thay khoá phong cách bằng
`"original East-Asian ninja–wuxia fantasy art style (our own IP), chibi 2.5-head proportions, hand-painted cel shading, clean dark outlines, rich shading (40+ colors), upright stance like classic side-view 2D RPG sprites"`.
**Không** liệt kê tên tác phẩm khác trong prompt (kể cả câu "không giống Naruto") — nhắc tên là "mồi" cho máy vẽ ra đúng thứ đó. Danh sách cấm để ở **cổng kiểm bản quyền** (§6) cho người soát, không để trong prompt.

### 2.3 Thương hiệu và tên game

Tên game và chữ **"Naruto"** đang nằm trong tài liệu (`CLAUDE.md`, `BAT-DAU-TU-DAY.md`, brief), tên khoá client (`naruto-hp-bg.png`, `naruto/ui/`), mô tả máy chủ ("5 mẫu vật phẩm Naruto")… **Cũng phải đổi** — người chơi không thấy tên khoá nội bộ, nhưng repo **đang công khai**. Chủ dự án chọn tên, ba gợi ý:

1. **Ngũ Hành Nhẫn Giả** — nói thẳng hệ 5 làng × 5 nguyên tố.
2. **Ẩn Thôn Kỳ Hiệp** — ninja (ẩn thôn) + võ hiệp (kỳ hiệp).
3. **Huyền Nhẫn Truyện** — ngắn, dễ nhớ, hợp icon/logo chữ.

Trước khi in lên logo: tra nhãn hiệu ở Cục Sở hữu trí tuệ (iplib.noip.gov.vn) và tên app trên Google Play. Logo/icon vẽ theo **phù hiệu mới** (§2.2), không dùng `TOT-naruto-logo.png`.

### 2.4 Đổi tên tệp nội bộ — làm ngay cho ảnh chưa vẽ

Ảnh chưa vẽ chưa bị review ghim `sha256` → đổi tên giờ là rẻ nhất. Bảng cỡ `kich-thuoc-anh.json` là **append-only**: **nối tên mới vào cuối**, tên cũ để nguyên (không dùng nữa). Tên dải chroma chỉ sửa trong manifest. Đề xuất: `nen_nuihokage_rong2` → `nen_vach_linhthu_rong_x4.png` · `master_hokage3` → `master_truong_lang` · `master_ong_tazuna` → `master_lao_tieu_phu` · `master_iruka` → `master_thay_huan_luyen` · `hu_la_haohoacau_*` → `hu_la_lietdiem_*` · `hu_la_ylieu` → `hu_la_hoixuan` · `vp_kunai_luyentap` → `vp_phitieu_luyentap`. Khoá client `naruto-*` và tên NPC/chiêu trong máy chủ là **việc code riêng** (không thuộc kế hoạch ảnh), nên làm cùng lúc đổi tên game.

---

## 3. Phong cách chung

| Mục | Chốt |
|---|---|
| Thể loại hình | **Vẽ tay cel-shading**, viền tối sạch, 40+ màu, **không** vector phẳng, **không** pixel art, không ảnh chụp |
| Tỉ lệ nhân vật | chibi **~2,5 đầu** (đầu 266–271 / cao 653 px trong ô 724); NPC người lớn **cùng cỡ đầu** người chơi; boss người lớn cao ~750 px trong ô 880; sói ≈ 1 ô 96 |
| Góc nhìn | nhân vật/NPC/quái/boss: **nghiêng 3/4, quay PHẢI** (client lật gương); map: **side-scroller ngang**, 4 lớp parallax; icon: 3/4 từ trên, sáng trái-trên |
| Độ phân giải | vẽ ở **x4** (tile 96 px = 24 px x1; người 246 px x4 ≈ 61 px x1); game hiển thị thường ở x2 → chi tiết dưới ~4 px x4 sẽ mất |
| Bảng màu Làng Lá (Tùng Hoả) | **cam-đỏ ấm trên navy sậm và xanh ô liu**; mái ngói đất nung cam, gỗ nâu, tường vôi kem, cỏ xanh tươi, trời xanh trong |
| Bảng màu Khu rừng | **lục ngọc sẫm + rêu, nâu vỏ cây ẩm, sương xanh lam ở xa**; không nhà |
| UI | gỗ sơn mài `#3A2418–#5A3A22`, dây/viền cam `#E8722A–#F2A445`, giấy `#F1E2C0`, nét `#1B1410` |
| Cấm màu | **tím hồng / magenta** trong hình (trùng nền chroma — máy xoá mất) |
| Khớp client hiện có | HUD cũ vẫn là đồ Ngọc Rồng (`HIEN-TRANG-hud-cu-x2.png`) → thay toàn bộ; map 1 đang chạy là chuẩn màu/ánh sáng cho Khu rừng |

**Ảnh tham chiếu nội bộ (5 tấm, đều đã có trên đĩa):**

1. `D:\NRO_GoiBanGiao\docs\my-thuat\dot-4-ke-hoach-tong-the\anh-tham-chieu\THUOC-NHAN-VAT.png` — thước cỡ đầu / đường chân (gắn mọi lần vẽ nhân vật, NPC, quái, boss). *(Sinh lại sau khi sửa phù hiệu.)*
2. `D:\NRO_GoiBanGiao\docs\my-thuat\anh-nguon\vertical-slice-v1\player_idle_3f_chroma.png` — chuẩn nét/màu/trang phục người chơi. **Chỉ dùng sau khi đã sửa phù hiệu ở Đợt 1.**
3. `D:\NRO_GoiBanGiao\docs\my-thuat\map-1-lang-la\concept-map1-langla.png` (+ `anh-tham-chieu\THUOC-TI-LE.png`) — chuẩn map.
4. `D:\NRO_GoiBanGiao\docs\my-thuat\anh-nguon\dot-4\08-giao-dien\ui_khung_popup_9o_x4.png` + `ui_nut_thuong_3manh_x4.png` — chất liệu UI đã PASS trong Game View.
5. `D:\NRO_GoiBanGiao\docs\my-thuat\dot-3-toan-bo\anh-tham-chieu\TOT-quai-soi-rung.png` — chuẩn quái.

**Gỡ khỏi danh sách tham chiếu:** `TOT-naruto-logo.png`, `XAU-boss-zabuza.png`, `master_iruka_x4_chroma.png`, `iruka_portrait_chroma.png` (mang IP, máy sẽ chép).

---

## 4. Thứ tự làm và chia đợt

Nguyên tắc (giữ từ README đợt 4): **mẫu → lắp thử + chụp game → chủ dự án duyệt trên ảnh chụp game → mới làm loạt**. Không bao giờ làm loạt trước khi mẫu được duyệt.

| Đợt | Làm gì | Số ảnh | Điều kiện vào | Xong thì thấy gì |
|---|---|---:|---|---|
| **0 — Dọn bản quyền** (không vẽ ảnh lắp) | (a) sửa khoá phong cách + mô tả trong 9 manifest/brief theo §2.2, gỡ tham chiếu IP, nối tên mới §2.4 vào bảng cỡ, sinh lại `manifest-dot-4.json`; (b) viết **một** công cụ chuẩn hoá ảnh (§5.3); (c) vẽ **phù hiệu Tùng Hoả** (1 ảnh thiết kế, không lắp) | 1 | chủ dự án chốt §8 câu 1–3 | không đổi gì trong game; prompt sạch, công cụ sẵn |
| **1 — BỘ MẪU DUYỆT** | 3 HUD (đã có — chỉ chụp HUD sau login) · sửa phù hiệu `player_idle_3f` + `player_cast_3f` · **`player_run_5f`** · **`tile_dat_van_1`** | 4 mới (+3 có) | Đợt 0 xong | nhân vật không còn ký hiệu nguyên tác, chạy không thấp đi; HUD mới; đất có vân |
| **2 — Giao diện + người chơi còn lại** | 7 UI · `player_hit_death_getup_3f` · chân dung người chơi · icon app · icon phi tiêu | 11 | bộ mẫu duyệt | hết dấu Ngọc Rồng ở mọi nút/menu; icon điện thoại mới; ô túi có icon |
| **3 — Map Làng Lá còn thiếu** | 2 nền rộng (Vách Linh Thú + làng xa) · 3 tile đất còn lại | 5 | tile mẫu duyệt | núi không lặp, không còn núi Hokage, đất hết phẳng |
| **4 — Boss Làng Lá** | **3 dải idle thí nghiệm** (Kẻ Lạ Mặt · Mặt Nạ Vỡ · Đào Tẩu) → duyệt → 4 dải còn lại của Mặt Nạ Vỡ | 7 | công cụ nhân vật thứ hai cho lắp thử (D8) | boss ra dáng boss, không giống người chơi/NPC |
| **5 — Hiệu ứng Lá** | 3 dải mẫu (`lietdiem_bay`, `lietdiem_no`, `trungdon`) → 5 còn lại | 8 | — (lắp chờ bộ đóng gói EffectData) | bấm chiêu thấy lửa/sáng/chớp |
| **6 — Khu rừng** | concept → 4 nền + 14 tile (lô A) → 10 vật thể (lô B) | 1 + 28 | concept duyệt + đo `do-map.py` | map rừng riêng (lắp khi máy chủ mở map 6) |
| **7 — Quái rừng** | 3 master → duyệt → 12 dải | 15 | Đợt 6 có concept để khớp màu | lợn/nhện/khỉ thay sói dùng chung |
| **8 — NPC Làng Lá** | Thầy Huấn Luyện (thay Iruka: master + chân dung) → 7 master | 9 | KH9 có spec mới lắp được | làng có người; NPC đang chạy hết là Iruka |

Đợt 4/5 và 6/7 **chạy song song được** (khác thư mục, khác công cụ). Đợt 8 xếp cuối vì phụ thuộc máy chủ nhiều nhất — nhưng **Thầy Huấn Luyện** (thay Iruka đang chạy) nên đẩy lên ngay sau Đợt 2 nếu chủ dự án muốn hết IP trong bản đang chơi sớm.

---

## 5. Cách giao Codex tạo ảnh

### 5.1 Tệp prompt — mỗi đợt một tệp trong `plans/`

Tên: `plans/2026-12-<ngày>-lang-la-dot-<N>-<tên>.md` (ví dụ `plans/2026-12-09-lang-la-dot-1-bo-mau.md`). Mỗi tệp theo khung `to-chuc.md`:

```text
# Bối cảnh (2–3 câu)  — đợt nào, vì sao, đã duyệt gì trước đó
# Skill phải dùng     — imagegen (Codex); ghi "không có skill X" nếu thiếu
# Đầu vào có thật     — đường dẫn tuyệt đối từng ảnh tham chiếu (§3) + dòng manifest (ten_file, kich_thuoc, so_khung, prompt_day_du)
# Việc cần làm        — danh sách ĐÚNG tên tệp, đúng thứ tự; số ảnh mẫu rồi DỪNG nếu là đợt có mẫu
# LƯU VÀO             — D:\NRO_GoiBanGiao\docs\my-thuat\anh-nguon\dot-4\<hạng mục>\
# Tệp được sửa        — chỉ thư mục LƯU VÀO (+ qa\ do lệnh kiểm sinh ra)
# Tệp không được đụng — D:\NRO_Project, asset-lock.json, kich-thuoc-anh.json, ảnh của đợt khác
# Thế nào là xong     — mọi lệnh kiểm §6 trả 0 lỗi; dán nguyên văn kết quả
# Lệnh kiểm           — (chép từ §6 cho đúng kiểu ảnh)
# Bàn giao            — handoff/<cùng-tên>.md: danh sách tệp + prompt đã dùng + số lần gen,
#                       bảng kết quả lệnh, "chỗ còn lệch", "thứ đã phải đoán" (phải rỗng)
```

### 5.2 Model và lệnh

| Việc | Ai | Lệnh |
|---|---|---|
| Tạo ảnh | Codex `gpt-6-luna` ("dùng công cụ tạo ảnh", skill `imagegen`) | `CX=/c/Users/Admin/.local/codex-app-bin/cx; $CX task --background --write --model gpt-6-luna --effort medium --prompt-file plans/<tệp>.md > handoff/<tệp>.log 2>&1 < /dev/null` |
| Hậu xử lý + chạy lệnh kiểm + lắp thử 1 máy | Codex `gpt-6.1-sol` medium | `$CX task --background --write --model gpt-6.1-sol --effort medium --prompt-file plans/<tệp>-hau-xu-ly.md` |
| Soát (người soát ≠ người tạo) | Codex `gpt-6-astra` high, **chỉ đọc** | `$CX task --model gpt-6-astra --effort high --prompt-file plans/<tệp>-soat.md` |
| Chụp game, duyệt cuối, ký `asset-lock` | Claude điều phối + reviewer độc lập | `tools\unity-mcp\unity_mcp.py`, `server\CHOI-THU.bat` |

Ảnh Codex sinh ra nằm ở `~/.codex/generated_images/<thread>/` → bước hậu xử lý chép về LƯU VÀO **đúng tên**. Không gọi `codex` trần (bin cũ 0.146). Đang chạy nhiều luồng thì không dùng `--resume-last`.

### 5.3 Xuất đúng cỡ, nền đúng — hậu xử lý

Máy tạo ảnh **không ra đúng cỡ** (chỉ có vài khổ cố định ~1024×1024, 1536×1024, 1024×1536) và **không cho nền trong thật** — bài học Task 2 UI: nó vẽ **ô caro giả** thay cho nền trong (`xu_ly_ui_dot4.py` phải viết riêng để gỡ, chỉ cho 3 ảnh). Vì thế:

1. **Mọi ảnh đều vẽ trên nền tím phẳng RGB(246,4,242)** (trừ nền map và icon app — vẽ đục). Không bao giờ xin "transparent background".
2. **Công cụ chuẩn hoá chung** (viết ở Đợt 0, Codex `sol`, có test; dùng lại `artqa.chroma_mask` + hằng ngưỡng sẵn có, không tự chế ngưỡng mới):
   - *tĩnh alpha*: tách nền tím → alpha → cắt sát → đặt vào canvas đúng tỉ lệ → thu về cỡ trong `kich-thuoc-anh.json` (LANCZOS, premultiply) → từ chối nếu còn viền tím.
   - *dải chroma*: vẽ **từng khung riêng** (dải 3620 px không vẽ một lần được) → đặt từng khung vào ô đúng cỡ, **căn chân chạm đáy**, **co theo cỡ đầu đo được so với idle** (giữ trong ±5 %), dán thành dải, ép nền viền về đúng RGB(246,4,242).
   - *nền map 2976 px*: vẽ ~3:1 hoặc hai nửa có phần chồng → ghép → kiểm **nối biên trái–phải** khi lặp → đáy nhoà về đúng màu nối. Đây là chỗ rủi ro nhất — làm concept/1 nền mẫu trước.
3. **4 mức zoom:**
   - tĩnh (tile, vật thể, icon): `python D:\NRO_GoiBanGiao\docs\my-thuat\TAO-4-MUC-ZOOM.py <nguồn> <xuất>` → x4/x3/x2/x1;
   - UI: chỉ **x2–x4** vào `mainimage`, cắt 3 mảnh nút, theo mẫu `tools\ui-dot4\lap_ba_mau_ui.py` (backup + rollback);
   - dải chroma: **không tự thu** — `task6b_closure.py` / `assetpack build` cắt mảnh và sinh x1–x4;
   - map Làng Lá: `tools\map-lang-la\lap-anh-dot-2.py` chép x1–x4; map rừng chờ công cụ tham số hoá.

---

## 6. Kiểm chất lượng — 4 cổng, trượt cổng nào dừng ở cổng đó

| Cổng | Ai | Kiểm gì | Lệnh / cách |
|---|---|---|---|
| **1. Máy** | Codex `sol` chạy, dán nguyên văn | tĩnh: tên, cỡ, alpha thật, không ảnh phẳng/trống, file nhẹ | `python D:\NRO_GoiBanGiao\docs\my-thuat\KIEM-TRA-ANH.py <thư-mục> nguon` → `TAO-4-MUC-ZOOM.py` → `KIEM-TRA-ANH.py <xuất>\x4 x4` |
| | | dải: tên `_nf`, cỡ chia hết, mỗi ô chia hết 4, viền tím, ô rỗng, chân chạm đáy, đảo tím | `python docs\my-thuat\dot-4-ke-hoach-tong-the\kiem-dai-nhan-vat.py` |
| | | dải: `raw_source_status = PASS` (viền ≥ 85 % tím, lệch ≤ 12), `issues = []`, soft alpha ≤ 15 %, không 2 khung liền giống, loop không nhảy | `python -m tools.artqa.artqa review --art-root <dải> --review <review.json> --reviewer "<tên>"` rồi `artqa gate` |
| | | nhân vật/boss: **cùng cỡ đầu ±5 %**, 33/33 cf, `so-mat = 1` | closure C1 + `python tools\nhan-vat\ghep-khung.py --out kq.png --kiem "dau-than=-9,0;than-chan=-11,-2;so-mat=1;chan=-11,-10"` (cả x1 và `--zoom 4`) |
| | | map: cỡ từng pixel, đáy nền, chân chạm mép, 4 tile đất chênh sáng < 8 % | `tools\map-lang-la\kiem-anh-dot-2.py`, `do-map.py <ảnh>` (7 chỉ số so concept) |
| | | **bản quyền (mới)**: prompt và tên tệp không chứa từ trong danh sách cấm §2.1 | một test nhỏ quét `manifest-dot-4.json` + `plans/*.md` (viết ở Đợt 0) |
| **2. Soát độc lập** | Codex `astra` (≠ người tạo) | so từng ảnh với tham chiếu (cùng nét, cùng cỡ đầu, đúng màu làng); **nhìn tìm ký hiệu/trang phục/nhân vật giống nguyên tác**; mặc định "chưa đạt" | đọc ảnh + `qa\contact-sheets`, `qa\previews\*.gif` |
| **3. Trong game** | Claude điều phối | lắp thử một máy, **chụp Game View**: đúng cỡ so người chơi? bay/lún? hai mặt? viền hồng? | `server\CHOI-THU.bat` + `python tools\unity-mcp\unity_mcp.py` (Play/đăng nhập/chụp) |
| **4. Duyệt** | chủ dự án | duyệt **trên ảnh chụp game**, không trên ảnh nguồn | một câu "duyệt" hoặc danh sách sửa |

Ba điều không được bỏ: không làm loạt trước khi mẫu được duyệt; không tin "QA sạch" nếu không có kết quả lệnh (lô 343 từng tự nhận sạch khi 62 ảnh sai cỡ); không tự sửa chữ ký `asset-lock.json`.

---

## 7. Ước tính thời gian và số lượt Codex

Giả định: mỗi ảnh tĩnh cần **2–3 lần sinh**, mỗi khung của dải **3–5 lần** (khó giữ cỡ đầu); một lượt Codex tạo ảnh xử lý 5–15 ảnh. Thời gian là **giờ máy + điều phối**, chưa tính chờ chủ dự án duyệt và phần code lắp (D8).

| Đợt | Ảnh | Lượt Codex (tạo · hậu xử lý · soát · sửa) | Tổng lượt | Thời gian |
|---|---:|---|---:|---|
| 0 Dọn bản quyền + công cụ | 1 | sửa manifest `sol` 1 · công cụ chuẩn hoá `sol` 1 · phù hiệu `luna` 1 · soát `astra` 2 | **5** | 1–1,5 ngày |
| 1 Bộ mẫu | 4 (+3 có) | 1 · 1 · 1 · 1 | **4** | 1–1,5 ngày |
| 2 UI + người chơi | 11 | 2 · 1 · 1 · 1 | **5** | 1–1,5 ngày |
| 3 Map Lá | 5 | 1 · 1 · 1 · 1 | **4** | 1 ngày |
| 4 Boss | 7 | 2 (mẫu, loạt) · 1 · 1 · 1 | **5** | 1,5–2 ngày |
| 5 Hiệu ứng | 8 | 2 · 1 · 1 · 0–1 | **4–5** | 1 ngày |
| 6 Khu rừng | 29 | 3 (concept, lô A, lô B) · 2 · 1 · 1 | **7** | 2 ngày |
| 7 Quái rừng | 15 | 2 · 1 · 1 · 1 | **5** | 1,5 ngày |
| 8 NPC | 9 | 2 · 1 · 1 · 0–1 | **4–5** | 1 ngày |
| **Tổng** | **89** (+3 HUD đã có = 92) | | **≈ 43–45** | **≈ 10–12 ngày** |

Song song Đợt 4∥5 và 6∥7 thì rút còn ~8 ngày lịch.

---

## 8. Đã chốt (chủ dự án trả lời 08/12/2026)

| # | Câu | Chốt |
|---|---|---|
| 1 | Tên game | **Ẩn Thôn Kỳ Hiệp** (còn phải tra nhãn hiệu trước khi in lên logo) |
| 2 | Phù hiệu + tên 5 làng | chủ dự án giao điều phối chốt: **Tùng Hoả** (thay Làng Lá, hệ Hoả) · **Phong Sa** (Cát, Phong) · **Thuỷ Liên** (Sương Mù, Thuỷ) · **Thạch Lĩnh** (Đá, Thổ) · **Lôi Vân** (Mây, Lôi). Phù hiệu Tùng Hoả như §2.2; 4 làng kia vẽ khi tới đợt của làng đó. Tên viết tắt trong tệp (`la`, `cat`, `smu`, `da`, `may`) **giữ nguyên** để không vỡ bảng cỡ và công cụ |
| 3 | Sửa phù hiệu trên dải đang chạy, ký lại `asset-lock` | **đồng ý** |
| 4 | Thay Iruka | **đồng ý, làm sớm** — ngay sau Đợt 2 (kế hoạch đề nghị) |
| 5 | Boss chạy 5 khung | **đồng ý** → `boss_la_mat_na_vo_run_5f_chroma.png` 4400×880 |
| 6 | Mặt nạ cáo gỗ sơn mài cho boss | **đồng ý** (thay chốt D2 cũ) |
| 7 | Hoa văn xoáy trên HUD mẫu | **đổi** sang phù hiệu Tùng Hoả |
| 8 | Đổi tên tệp nội bộ có tên nguyên tác | **đồng ý**, làm ở Đợt 0; khoá client `naruto-*` đổi cùng việc đổi tên game |
| 9–10 | "Chakra" | **giữ "chakra"** (trả lời số 10) |
| — | Treo từ đợt 4 (C7, C8, KH9, C6) | không đổi: vẽ trước, lắp sau |

## 9. So với game gốc — đúng là còn rất ít

**"Game gốc"** ở đây là bản Ngọc Rồng mà client Unity và máy chủ cũ đang dựa vào. Số của game gốc đếm bằng script ngày 08/12/2026 từ `3-CO-SO-DU-LIEU\z-moi-nhat.sql` và `1-MAY-CHU-GAME\data\`. Số của ta là **toàn bộ đợt 4** (P1 + P2 + P3 + ảnh đã có), không chỉ 92 ảnh P1.

| Hạng mục | Game gốc | Ta (cả đợt 4) | Ta / gốc |
|---|---|---|---:|
| Map | **183** map · 40 bộ tile (1.064 ảnh tile) · 456 mẫu vật thể nền | **6** map (Tùng Hoả, Khu rừng, 4 làng) · ~6 bộ tile · 221 ảnh map | 3 % |
| Quái | **117** mẫu | **20** con (sói + 3 rừng + 4 × 4 làng) | 17 % |
| NPC | **111** | **~20** | 18 % |
| Boss | **83** lớp boss trong code (115 mã boss) | **6** (Lá 2 pha, Đào Tẩu, 1/làng × 4) | 7 % |
| Vật phẩm | **1.771** mẫu, **1.430** icon riêng — trang bị 5 ô 200 · cải trang 444 · sách chiêu 154 · còn lại 973 | **~290** icon (168 đợt 4, trong đó 154 chờ KH8, + 120 đã có) | 20 % |
| Ngoại hình nhân vật | **2.189** mảnh ghép (đầu 1.005 · thân 596 · chân 588) + 485 ảnh đầu đại diện | **5 bộ** (1 học viên + 4 tân binh làng) + 2 kiểu đầu | ~1 % |
| Kỹ năng | **24** chiêu (3 hành tinh × 8) | **20** chiêu (4 × 5 làng), icon đủ | 83 % |
| Hiệu ứng | 166 ảnh hiệu ứng + 150 bộ dữ liệu hiệu ứng + 184 hiệu ứng map | **39** dải (233 khung) | ~10 % |
| Tổng ảnh nhỏ (icon + mảnh sprite) mỗi mức zoom | **~20.900** | ~650 ảnh nguồn | — |

**Vì sao ít:** đợt 4 được thiết kế là **"làm một làng chơi trọn rồi nhân lên"** (README đợt 4 §1), không phải toàn bộ game. Game gốc là kết quả nhiều năm cập nhật (riêng cải trang đã 444 món). Chỗ hụt lớn nhất là **map (3 %)**, **boss (7 %)** và **ngoại hình nhân vật (~1 %)**. Kỹ năng gần đủ vì ta chốt 4 chiêu/làng.

### 9.1 Đề xuất mức "đủ để ra mắt" (cấp 1 → ~50, 5 làng)

Mức này là **đề xuất của điều phối**, chưa chốt. Nó cần máy chủ chốt số cấp trang bị (KH8) và danh sách quái/NPC.

| Hạng mục | Mức ra mắt | Ảnh ước tính |
|---|---|---:|
| Map | **30** map: mỗi làng có làng + 4 vùng luyện (25), cộng 5 map chung (Khu rừng, chợ, đấu trường, 2 phó bản). Dùng lại **7 bộ tile** (5 làng + rừng + chung) | ~500 |
| Quái | **45** con (~9/làng), 5 tệp mỗi con | ~225 |
| NPC | **35**, master + chân dung | ~70 |
| Boss | **20** (4/làng), ~6 tệp mỗi boss | ~120 |
| Trang bị | 5 làng × 5 ô × 6 cấp = **150 icon**, cộng **ngoại hình theo bậc** hiện lên người: 5 làng × 3 bậc × 5 dải = 75 dải | ~225 |
| Cải trang | **30** món (icon + 5 dải). Đây là nguồn thu chính kiểu Ngọc Rồng, có thể làm ngay sau ra mắt | ~180 |
| Vật phẩm khác | thuốc, nguyên liệu, đồ nhiệm vụ, sự kiện | ~120 |
| Hiệu ứng chiêu | 20 chiêu × 1–3 dải | ~40 |
| Giao diện | đủ các bảng: túi, cửa hàng, nhiệm vụ, bang, xếp hạng… | ~100 |
| **Tổng** | | **~1.580** |

Trừ ~650 ảnh của đợt 4 (gồm ~250 đã có) thì **còn ~1.000 ảnh nữa**. Khi đã có khuôn và công cụ, nhịp ước ~15–20 ảnh/ngày, tức khoảng **2–3 tháng vẽ**. Đây là ước tính thô, chưa chạy thử.

**Lưu ý quan trọng:** nút thắt sẽ **không phải vẽ** mà là **lắp vào game**. Pipeline quái thứ hai, NPC, hiệu ứng và map tham số hoá đều chưa có (D8). Máy chủ cũng mới khai 5 map, 1 NPC, 1 quái. Vẽ 1.000 ảnh trước khi có đường lắp thì ảnh chỉ nằm trong thư mục.

**Đề nghị:** giữ nguyên thứ tự P1 ở §4 (Tùng Hoả + Khu rừng trước). Song song, điều phối viết **"Kế hoạch nội dung ra mắt"**: danh sách 30 map, 45 quái, 35 NPC, 20 boss và số cấp trang bị. Đây là việc của **máy chủ + thiết kế game**, phải có trước khi viết brief ảnh cho các đợt sau. Brief đợt 4 P2/P3 sẽ được nới theo danh sách đó.

*Kế hoạch này không tạo/sửa ảnh, không đụng Unity, không sửa brief/manifest của đợt 4 (việc đó là Đợt 0 sau khi chủ dự án chốt §8). Số đếm lấy từ `manifest-dot-4.json` nhánh `dot-4-thi-cong` ngày 08/12/2026.*
