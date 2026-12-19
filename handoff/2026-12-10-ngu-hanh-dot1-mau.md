# Ngũ Hành Nhẫn Giả — mẫu Đợt 1, 19/12/2026

## Bản sửa theo góp ý

Mỗi ảnh dưới đây được sửa một lượt. Cả năm đạt ở lượt đó, không cần thử lại.

| Ảnh | Thay đổi và kết quả kiểm |
|---|---|
| `tile_dat_van_1_x4.png` | Vẽ lại sỏi, vết nứt, mảng đất sáng tối. Cỡ 96 × 96. Độ lệch chuẩn độ sáng tăng 3,41 → 10,47, độ sáng trung bình 74,03 → 74,04. Hai cặp mép khớp từng pixel. Soi bản ghép 3 × 3 ở cỡ gốc và phóng đôi, không thấy đường nối. |
| `ui_hud_khung_trai_x4.png` | Thêm vân gỗ, viền đồng và ô chân dung tối, thêm rãnh tối có bóng và viền cho thanh trên. Vị trí, alpha, rãnh dưới và vùng ngoài hai ô sửa khớp ảnh trước. Cỡ 620 × 164. |
| `ui_khung_popup_9o_x4.png` | Ghép nguồn cũ thấy góc không nối với mép. Dựng một khung liền với lòng kem `#FFE5C7` rồi cắt lại 8 ô 40 × 40 theo thứ tự client. Phần mềm điền ô giữa. Cả 4 đường ghép ở 3 kích thước khớp từng pixel tại x4. |
| `ui_nut_thuong_3manh_x4.png` | Ghép nguồn cũ thấy hai khe xuyên alpha. Đắp liền hai đầu theo dải màu giữa và giữ nút ở hàng y30–65. Cắt đúng 3 mảnh 40 × 96. Ghép 4 độ rộng không hở. |
| [`xem-truoc.png`](../docs/my-thuat/anh-nguon/dot1-mau/xem-truoc.png) | Cỡ 1600 × 1526. Mỗi nền hiển thị tile 3 × 3, popup đủ khung và nút liền mảnh. Đối chiếu từng pixel các vùng xem với PNG nguồn đã ghép. |

- Vẽ lại đất và chất liệu HUD bằng ImageGen, sau đó căn vị trí và alpha đúng mẫu. Soi các PNG đã sửa trên hai nền, không thấy hoa văn xoáy lá hay chi tiết nguyên tác.
- Kiểm thử UI có sẵn `36 passed`. Bước chuẩn bị trả `UI-DOT4-STAGED count=15`. Ba thử nghiệm cố tình làm sai mép tile, đường ghép popup và tâm nút đều bị chặn.
- Bản x2/x3 từ công cụ hiện tại ghép thành khung liền và còn vệt kem mảnh ở lòng popup do thu phóng cả dải. Bản xem x4 không có vệt này. Chưa xác nhận trong Unity vì bản repo thiếu dự án client.

## Lần giao ban đầu

Đợt 1 tiếp tục sau khi nhận được bộ ảnh nguồn riêng tư. Tên game dùng theo đề bài ngày 19/12. Codex chạy `gpt-6.2-sol`, tạo ảnh bằng công cụ ImageGen tích hợp.

