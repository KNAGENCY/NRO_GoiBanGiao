# Ngũ Hành Nhẫn Giả · Bàn giao Đợt 2

Tạo ảnh bằng ImageGen và xử lý raster theo [brief Đợt 2](../plans/2026-12-19-ngu-hanh-dot2.md). Mẫu gỗ, đồng và nhân vật lấy từ bộ Đợt 1 đã duyệt. Codex thực hiện là `gpt-6.2-sol`.

| Ảnh | Cỡ · khung | Lượt làm lại | Kiểm trực quan và máy |
|---|---|---:|---|
| `ui_nut_nhan_3manh_x4.png` | 120 × 96 · 1 atlas, 3 mảnh | 0 | Bóng dồn lên mép trên, mặt tối hơn mẫu thường, alpha khớp mẫu. Ghép 120, 160, 231 và 296 px không hở. |
| `ui_hud_o_kynang_x4.png` | 112 × 112 · 1 | 0 | Ô kỹ năng thường, lòng đục tối ở đúng vùng đặt icon. |
| `ui_hud_o_kynang_chon_x4.png` | 112 × 112 · 1 | 0 | Nẹp vàng rõ ở cỡ nhỏ, alpha và lòng giữ cùng hình học ô thường. |
| `ui_menu_o_x4.png` | 230 × 230 · 1 | 0 | Lòng giấy kem đủ rộng để client đặt chữ, phần nẹp gỗ đồng từ mẫu. |
| `ui_menu_o_chon_x4.png` | 230 × 230 · 1 | 0 | Nẹp và giấy sáng hơn, silhouette khớp ô thường. |
| `ui_hud_nut_chat_x4.png` | 124 × 124 · 1 | 1 | Nút tròn có bóng trên, biểu tượng thoại kem rõ. Chỉnh đường kính 120 → 118 px theo brief 08 §6.9. |
| `ui_hud_nut_chat_nhan_x4.png` | 124 × 124 · 1 | 1 | Lòng cam nâu sẫm, bóng lõm, alpha và bong bóng thoại khớp nút thường. Chỉnh đường kính cùng cặp. |
| `player_hit_death_getup_3f_chroma.png` | 2172 × 724 · 3 | 3 | Dọn alpha cực thấp sau đổi cỡ, rút nhẹ đuôi khăn khung tiếp đất để khe giữa khăn và tay thông với nền, rồi căn lại đế giày trước theo lượt soát độc lập. Ba lượt xử lý cùng nguồn sinh. Mốc tóc–cằm 269 px. Từ cằm tới đáy lần lượt 384, 382, 335 px. |
| `player_la_portrait_chroma.png` | 1254 × 1254 · 1 | 0 | Chân dung đầu và vai quay phải, giữ hình thẻ gỗ, cổ áo và tông màu. |
| `ui_icon_app_x4.png` | 512 × 512 · 1 | 0 | Dùng đúng phù hiệu đã duyệt, nhìn rõ ở 48 px. Chiều cao phù hiệu 328 px trong vùng an toàn, alpha 255 theo brief. |
| `vp_phitieu_luyentap_x4.png` | 64 × 64 · 1 | 0 | Lưỡi lá liễu, chuôi quấn vải và tua đỏ đọc được ở cỡ 32 px. |
| [`xem-truoc.png`](../docs/my-thuat/anh-nguon/dot2/xem-truoc.png) | 1488 × 980 · 1 | 2 | Cập nhật sau khi sửa đuôi khăn, rồi sau lượt sửa mốc chân và nút chat. Đủ 11 ảnh trên hai nền, dải động tác tách ba khung để xem và nút được ghép liền. |

## Kiểm và giới hạn

- Tài sản được duyệt riêng ở dạng PNG RGBA. Hai tên có hậu tố `_chroma` chứa alpha thật như bộ mẫu Đợt 1. Màu khóa mặc định chỉ dùng trên ảnh thô hoặc bản kiểm tạm.
- Tập kiểm `tools/ui-dot4/test_lap_ba_mau_ui.py`, `tools/artqa/test_artqa.py`, `tools/artqa/test_chroma_nhan_vat.py` và `tools/artqa/test_ghep_khung.py` đạt 84 ca và 23 ca con. Đã phục hồi lỗi môi trường thiếu SciPy bằng môi trường Python riêng trong thư mục tạm.
- `KIEM-TRA-ANH.py` trên 9 ảnh tĩnh với phần bảng cỡ ứng với Đợt 2 trả 0 lỗi. Cảnh báo nhẹ cho PNG nút nhấn 2.067 byte và phi tiêu 2.789 byte. Hai tệp đúng cỡ, nhìn rõ ở mức sử dụng. `kiem-dai-nhan-vat.py` và `artqa review` trên hai bản kiểm nền màu khóa đều đạt 2/2 sau lần sửa dải cuối. `artqa gate` trả `allowed: true`, `issues: []` cho bằng chứng tạm này.
- Nút ghép bốn độ rộng ở mỗi mức x2/x3/x4. Alpha và vùng đục liền pixel qua cả hai mối nối. Vùng bán trong ở x2/x3 có sai khác RGB tối đa 1 mức do làm tròn, ở x4 sai khác 0.
- Mẫu đã duyệt trong repo đủ để làm các ảnh, không cần lấy ảnh cũ đã bị Git bỏ qua. Chưa xác nhận cách client thật vẽ bằng Unity vì checkout này thiếu dự án `D:\NRO_Project`.
- Cỡ và nguồn đã ghi trong brief. Các quyết định tạo hình còn lại là độ sáng trạng thái UI, kiểu ánh sáng nền icon app và vị trí phù hiệu trong vùng an toàn.

