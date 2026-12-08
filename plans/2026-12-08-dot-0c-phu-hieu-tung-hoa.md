# Đợt 0c — Vẽ phù hiệu làng Tùng Hoả (ảnh thiết kế, không lắp vào game)

## Bối cảnh
Game **Ẩn Thôn Kỳ Hiệp** cần phù hiệu riêng cho làng khởi đầu **Tùng Hoả** (hệ Hoả) để thay ký hiệu xoáy lá của Naruto đang có trên băng trán nhân vật. Phù hiệu này sẽ được vẽ lên thẻ gỗ trên khăn trán, khung HUD và icon app. Kế hoạch: `docs/my-thuat/lang-la-ke-hoach-asset.md` §2.2, §2.3.

## Skill
Dùng công cụ tạo ảnh (skill `imagegen`). Nếu không có skill thì ghi rõ "không có skill imagegen" trong bàn giao.

## Đầu vào có thật (mở để xem phong cách nét/màu, KHÔNG chép ký hiệu trong đó)
- `D:\NRO_GoiBanGiao\docs\my-thuat\anh-nguon\vertical-slice-v1\player_idle_3f_chroma.png` — phong cách vẽ tay cel-shading, viền tối, bảng màu cam-đỏ / navy / ô liu. (Băng trán trong ảnh này có ký hiệu xoáy lá — đó chính là thứ phải THAY, tuyệt đối không bắt chước.)
- `D:\NRO_GoiBanGiao\docs\my-thuat\anh-nguon\dot-4\08-giao-dien\ui_khung_popup_9o_x4.png` — chất liệu gỗ sơn mài + viền cam của UI.

## Việc cần làm
Vẽ **3 phương án** phù hiệu, mỗi phương án 1 ảnh 1024×1024, nền **xám trung tính phẳng #808080** (ảnh thiết kế, không cần trong suốt):
- Nội dung bắt buộc: **ba lá kim thông (một chùm) phía trên một ngọn lửa nhỏ**, đặt trong **khung lục giác** (như thẻ gỗ khắc). Phương án A: khắc nổi trên gỗ nâu sơn mài, viền cam. Phương án B: nét đen đơn giản một màu (dùng cho icon nhỏ 16–48 px). Phương án C: bản màu cam-đỏ trên navy (dùng cho icon app/HUD).
- Cấm: xoáy ốc / hình xoắn, chiếc lá đơn có cuống cuộn tròn, tấm kim loại, chữ, số, chữ Hán, logo hay ký hiệu của bất kỳ anime/game nào. Hình phải đọc rõ khi thu nhỏ còn 32 px.
- Lưu vào `D:\NRO_GoiBanGiao\docs\my-thuat\anh-nguon\dot-4\09-chan-dung-thuong-hieu\phu-hieu\` với tên `phu_hieu_tung_hoa_a.png`, `_b.png`, `_c.png`. Thêm `phu_hieu_tung_hoa_thu_nho.png`: một tấm ghép cả 3 phương án ở cỡ 256, 64, 32 px để xem độ đọc.
- Ghi prompt đã dùng (nguyên văn) và số lần sinh cho từng ảnh.

## Tệp được sửa
Chỉ thư mục `phu-hieu\` ở trên + tệp bàn giao. Không sửa tệp nào trong repo ngoài `handoff/`.

## Thế nào là xong
3 ảnh + 1 tấm thu nhỏ tồn tại, đúng 1024×1024; tự xem lại: không có xoáy ốc, không có chữ. Dán `python -c "from PIL import Image;import glob;[print(p,Image.open(p).size) for p in glob.glob(r'D:\NRO_GoiBanGiao\docs\my-thuat\anh-nguon\dot-4\09-chan-dung-thuong-hieu\phu-hieu\*.png')]"`.

## Bàn giao
`handoff/2026-12-08-dot-0c-phu-hieu-tung-hoa.md`: đường dẫn từng ảnh, prompt nguyên văn, số lần sinh, nhận xét thật về điểm yếu từng phương án, "thứ đã phải đoán".