| Ảnh | Cỡ và số khung | Số lần làm lại | Kết quả |
|---|---|---:|---|
| [`phu_hieu_tung_hoa.png`](../docs/my-thuat/anh-nguon/dot1-mau/phu_hieu_tung_hoa.png) | 512 × 512 RGBA, 1 khung | 1 | Lần đầu ra ba cụm lá, mỗi cụm có nhiều lá kim. Lần hai đúng ba lá tách bạch phía trên ngọn lửa trên thẻ gỗ lục giác. Nét tối, vân gỗ và màu cam ấm theo §3. Soi trên hai nền, không thấy xoáy lá, chữ hoặc chi tiết nguyên tác. |
| [`xem-truoc.png`](../docs/my-thuat/anh-nguon/dot1-mau/xem-truoc.png) | 1600 × 1328 RGB, 1 khung | 0 | Đủ 8 ảnh mẫu trên nền tối và nền sáng. Ô đất lặp 3 × 2 để thấy đường nối. |
| [`player_idle_3f_chroma.png`](../docs/my-thuat/anh-nguon/dot1-mau/player_idle_3f_chroma.png) | 2172 × 724 RGBA, 3 khung | 1 | Sửa viền ám màu và bịt hình ngón chân còn lộ sau tô màu. Mở cả 3 khung kiểm phù hiệu, vải trán và áo chéo. Dáng và vùng có alpha khớp từng pixel với nguồn đã tách nền. |
| [`player_cast_3f_chroma.png`](../docs/my-thuat/anh-nguon/dot1-mau/player_cast_3f_chroma.png) | 2172 × 724 RGBA, 3 khung | 1 | Tô lại vùng ngực để hết đường khoá kéo và mép túi cũ, giữ bàn tay và dáng kết ấn. Mở cả 3 khung kiểm phù hiệu. Dáng và vùng có alpha khớp từng pixel với nguồn đã tách nền. |
| [`player_run_5f_chroma.png`](../docs/my-thuat/anh-nguon/dot1-mau/player_run_5f_chroma.png) | 3620 × 724 RGBA, 5 ô 724 × 724 | 1 | Vẽ lại hai tư thế đổi chân vì lần đầu lặp tay gần/tay xa. Giữ ba ô đầu đạt, ghép hai ô sửa, cân lại màu tóc và vải. 5/5 khung khác nhau, quay phải, chân chạm đáy, 0 chroma. Đầu 269 px theo mốc tóc–cằm, lệch −0,74% so với idle mẫu 271 px. |
| [`tile_dat_van_1_x4.png`](../docs/my-thuat/anh-nguon/dot1-mau/tile_dat_van_1_x4.png) | 96 × 96 RGBA, 1 khung | 0 | Alpha 255 trong toàn bộ ô đất theo brief 05 §6.1. Cân sáng lệch −0,25% so với tile gốc, hai cặp mép khớp từng pixel. Mở bản ghép 3 × 3 thấy mạch đá đọc được và nối hai bên, không có chữ hay hình nguyên tác. |
| [`ui_hud_khung_trai_x4.png`](../docs/my-thuat/anh-nguon/dot1-mau/ui_hud_khung_trai_x4.png) | 620 × 164 RGBA, 1 khung | 1 | Thay hình xoáy giữa khung bằng nẹp thẳng và làm lại để khử 98 pixel ám caro sát viền. Giữ alpha đúng từng pixel, bảng tên và rãnh thanh giữ cỡ và vị trí cũ. Soi vùng sửa ở độ phóng lớn, không còn xoáy. |
| [`ui_khung_popup_9o_x4.png`](../docs/my-thuat/anh-nguon/dot1-mau/ui_khung_popup_9o_x4.png) | 40 × 320 RGBA, 8 ô dọc 40 × 40 | 0 | Giữ nẹp trơn, chỉnh màu đồng theo HUD và khử ám caro. Kiểm 8 ô, thứ tự và alpha như cũ. Không có hoa văn xoáy hay chữ. |
| [`ui_nut_thuong_3manh_x4.png`](../docs/my-thuat/anh-nguon/dot1-mau/ui_nut_thuong_3manh_x4.png) | 120 × 96 RGBA, 3 mảnh ngang 40 × 96 | 0 | Giữ mặt nút trơn, chỉnh màu nẹp theo HUD và khử ám caro. Kiểm đủ 3 mảnh, alpha khớp nguồn, không có hoa văn xoáy hay chữ. |

## Kiểm ảnh