## Soát độc lập và xử lý sau soát

- Một Codex độc lập đã mở và đối chiếu 11 ảnh. Tên, canvas, alpha, nhận diện, icon ở cỡ sử dụng, khe đuôi khăn và bốn độ rộng nút đều đạt. Báo cáo bắt được lỗi chân ở khung 3. Chỉ đầu ngón tay xuống `y=723`, đế giày trước dừng ở `y=720`.
- Đã căn lại vùng giày dưới ống quần của khung 3. Phép đo lại tách đế khỏi vùng tay. Có 23 pixel đế giày trước với alpha ≥128 ở `y=723`, đầu ngón tay vẫn nguyên. Đã chạy lại hai cổng dải và bản xem.
- Đã dùng đường kính 118 px cho cả hai nút chat, cùng bbox alpha `(3, 3, 121, 121)`. Icon app giữ thẻ gỗ đã duyệt nguyên tỷ lệ. Chiều rộng phần nhìn thấy khoảng 55% canvas, nhỏ hơn mốc khoảng 62%, để không vượt vùng an toàn theo chiều cao. Ảnh đọc được ở 48 px trong lượt soát.

## Prompt ImageGen đã chạy

Trúng đòn, gồng, tiếp đất

> Draw one landscape 2D action sprite sheet with exactly three separated full-body poses in a single horizontal row. Match the attached approved original hero very closely: same swept black-charcoal spikes, same large brown eyes and warm tan skin, rust red cloth on forehead with small hexagonal wooden badge depicting a three-needle pine above a flame, brown crossed-wrap martial tunic with ochre edge, dark navy sleeves and trousers, saturated burnt-orange sash and ankle wraps and closed navy cloth boots. Hand-painted stylized cel-shading and clean dark outlines. All three poses three-quarter facing RIGHT, same constant head scale, all feet fully shown. LEFT pose: standing and lightly recoiling backward, one forearm in a loose guard near the face, other arm back, both feet grounded, eyes shut briefly. MIDDLE pose: brave standing braced defense in a grounded wide stance, both forearms tightly crossed as an X in front of chest with fists clenched, eyes open, head straight. RIGHT pose: controlled low landing, front boot flat, rear knee bent but not touching, left fingertips reaching to the floor, opposite arm extended in balance, chin well above the ground, torso up. Visible limbs in correct anatomical shape. Keep generous gaps so no figure overlaps another or the horizontal thirds. All three poses aligned to the same invisible sole baseline, leave margins, no floor line. Single perfectly flat bright magenta RGB(246,4,242) matte; no gradients, no effects, no shadows, no marks, no text, scenery, weapons or extra objects. Never show a prone or falling pose.

Chân dung

> Make one square head-and-shoulders bust portrait for the dialog avatar of this exact original character in my attached approved game sprite. Same head shape, oversized expressive warm-brown eyes with same pupils, swept charcoal-black hair silhouette, same warm tan skin, rust-red cloth and bronze-orange hexagonal wooden badge with three pine needles over a flame, brown crossover martial collar with ochre piping and navy sleeves. Head in three-quarter view looking to the RIGHT, calm steady expression with closed mouth. Hand painted cel-shaded fantasy game sprite with fine cloth grain, clean dark linework, controlled warm left key light, consistent shadow shapes. Character from top of hair to upper chest only, no arms or hands, crop within full square shoulders at bottom edge, do not crop hair sides or tips; ample clear margin above head, centered visual weight. Flat uniform vivid RGB(246,4,242) magenta key all around the silhouette. No names, text, labels, banners, scenery, white checker, logo except small existing wooden crest, frame, halo, blur, earrings or props.

Phi tiêu luyện tập

> Draw a single original fictional 2D inventory icon: a practice dart for a hand-painted wuxia fantasy game. One distinctive gently curved willow-leaf-shaped steel tip, with a silver gray central ridge, dark slate shadow and warm glint in simple cel shaded planes. Very short narrow handle wrapped in brown canvas, ending in ONE short vermilion cloth tassel tied to the pommel. The dart is tilted diagonally southwest to northeast, point upper right and clearly visible frayed red tassel lower left. Full object with margins, centered, fills about 85% of square, broad enough to read at 32px, solid dark brown outline, rich warm cel painting matching an antique wooden game UI. No loop or ring at either end, no circular hardware or logo, no inscription, no additional weapons, no human, no frame, no backdrop, no special effects, no floor or cast shadow. Single fully flat vivid magenta matte RGB(246,4,242) around the object with crisp edges. One object only.
