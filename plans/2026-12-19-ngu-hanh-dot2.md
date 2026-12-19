# Ngũ Hành Nhẫn Giả · Đợt 2 · 19/12/2026

Chủ dự án đã duyệt mẫu Đợt 1. Đợt 2 giao bảy ảnh giao diện, một dải động tác và ba ảnh đơn theo [kế hoạch §4](../docs/my-thuat/lang-la-ke-hoach-asset.md#4-thứ-tự-làm-và-chia-đợt). Hoàn thiện cả bộ rồi gửi một Codex độc lập soát.

## Đầu vào và công cụ

- Thư mục mẫu đã duyệt `/Users/trananhhh/kn-ngu-hanh-nhan-gia/docs/my-thuat/anh-nguon/dot1-mau/`. Dùng `ui_hud_khung_trai_x4.png`, `ui_khung_popup_9o_x4.png` và `ui_nut_thuong_3manh_x4.png` làm chuẩn chất liệu. Dùng `player_idle_3f_chroma.png`, `player_cast_3f_chroma.png` và `phu_hieu_tung_hoa.png` làm chuẩn nhân vật và thương hiệu.
- Đối chiếu tên, cỡ và khung trong [manifest tổng](../docs/my-thuat/dot-4-ke-hoach-tong-the/manifest-dot-4.json), [01](../docs/my-thuat/dot-4-ke-hoach-tong-the/01-nhan-vat.md), [08](../docs/my-thuat/dot-4-ke-hoach-tong-the/08-giao-dien.md), [09](../docs/my-thuat/dot-4-ke-hoach-tong-the/09-chan-dung-thuong-hieu.md) và [bảng cỡ](../docs/my-thuat/kich-thuoc-anh.json). Tên phi tiêu theo §2.4, dùng cỡ 64 × 64 của mục 06.
- Dùng skill `imagegen` cho minh họa, giữ hình học chính xác bằng cắt ghép và đổi trạng thái trên ảnh mẫu. Làm theo hướng dẫn giữ phạm vi và ghi rõ giả định trong đề bài của skill `karpathy-guidelines`, hiện thiếu tệp skill trên máy này.

## Tệp và brief tạo ảnh

| # | Tệp | Cỡ x4 · số khung | Brief |
|---:|---|---|---|
| 1 | `ui_nut_nhan_3manh_x4.png` | 120 × 96 · 1 atlas, 3 mảnh 40 × 96 | Từ nút mẫu, giữ nguyên alpha và neo. Sơn mài cam nâu đậm, bóng lõm mép trên và phản quang nhẹ ở mép dưới. Dải giữa lặp liền ở mọi độ rộng, mặt đủ tối để đọc chữ xanh từ client. |
| 2 | `ui_hud_o_kynang_x4.png` | 112 × 112 · 1 | Khung vuông bo nhẹ. Gỗ sơn mài, nẹp đồng cam ít tương phản, vát và hắt sáng nhỏ. Giữ lòng từ 20 đến 92 mỗi chiều đục, phẳng và tối `#1B1410` cho icon. |
| 3 | `ui_hud_o_kynang_chon_x4.png` | 112 × 112 · 1 | Cùng lòng và silhouette với khung thường. Nẹp vàng cam rõ hơn, bắt sáng ở góc, viền nằm trong canvas. |
| 4 | `ui_menu_o_x4.png` | 230 × 230 · 1 | Ô vuông bo góc, viền gỗ nâu và đồng, giữa giấy kem `#F1E2C0` phẳng từ 34 đến 196 mỗi chiều. Chừa trống cho chữ do client đặt. |
| 5 | `ui_menu_o_chon_x4.png` | 230 × 230 · 1 | Cùng hình học ô menu thường, tăng sáng nẹp vàng cam và giấy kem để nhận ra tiêu điểm. |
| 6 | `ui_hud_nut_chat_x4.png` | 124 × 124 · 1 | Nút tròn neo tâm, gỗ tối, đồng cam, mặt cam sơn mài. Một bong bóng thoại kem có đuôi nhỏ, khoảng 60 × 48, không có chữ. |
| 7 | `ui_hud_nut_chat_nhan_x4.png` | 124 × 124 · 1 | Phù hiệu thoại và silhouette cùng kích thước nút thường. Lòng cam nâu tối, bóng trên và phản quang dưới như đã nhấn. |
| 8 | `player_hit_death_getup_3f_chroma.png` | 2172 × 724 · 3 ô 724 × 724 | Cùng nhân vật áo chéo nâu, quần xanh sẫm, khăn đỏ và thẻ Tùng Hoả. Trình tự trúng đòn ngả nhẹ, đứng gồng hai tay đan, và khuỵu tiếp đất. Góc nghiêng quay phải, chân tới đáy, không có tư thế nằm. |
| 9 | `player_la_portrait_chroma.png` | 1254 × 1254 · 1 | Đầu và vai của chính nhân vật trên, mặt hướng phải và nét điềm tĩnh, cùng tóc, mắt, da, thẻ gỗ và cổ áo. Chừa an toàn trên tóc, cắt vai ở mép dưới, nền tách rời. |
| 10 | `ui_icon_app_x4.png` | 512 × 512 · 1 | Phù hiệu Tùng Hoả đúng mẫu đã duyệt, đặt giữa nền xanh than chuyển sắc nhẹ. Chiều rộng phần chính khoảng 62% canvas, đọc được ở 48 px. Nền và alpha đục theo brief icon app. |
| 11 | `vp_phitieu_luyentap_x4.png` | 64 × 64 · 1 | Một phi tiêu luyện tập chéo góc, lưỡi thép hình lá liễu, chuôi quấn vải sẫm và tua đỏ ở đuôi. Viền tối, bắt sáng nhỏ, thân đủ lớn để đọc ở 32 px. |

Mỹ thuật dùng nét cel-shading ấm đã duyệt. Tệp giao diện không có chữ, số, ký hiệu trang trí ngoài bong bóng thoại và phù hiệu đã duyệt. Với minh họa tách nền, sinh trên màu khóa phẳng rồi chuyển sang alpha thật để duyệt như Đợt 1. Hai tên `_chroma` giữ quy ước manifest. Không dùng ảnh cũ chứa chi tiết thương hiệu khác.

## Lưu và nghiệm thu

- Lưu 11 PNG và `xem-truoc.png` trên nền tối và sáng tại `docs/my-thuat/anh-nguon/dot2/`. Nút 3 mảnh trong bản xem được lắp liền.
- Kiểm từng ảnh theo cỡ, số khung, alpha, không còn pixel khóa nền nhìn thấy, và đối chiếu trực quan với mẫu. Thử ghép nút ở cả bốn độ rộng. Kiểm các vùng lòng đục và silhouette của từng cặp UI, các tư thế và đáy chân của dải, cùng độ đọc của hai icon ở 48/32 px.
- Chạy lại kiểm thử ảnh trong `tools/artqa` và kiểm thử `tools/ui-dot4`. Ghi nhận kết quả các cổng kiểm phù hợp với PNG alpha. Việc kiểm trong game cần máy có client Unity.
- Lưu nhật ký tại `handoff/2026-12-19-ngu-hanh-dot2.md`. Giữ phạm vi ở tài liệu Đợt 2, ảnh mới và hai sổ dự án. Không sửa khoá tài sản, bảng kích thước, manifest gốc, mẫu Đợt 1 hoặc dự án Unity.
