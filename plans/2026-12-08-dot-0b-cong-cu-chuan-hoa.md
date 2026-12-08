# Đợt 0b — Công cụ chuẩn hoá ảnh do máy tạo ảnh xuất ra

## Bối cảnh
Máy tạo ảnh chỉ xuất vài khổ cố định (~1024×1024, 1536×1024, 1024×1536) và **không cho nền trong thật** (Task 2 UI đợt 4 từng nhận nền caro giả, phải viết `xu_ly_ui_dot4.py` riêng cho 3 ảnh). Từ nay mọi ảnh được vẽ trên **nền tím phẳng RGB(246,4,242)** (trừ nền map và icon app — vẽ đục). Cần MỘT công cụ đưa ảnh thô về đúng cỡ/kiểu mà các cổng kiểm có sẵn chấp nhận. Kế hoạch: `docs/my-thuat/lang-la-ke-hoach-asset.md` §5.3.

## Đọc trước
`docs/my-thuat/dot-4-ke-hoach-tong-the/_KHUON-DOT-4.md` §A, §B.5, §D; `tools/artqa/artqa.py` (`chroma_mask`, `extract_alpha`, `_cell_edges`, hằng ngưỡng chroma); `docs/my-thuat/TAO-4-MUC-ZOOM.py`, `docs/my-thuat/KIEM-TRA-ANH.py`; `docs/my-thuat/dot-4-ke-hoach-tong-the/kiem-dai-nhan-vat.py`; `docs/my-thuat/kich-thuoc-anh.json`.

## Việc cần làm
Viết `tools/anh-dot4/chuan_hoa.py` (CLI, Python 3, Pillow + numpy, **dùng lại hàm/hằng của `tools/artqa/artqa.py`**, không tự chế ngưỡng chroma mới). Ba lệnh:

1. `tinh <vào.png> <tên-đích>`: tách nền tím → alpha (qua `artqa.extract_alpha`/`chroma_mask`), cắt sát vùng đục, đặt vào canvas đúng tỉ lệ cỡ đích, thu về **đúng cỡ trong `kich-thuoc-anh.json`** (LANCZOS trên ảnh premultiplied), ghi `<thư-mục-ra>/<tên-đích>`. Từ chối (mã thoát ≠ 0, không ghi tệp) nếu: tên không có trong bảng cỡ; còn pixel tím/hồng chroma sau tách; ảnh vào có nền caro (≥2 màu trung tính lặp như caro — dùng lại ý của `xu_ly_ui_dot4.py`, chỉ cần phát hiện để từ chối, không cần gỡ); vùng đục < 5 % diện tích.
   Cờ `--dac` cho nền map (`nen_*`, `map_*_nen_*`) và icon app: không tách nền; chỉ thu/cắt về đúng cỡ, alpha = 255 toàn bộ; với nền map thêm `--mau-noi R,G,B`: kiểm hàng pixel cuối ≈ màu nối (lệch ≤ 6) và nối biên trái–phải (chênh trung bình cột đầu/cuối ≤ ngưỡng ghi trong mã), báo kết quả.
2. `dai <tên-đích_nf_chroma.png> <khung1.png> ... <khungN.png> --o W,H [--cao-muc-tieu PX | --tham-chieu <dải-chuẩn.png> --o-tham-chieu K]`: mỗi khung thô (nền tím) → tách vùng đục → co **cùng một hệ số cho mọi khung** sao cho chiều cao vùng đục khung đầu khớp `--cao-muc-tieu` (hoặc khớp chiều cao vùng đục ô K của dải chuẩn) → đặt vào ô W×H **chân chạm đáy ô**, căn giữa ngang, không chạm mép trái/phải → dán thành dải nền **đúng RGB(246,4,242)**. Số khung phải bằng số `n` trong tên. Từ chối nếu khung nào sau co vẫn tràn ô, hoặc W/H không chia hết cho 4. In bảng: hệ số co, hộp đục từng ô, khoảng hở chân.
   Không đo cỡ đầu ở đây — việc đó là của `task6b_closure.py` (C1 ±5 %).
3. `kiem <thư-mục>`: chạy lại các điều kiện trên cho mọi PNG đã chuẩn hoá và in bảng ĐẠT/TRƯỢT.

Viết test `tools/anh-dot4/test_chuan_hoa.py` (pytest, ảnh tổng hợp sinh trong test, không dùng ảnh thật): tinh đúng cỡ + alpha sạch; từ chối tên lạ; từ chối nền caro; dai đúng cỡ, chân chạm đáy, cùng hệ số; từ chối sai số khung; nền đặc đúng màu nối. Kiểm test có cắn: tắt từng kiểm tra một → test tương ứng đỏ (ghi lại trong bàn giao).

## Tệp được sửa
Chỉ `tools/anh-dot4/` (tạo mới) + `tools/anh-dot4/README.md` ngắn (lệnh mẫu tiếng Việt).

## Tệp không được đụng
Mọi thứ khác, đặc biệt `tools/artqa/` (chỉ import), `docs/`, `server/`, `D:\NRO_Project`, `D:\NRO_GoiBanGiao` (thư mục gốc — làm trong worktree hiện tại). **Không commit, không push.**

## Thế nào là xong
`python -m pytest tools/anh-dot4 -q` xanh; `python -m pytest tools/artqa -q` không thêm test đỏ so với trước (ghi số trước/sau).

## Bàn giao
`handoff/2026-12-08-dot-0b-cong-cu-chuan-hoa.md`: lệnh mẫu, kết quả pytest nguyên văn, bảng đột biến đã thử, "chỗ còn lệch", "thứ đã phải đoán".
