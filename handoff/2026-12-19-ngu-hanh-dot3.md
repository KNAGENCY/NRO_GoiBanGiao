# Ngũ Hành Nhẫn Giả · Bàn giao Đợt 3

## Sửa vân đất sau góp ý ngày 19/12

Thay ba tile có cụm rễ, cụm đá và sọc lớn bằng cùng một chất đất nâu son. Tấm vân vẽ liền bằng ImageGen được cắt thành ba mẫu, pha vân từ tile 1 rồi nối vết nứt và chuyển sắc ở mép. Sỏi nhỏ rải lệch, còn các mảng sáng tối lẫn vào lòng đất. Hai nền đã duyệt giữ nguyên từng byte.

| Ảnh cập nhật | Cỡ | Số lần làm lại trong lượt sửa |
|---|---:|---:|
| `tile_dat_van_2_x4.png` | 96 × 96 RGBA | 3 |
| `tile_dat_van_3_x4.png` | 96 × 96 RGBA | 3 |
| `tile_dat_van_4_x4.png` | 96 × 96 RGBA | 3 |
| [`xem-truoc.png`](../docs/my-thuat/anh-nguon/dot3/xem-truoc.png) | 1280 × 720 RGB | Cập nhật theo lượt kiểm tile |

- Đã xem từng tile và cảnh thu 50% (640 × 360). Ở cỡ này đất nhìn liền, không thấy lưới ô. Cảnh ghép dùng tile 48 px, trộn ngẫu nhiên với seed `20261219`, có 25/30/27/30 ô theo thứ tự tile 1–4 và 52 ô lật ngang. Phần cảnh trên đất, từ hàng 0 đến 529, giữ nguyên từng pixel.
- Ba tile mới có alpha 255 toàn ảnh. Cả 32 mối ở x4 khớp từng pixel theo chiều gốc. Ở x2, sai lệch RGB trung bình lớn nhất của một mối theo chiều gốc là 3,40/255. Khi trộn ô lật, mối trên và dưới có thể lệch 10,52/255 do vân mép bất đối xứng của mẫu. Các sai lệch đó không tạo thành đường lưới nhìn thấy trong cảnh thu 50%. Phép kiểm mép bắt được cả khi cố tình đổi một điểm ảnh.
- `python3 -B tools/map-lang-la/do-map.py --khong-anh docs/my-thuat/anh-nguon/dot3/xem-truoc.png` đo **37,7% đất phẳng** (mục tiêu ≤40%) trên cảnh hoàn chỉnh. Bản ráp cùng vị trí chỉ dùng tile và hàng cỏ đo **79,5%**. Cảnh hoàn chỉnh thêm độ tối mượt theo độ sâu trên cả mảng đất, theo hướng xử lý của [công cụ đất sâu cũ](../tools/map-lang-la/lam-dat-sau-co-chieu-sau.py). Độ sáng chuyển liên tục từ mặt cỏ xuống sâu và hơi uốn theo chiều ngang. Khi lắp vào game, cần dựng lớp sáng tối tương đương rồi chụp và đo lại.
- Để dựng lại sáng tối trong bản xem, đặt `d = (y - 530) / 189` với tọa độ ảnh 1280 × 720. Nhân RGB của đất với `1 - 0.424 * clip(2 * (d - 0.5 + 0.11 * cos(x/154 + 1.65*d) + 0.05 * sin(x/67 + 2.8*d)), -1.13, 1.13)`, chặn RGB trong khoảng 0–255 rồi phủ hàng cỏ.

## Bản bàn giao trước lượt sửa đất

Năm ảnh mới và [cảnh ghép thử map 1](../docs/my-thuat/anh-nguon/dot3/xem-truoc.png) theo [brief](../plans/2026-12-19-ngu-hanh-dot3.md). Tạo bằng ImageGen, chỉnh cỡ, màu nối và mép bằng xử lý raster. Mỗi ảnh nguồn sinh một lượt. Số bên dưới tính số lần chỉnh lại sau ảnh xuất đầu tiên.

| Ảnh | Cỡ · khung | Lượt làm lại | Kết quả |
|---|---|---:|---|
| `nen_vach_linhthu_rong_x4.png` | 2976 × 768 RGB · 1 | 2 | Vách granite tự nhiên, thông, thác và sương. Không có mặt người, tượng hay khắc đá. Sửa chuyển mép, rồi căn lại vùng cuộn để cả x2 và x3 đều khớp. |
| `nen_lang_xa_rong2_x4.png` | 2976 × 576 RGB · 1 | 2 | Mái ngói, tháp gỗ và cây nối dày đến hàng đầu. Cắt sương thừa để bớt ép thấp công trình, rồi sửa vùng cuộn có sống mái gãy. |
| `tile_dat_van_2_x4.png` | 96 × 96 RGBA · 1 | 3 | Rễ gỗ rõ, chỉnh tương phản đất, làm mềm vùng giáp và cân lại chi tiết phía trong. |
| `tile_dat_van_3_x4.png` | 96 × 96 RGBA · 1 | 3 | Bốn viên cuội, chỉnh tương phản mặt đá, làm mềm vùng giáp và cân lại chi tiết phía trong. |
| `tile_dat_van_4_x4.png` | 96 × 96 RGBA · 1 | 3 | Vân đất nén ngang gãy tự nhiên, chỉnh tương phản, làm mềm vùng giáp và cân lại chi tiết phía trong. |
| `xem-truoc.png` | 1280 × 720 RGB · 1 | 3 | Cập nhật tương phản đất, tiếp theo đổi cách xếp và hạ lớp làng. Lượt sửa sau soát phối lại tile và cập nhật hai nền đã chỉnh điểm cuộn. |

