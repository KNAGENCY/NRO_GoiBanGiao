# Kiểm kê client Unity để quyết "đập đi làm lại" (CHỈ ĐỌC)

## Bối cảnh
Client Unity của game nằm ở `D:\NRO_Project` (git, 1 commit "Khởi tạo" 07/12/2026, 5.083 tệp trong `Assets/Resources`, 424 tệp `.cs`). Đây là client Ngọc Rồng đã bị vá tay nhiều lần cho game ninja (sprite nhân vật, part.bin, ảnh UI mainimage, tile/nền map 1, overlay…). Chủ dự án hỏi: có thể bỏ hết phần vá và **dựng lại sạch** không. Cần số liệu thật để trả lời. **Không sửa gì.**

## Việc cần làm (chỉ đọc, chỉ ghi tệp bàn giao)
1. Phân loại mọi tệp trong `D:\NRO_Project\Assets\Resources\res\x1..x4` thành:
   (a) **do pipeline dự án sinh** — so SHA-256 với `server/internal/game/assets/asset-lock.json` (khối outputs) và với `docs/my-thuat/lang-la-client-assets/` trong repo hiện tại;
   (b) **ảnh gốc Ngọc Rồng còn nguyên** — cùng tên + cùng nội dung với `D:\NRO_GoiBanGiao\1-MAY-CHU-GAME\data\` nếu so được (ghi rõ cách so), hoặc không thuộc (a)/(c);
   (c) **vá tay** — tệp có dấu vết dự án (vd tên `naruto*`, `Small27xxx`, `mainimage` đã thay đợt 4 theo `docs/my-thuat/lang-la-client-assets/mainimage-truoc-dot-4/backup-manifest.json`, `t/1$60..88`, `bg/b0x,b1x`) mà không khớp (a).
   Đếm theo thư mục con (`smallimage`, `mainimage`, `t`, `bg`, `mapBackGround`, `effectdata`, `Logo`, …) và theo nhóm (a)/(b)/(c).
2. Mã C#: tìm trong `D:\NRO_Project\Assets\Scripts` (và Editor) những chỗ đã sửa cho dự án — grep `naruto`, `Naruto`, `overlay`, `27041`, `2189`, chuỗi tiếng Việt mới, các script Editor tự chép ảnh (nhắc ở memory dự án: script copy `Assets/Logo/1.png` đè `Resources`). Liệt kê tệp + dòng + mục đích.
3. Liệt kê chỗ client **ghi cứng** thứ phải đổi khi đổi thương hiệu: tên game, chuỗi "Ngọc Rồng"/"Dragon"/"Naruto" hiển thị, icon app (`Assets/Resources/appicon.png`, Player Settings), splash.
4. Kết luận có số liệu: phần nào **dựng lại được hoàn toàn bằng lệnh** (pipeline `assetpack build` + `chep-sprite-client.py` + `lap-anh-dot-2.py` + `tools/ui-dot4/lap_ba_mau_ui.py`), phần nào hiện chỉ tồn tại dạng vá tay (không có nguồn sinh lại), và đề xuất cách dựng lại sạch: nhánh git mới trong `D:\NRO_Project`, quy tắc "mọi ảnh trong Resources phải sinh được bằng một lệnh từ repo dự án".

## Tệp được sửa
Chỉ `handoff/2026-12-08-unity-kiem-ke-lam-lai.md` (và tệp CSV/JSON phụ trong `handoff/` nếu bảng quá dài). **Không sửa** `D:\NRO_Project` (không checkout, không Play, không refresh), không sửa repo.

## Thế nào là xong
Bảng đếm đủ 3 nhóm cộng lại = tổng số tệp (kiểm bằng script, ghi công thức); danh sách C# đã sửa; danh sách chỗ ghi cứng thương hiệu; kết luận + đề xuất. Mọi con số kèm lệnh/script đã dùng.
