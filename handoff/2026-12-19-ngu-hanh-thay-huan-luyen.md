# Ngũ Hành Nhẫn Giả · Thầy Huấn Luyện · Bàn giao 19/12/2026

Đây là bộ hình mới của Mộc Sư Phụ cho slot NPC huấn luyện ở map 1. Hình dựa trên nét vẽ mẫu Đợt 1–2 và phù hiệu Tùng Hoả đã duyệt. [Đề bài và thước](../plans/2026-12-19-ngu-hanh-thay-huan-luyen.md).

## Ảnh đã giao

| Ảnh | Cỡ và khung | Số lượt làm lại |
|---|---|---:|
| `master_thay_huan_luyen_x4_chroma.png` | 1254 × 1254 RGBA, 1 khung đứng | 2 lượt vẽ lại, 1 lượt dọn mép sau soát |
| `thay_huan_luyen_portrait_chroma.png` | 1254 × 1254 RGBA, 1 khung đầu và vai | 0 lượt vẽ lại, 1 lượt dọn mép sau soát |
| [`xem-truoc.png`](../docs/my-thuat/anh-nguon/npc-thay-huan-luyen/xem-truoc.png) | 1488 × 548 RGB, hai nền | — |

Xuất lại cùng tỉ lệ cho toàn bộ hình thầy và căn hàng tiếp đất dựa trên alpha đế giày. Bản xem dùng tỉ lệ 55% cho cả hai nhân vật và đặt chân lên cùng một đường. Chân dung giữ khung nguồn để thu thành 200 × 200 cho khung thoại.

## Kết quả kiểm tại repo

- Hai ảnh có alpha từ 0 đến 255 và đúng một khung. Vùng bán trong của ảnh toàn thân chiếm 4,35% silhouette, chân dung 1,47%. Quét theo ngưỡng màu khóa của dự án có 0 pixel tím có alpha.
- `nhan_vat_moc.do_khung` đo chiều cao toàn thân 691 px, mặt 99 px, tóc đến cằm 266 px. Khung đứng người chơi mẫu đạt lần lượt 653 / 99 / 270 px. Mặt thầy rộng 227 px theo vùng da gồm tai, người chơi 168 px. Đầu thầy rộng theo tạo hình người lớn. Hai đế giày có 64 và 83 pixel alpha ≥128 ở hàng đáy `y=1253`.
- `KIEM-TRA-ANH.py` chạy ở `x4` với bảng cỡ tạm đọc từ hai mục trong manifest và thay tên đã duyệt. Kết quả `Da kiem: 2 anh`, `KET LUAN: DAT — khong loi nao.`
- Phép kiểm hai đế bắt được bản thử bỏ hàng tiếp đất của một giày trong bộ nhớ. Ở hình xem nhanh cao 66 px, vẫn phân biệt thầy qua tóc bạc, ria, khăn vai và tà áo dài.
- `python -B -m unittest tools.artqa.test_artqa tools.artqa.test_iruka_v1` chạy 43 ca, 34 qua, 9 bỏ qua. Sáu lỗi import lần đầu hết sau khi cài SciPy vào môi trường riêng trong thư mục tạm của repo. Các ca bỏ qua cần gói ảnh nguồn cũ.
- Quyết định tạo hình trong lượt này gồm tóc pha bạc với búi thấp, khăn màu cát và phù hiệu gỗ gài ngực đối diện khăn. Cỡ tệp, số khung và cỡ đích chân dung theo manifest. Chưa cắt part, ghép lên slot hoặc chụp trong Unity.

## Soát độc lập

Codex `gpt-6.2-sol` soát đạt cả ba PNG trong lượt `ctx_25857af68893`. Người soát xác nhận hai đế chạm đáy, thầy cao hơn người chơi khoảng 6%, cả hai cùng tỉ lệ và cùng đường đất, chân dung đọc rõ ở 200 px. Khi chọn mốc thủ công ở đường mái tóc xiên, chiều cao mặt khoảng 100–102 px, nằm trong dung sai 5 px của brief. Người soát xác nhận tạo hình nhất quán, phù hiệu đúng mẫu và không thấy dấu nhận diện của NPC cũ.

Phép quét phụ tìm thấy 3 pixel nghi tím trên hình đứng và 10 pixel trên chân dung, với alpha tối đa 7/255. Đã dọn đúng các pixel này, dựng lại bản xem và chạy lại cổng ảnh. Kích thước, hình học và mốc đế giữ nguyên.

## Prompt ImageGen đã dùng

### Toàn thân

```text
Draw one complete original 2D side-scrolling game sprite of a middle-aged East Asian village martial-arts teacher, full body on a genuinely transparent background. The first image is an art-style and proportional ruler only: match this game's warm painted cel shading, clean dark outlines, fine cloth texture and stout stylized figure. Invent a clearly different older man, calm brown eyes that are smaller than the player's, a short narrow salt-and-pepper moustache and bare unscarred nose, broad cheek and a swept rounded mass of short charcoal hair with silver temples gathered in a tiny low knot at the back of the neck. A broad head from crown to chin occupies close to 39 percent of the visible standing height, as in the first image. Bare uncovered forehead. Straight relaxed standing ready to teach, three-quarter facing right, both eyes visible, arms relaxed, hold a short rectangular wooden teaching rule next to the hip in one hand, enclosed inside the figure's silhouette well above the feet. Both closed dark cloth shoes fully visible, separated and firmly planted on the exact same horizontal baseline, including a front and rear sole. His long asymmetrical cross-wrapped charcoal-gray and warm walnut-brown teaching robe reaches the knees and parts slightly to show trousers, muted clay leather belt, a warm sand cloth towel draped over the near shoulder. Pin exactly one small original hexagonal carved wood emblem to the upper chest on the viewer-left side, matching the second reference, which is three gold pine needles above one orange flame. Restrained elegant outfit in the same earthy game palette, with distinct mature silhouette and no electric effects. Medium-weight crisp line art, textured painted forms and amber daylight from upper left. One standing figure, no panels, ground, shadow on the ground, text, headband, forehead plate, long ponytail, scars, armor vest, backpack, modern details, border, or logos beyond the chest emblem. Leave a clear transparent gap all around the whole body for export.
```

Lượt sửa thứ nhất giữ thiết kế và tăng tỷ lệ tóc đến cằm lên gần 39% chiều cao. Lượt thứ hai hạ mái tóc sát lông mày để phần mặt lộ ra đúng thước, vuốt thấp chỏm tóc và giữ nguyên tư thế, phụ kiện, hai giày cùng hàng.

### Chân dung

```text
Paint a matching head-and-shoulders dialogue portrait of this exact middle-aged martial-arts teacher from the first reference, on genuinely transparent background. Preserve his visible face shape, age, skin tone, brown eyes, trimmed thin moustache, silver temples, short rounded swept hair with tiny low knot, low swept hair as shown, uncovered head with no forehead accessory, three-quarter right gaze, expression, the same robe collar, and the same sand-colored shoulder towel. The same carved hexagonal chest clasp from the second reference, three gold pine needles above one orange flame, should be visible in the same upper-chest side opposite the towel. Third reference is only the game portrait style: warm, hand-painted cel shading with deliberate dark outlines and restrained fine cloth grain, amber daylight from upper left. Let the head and shoulders read clearly at 200 pixels. Leave clear margins above the head and at the sides, crop the bust through the chest at the bottom canvas edge, no arms or hands visible. One person, calm friendly authority. No backdrop, cast shadow, ornaments, text, frame, forehead accessory, scar, armor, or long ponytail.
```