## Kiểm đã chạy

- `python3 -B tools/map-lang-la/do-map.py --khong-anh docs/my-thuat/anh-nguon/dot3/xem-truoc.png` đo **đất phẳng 39,8%** trên bố cục thử, mục tiêu ≤40%. Bản ghép đầu trước khi tăng tương phản là 51,1%. Các số còn lại gồm 22,0% trời, 0% cột trời ở dải nhà, 0,1% ô trống ở dải giữa, khối núi cao 50,8% khung, đường ngang 6,0 và lặp nền 39,0. Công cụ có đường dẫn mẫu Windows, nên số đo tuyệt đối dùng trực tiếp từ ảnh trên máy này.
- Hai nền RGB đúng cỡ, hàng đáy đúng `(10, 86, 154)` từng pixel, hai cột mép khớp khi nối và hai nửa ảnh không trùng. Ở x2 mỗi nền rộng 1.488 px, bản xem dùng một cửa cắt 1.280 px duy nhất từ mỗi lớp. Các vùng mép đã được xem bằng ảnh ghép qua điểm cuộn.
- Ba tile mới và tile 1 đều có alpha 255. Kiểm 16 cặp có thứ tự, 32 mối ngang/dọc khớp từng pixel ở x4. Một điểm mép bị sửa sai một mức RGB đã bị phép kiểm bắt. Đã xem cả khối lặp 3×3 và khối ghép chéo 4×4. Độ sáng trung bình theo thứ tự 74,04 / 74,04 / 70,49 / 69,10, chênh tối đa 6,68% so với tile 1.
- Sau thu LANCZOS, sai khác mép trung bình lớn nhất của một cặp còn 3,41/255 ở x2 và 1,60/255 ở x3, so với 8,40 và 4,31 trước soát. `KIEM-TRA-ANH.py` trả 5 ảnh đạt khi dùng bảng cỡ riêng của lô và bản nền đục RGBA tạm để công cụ đọc.
- Bản xem ghép trên nền xanh nối, dùng nền mới, bốn tile nguyên tỉ lệ x2, một hàng cỏ và vật thể map cũ đã kiểm bằng mắt. Lớp làng có mặt nạ nhoà mềm riêng trong bố cục thử để thấy cả hai lớp. Chưa lắp Unity hoặc thay nền live.

## Sau lượt soát độc lập

- Codex soát đã xác nhận 38,8% trên bản đưa đi soát, cùng kích thước, màu đáy, không có khắc mặt người và 32 mối tile x4 khớp. Thấy sống mái gãy ở mối cuộn x2, điểm nặng nhất ở hàng 128 chênh 67,3/255. Vách có 4 hàng chênh trên 20/255.
- Đã chọn chỗ cuộn ít biến động và làm dải chuyển tiếp quanh mép. Hai nền sau sửa có chênh lệch mép tối đa 0/255 trong kiểm tra x2, x3 và x4. Mở lại hai ảnh ráp mép để soi phần nhìn.
- Đã trộn vân đất mẫu vào dải giáp của ba tile, chỉnh tương phản trong lòng ô và bố trí rễ thường gần lớp cỏ hơn cuội. Mặt đất nối mềm hơn. Nhịp lặp của rễ và cụm đá vẫn nhận ra khi nhìn sát ảnh x2. Phép đo 39,8% là trên phối cảnh đã sửa, việc nghiệm thu trong game vẫn còn mở.

## Prompt ImageGen đã dùng

### Vách Linh Thú