- Phù hiệu là ảnh thiết kế nên lấy cỡ vuông 512 px. Ảnh sinh 1254 × 1254 được tách nền bằng `artqa.extract_alpha`, căn lại trên canvas và thu LANCZOS. Lần đầu đo sau khi thu còn 108 pixel nền tím tại mép. Đã khử ám tím ở vùng viền và đo lại.
- Kết quả cổng ảnh. `PASS: 512×512 RGBA, 1 khung, 122719 px alpha=0, 0 px tím có alpha, 31445 màu ở vùng đục.` Ba phép thử làm sai cỡ, làm nền đục và cài một điểm tím có alpha đều bị kiểm tra chặn.
- Hai dải sửa dùng đúng nguồn 3 khung. Đã nhận lại nguồn riêng tư sau lần thiếu đầu tiên. Ngoài thẻ gỗ và màu khăn trán, mình đổi áo túi khoá kéo thành áo chéo và bịt mũi giày để bỏ bộ trang phục gợi nguyên tác theo §2.2. Mặt, dáng và vị trí từng khung giữ theo nguồn. Kiểm 6/6 vùng có alpha khớp nguồn đã tách nền, vùng ký hiệu mất toàn bộ mực sáng cũ và còn 0 pixel chroma nhìn thấy.
- Kiểm cả bộ đạt 8/8 kích thước, kiểu PNG RGBA, alpha và 0 pixel chroma nhìn thấy. Ba dải tên `_chroma` theo tên trong đề và xuất alpha để duyệt. Tile là bề mặt đất lấp đủ ô, đúng yêu cầu alpha 255 của brief riêng. Bản xem trước RGB được mở để soi cả hai nền.
- `tools/ui-dot4/lap_ba_mau_ui.py stage` với bảng mã băm của các PNG mới trong chế độ thử đã trả `UI-DOT4-STAGED count=15`. Bộ kiểm thử quy trình UI đạt `36 passed`. Repo thiếu dự án Unity, nên chưa lắp và chưa có ảnh HUD sau đăng nhập của Đợt 1.
- `safe-anything` không có trong PATH. Dùng `git diff --stat origin/ngu-hanh-nhan-gia..HEAD` và kiểm tên đường dẫn. Phần đưa lên nhánh gồm PNG mẫu trong `dot1-mau/` và nhật ký Markdown.
- Không tìm thấy tệp skill `karpathy-guidelines` trong các vị trí skill sẵn có. Đã áp dụng phần hướng dẫn được ghi trong mục Cập nhật 19/12 của đề bài, gồm nêu giả định về cỡ phù hiệu và giới hạn sửa trong phần cần bàn giao.

## Prompt đã chạy với ImageGen

Lần đầu

> Use case: logo-brand. Create one original village badge for a hand-painted 2D East-Asian ninja–wuxia fantasy RPG. Center one compact front-facing hexagonal dark reddish-brown wooden tablet with a clean near-black contour, softly beveled amber-orange rim, and unmistakable inlaid gold-orange symbol: an angular three-needle pine sprig above one small stylized three-point flame, with clear negative space between pine and fire. No circles, curves that coil, lettering, numbers, watermark, strings, extra objects or floating particles. Fine hand-painted cel-shaded wood texture and warm highlights from upper left, shapes readable even when reduced to 20 pixels. Full badge contained, ample even padding, square composition on a single flat RGB(246,4,242) magenta key background, no cast shadow outside the badge.

Lần làm lại

> Use case: logo-brand. Draw one original Tùng Hoả village badge from an original East-Asian fantasy ninja-wuxia game. Center a front-facing compact HEXAGONAL dark chestnut WOOD tablet with clean dark outline and subtle hand-painted orange bevel. Insignia: exactly THREE broad separate golden tapered pine needles, all meeting at one junction on a short vertical stem, like a three-pronged pine sprig viewed flat from the front. Count visible needles: one left, one upright, one right. The pine sprig has no side branches and no clusters, just three blades. Separately directly below the sprig, one small and simple warm orange flame with one main point and two short side points. Keep visible dark wood between sprig and flame. Generously spaced, recognizable when the whole icon is 20 px wide. Rich cel-shaded wood texture, top-left light, no typography, spirals, circle outlines, cast shadow, secondary icons or extraneous marks. Square canvas, single flat RGB(246,4,242) magenta key background with enough margin.