```
Wide panoramic environment asset for an original hand-painted 2D side-scrolling East Asian mountain village. Paint one continuous very wide landscape, intended for 2976 by 768 wide parallax, maximum panoramic aspect of about 4:1. Eye-level view looking from the valley toward a distant enormous natural cliff landscape. The upper 20% is clean morning blue with a few soft cream cloud streaks. The middle 60% is tall weathered layered gray granite, muted ochre stone strata, asymmetrical forested ledges, high plain natural ridges, thin trickles of waterfall and small dark-green pines. Sense of depth through a second soft blue-gray ridge behind, slope and ravines change continuously, never cloned or mirrored. Midtones bright enough to read at 50%, colors slightly cooler and softer than previous near objects in a painted game. Lower 20% drifts into cool valley-blue mist, target bottom RGB 10,86,154. Keep similar atmospheric palette and terrain elevation at far left/right so the map can scroll across the edge; one unique landscape across the whole width. Hand-painted cel shading with solid rock shapes and textured details, not photographic. ONLY natural environment, NO people, animal carvings, statues, monumental faces, heads, silhouettes resembling bodies, ruins, architecture, text, logos, border or panel cuts. Pure naturally fractured rock, no sculptured anatomical features anywhere.
```

### Làng xa

```
Paint one panoramic middle-distance village layer for an original hand-painted 2D side-scrolling mountain village, to be combined directly in front of the attached natural blue granite cliff painting. Match its daylight and painterly cel-shaded rendering but do not include any mountain in your picture. Very wide, about five times wider than tall when cropped. At street distance show a dense continuous town belt: overlapping terracotta burnt-orange and cool slate tile rooftops, beige plaster and aged brown timber, asymmetrical three-tier wooden watchtowers and varied sloped gables, dark pines and soft olive tree crowns tucked between houses. Use original East Asian highland architecture, no shrine icons or emblems. IMPORTANT: cover the very top of the usable image with roofs and leafy canopy, crop through the top of the far rooftops, no open sky or pale empty band in the upper edge. Keep buildings atmospheric and gently desaturated but recognizable; upper and middle floors may be detailed, toward the bottom the lower walls, pines and haze dissolve into cool valley blue RGB(10,86,154). One continuous neighborhood across the whole width with varied districts, no repeated identical silhouettes and no mirrored town. No high foreground objects, no cobbled road in the foreground, no grounds, no characters, no text, no stone faces, no statues, no mountain, no logo, no watermark, no border.
```

### Tile rễ

```
Create one square hand-painted 2D side-view underground dirt texture tile for an original fantasy game. Use the attached approved tile as the palette and brush reference, but design a genuinely different ROOT variant. Warm terracotta brown and ochre compacted soil, two or three thick dark reddish-brown roots from the upper part winding downward with branching tips, warm clay highlights on root ridges, deep shadows around them, broken chunky patches of lighter and darker soil with sparse tiny grey grains. Roots are large and broad, with recognisable branching silhouettes even when this tile is shown at 48 px. Maintain contrast across the full tile, no big uniform brown patches, but similar overall warmth and brightness to the reference. Start the roots just inside the upper edge (small 7% shared-soil border); fade tips into soil before the bottom edge. Keep material flat with no perspective and fill the entire square. Preserve uninterrupted dirt material along all four sides for sister tile blending. No sky, vegetation above ground, grass, object outside the soil, labels, icons, watermark, frame or border.
```

### Tile cuội

```
Paint one square 2D side-view underground SOIL AND COBBLES tile for an original hand-painted fantasy game. Match the approved warm ochre and terracotta compacted-earth reference with its painterly cel shading, but the new tile has EXACTLY FOUR distinct partly buried large roundish cobblestones spaced irregularly. Each pebble occupies about one quarter to one third the tile width, varies in outline and angle. Mineral colours muted gray, warm gray-brown and stone ochre, with broad cool gray facets, pale raised tops and deep earth contact shadows so shapes read immediately at 48 px, packed yellow-brown clay around stones with some cracks, mottled shadows and warm lighter plates. The large stones' shadows make sections of earth dark locally; always keep the same temperate earth palette. Everything inside the square, no harsh square border or bright rim, no sky, no floor perspective, no grass, no objects floating on soil, no text, watermark or symbols. Soil must occupy the outer 6–8% all around, so the neighboring dirt tiles blend cleanly. Four natural rounded stones, irregular cluster, no aligned rows, not a uniform gray stone wall, no obvious grid.
```

### Tile vân nén

```
Paint a square hand-painted side-scrolling fantasy ground tile, underground cross section of densely compacted clay, same earthy orange brown paint and sharp readable texture as attached approved dirt tile. This new variant is calm STRATIFIED packed earth rather than pebbles: several subtly curved or slanting broken thin mineral compression bands run mostly horizontally across the tile, irregular short dark crevices between warmer ochre clay plates, some softly lit ochre swaths alternating with lower dark sienna and muted grey-brown slate streaks. Thin horizontal lines must still read at 48 pixels, avoid noisy random grains and avoid perfectly straight ruler lines. Local contrast in strata should be distinct, with warm light and cool deep earth shadow, while overall brightness remains medium-dark and near the reference. At most a few tiny gray grit flecks, no big stones, no roots, no grass. Fill the image edge to edge, similar dirt at the outer six percent for adjoining sister tiles, a single texture with no frame, no perspective, no letters, no objects, no border.
```