Dải chạy, lần đầu

> Asset: one game sprite sheet containing EXACTLY FIVE full-body frames of the same original young wuxia runner from the attached cleaned idle reference. Preserve his distinctive black swept spiky hair silhouette, large head, warm tan skin and facial features, rust-orange forehead cloth and small hexagonal wooden orange pine-and-flame crest, warm BROWN canvas crossover martial tunic with angled ochre binding, navy sleeves/trousers and closed navy fabric boots, burnt-orange belt and leg wraps. Hand-painted cel shade, confident dark outlines; warm soft light from upper left. Create a 3 COLUMN x 2 ROW invisible grid, equally sized cells, no dividers, no labels, no text. Positions: top-left right-foot leading long landing stride with left arm counter forward; top-middle right-foot under body in compressed recoil and left lower leg folded behind; top-right upright passing position, right foot on ground and left knee bent forward; bottom-left left-foot leading long landing stride with right arm counter forward; bottom-middle left-foot under body in compressed recoil and right lower leg folded behind; bottom-right EMPTY flat background. All five face to the right three-quarter side view, heads at precisely the same scale as each other, total standing-height look with torso tilted less than 10 degrees; ankles articulate, opposite arms pump naturally, feet touch a common imaginary baseline per row. Empty space around each silhouette, no overlap or cropping even for the long stride; no motion blur, no trails, no shadows, no extra items. Flat single-color magenta key background RGB(246,4,242), no variation; output full landscape canvas.

Dải chạy, vẽ lại hai tư thế đổi chân

> Draw exactly TWO original 2D runner game sprites side by side on a plain perfectly uniform bright magenta key background RGB(246,4,242). Use the attached clean idle sprite as an exact character reference: same dominant large face facing right, same charcoal-black spiky hair (neutral tones, no purple), rust-orange cloth forehead ribbon and gold pine-over-flame badge on hexagonal wood, ochre-edged brown wrap tunic, persimmon sash and ankle wraps, bulky navy trousers, CLOSED navy cloth boots and navy fingerless gloves. Hand-painted cel-shaded outlines and fabric detail. Near arm means the arm attached to the shoulder at the LEFT of his torso in the picture, nearest the viewer. In BOTH frames the near arm must swing strongly RIGHT/forward in front of the torso, clearly crossing the chest and partly covering the chest seam, with fist to the right; far arm swings to the LEFT behind the body or only partly visible. On the LEFT: heel-strike wide running stride, NEAR leg points LEFT behind the body, FAR leg reaches RIGHT forward, knees opened; show separated silhouettes and opposite-side limb contrast. On the RIGHT: compressed recoil with FAR boot flat on the floor under his weight, NEAR knee has moved forward of the rear boot with the near heel folded back and lifted off the ground; fists continuing same diagonal swing. Keep both torsos upright, face to the right, strict consistency in head size and costume. Two separated uncut full body frames, no duplicate pose, no scenery, no text, no speed streaks, no outlines around the cells; empty margins on each side and between both sprites.

Tile đất

> Asset: a single square ground texture tile for a hand-painted original East-Asian side-scrolling RPG, tile view straight on, no perspective. Use the attached plain soil tile solely as the target value and base brown hue. Fill the ENTIRE square edge-to-edge with warm medium-brown compact underground soil, subtle painted grain and sparse small rounded tan pebbles, with ONE narrow broken horizontal vein of slate-grey rock naturally running continuously from halfway up the left edge to halfway up the right edge. Make the rock vein irregular but readable at 96 and 24 pixels, medium muted values and just slightly lighter than the soil. Texture must be seamless across opposite edges, especially matching exact vertical position and thickness of the rock vein at both horizontal borders. Keep edges above and below in the same brown soil. Soft neutral lighting, no borders, lettering, marks, grid, outside background, characters, vignette, horizon, grass, bevel around the texture, or shadows extending outside the rock vein. Painterly 2D cel-shaded finish with restrained contrast for use under characters. Output a single seamless square texture, no additional panels.
