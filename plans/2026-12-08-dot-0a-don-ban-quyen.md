# Đợt 0a — Dọn bản quyền trong brief + manifest mỹ thuật đợt 4

## Bối cảnh
Game đổi tên thành **Ẩn Thôn Kỳ Hiệp** và không được sao chép Naruto. Kế hoạch đã chốt ở `docs/my-thuat/lang-la-ke-hoach-asset.md` §2 và §8 (đọc kỹ hai mục này trước). Hiện **97/97 prompt P1** có chữ "Naruto"; nhiều prompt mô tả nhân vật/ký hiệu nguyên tác. Việc này chỉ sửa VĂN BẢN (brief, manifest, bảng tên), không vẽ ảnh, không đụng Unity.

## Đọc trước
- `docs/my-thuat/lang-la-ke-hoach-asset.md` §2.1 (bảng chỗ dính), §2.2 (thiết kế thay thế), §2.4 (đổi tên tệp), §8 (đã chốt).
- `docs/my-thuat/dot-4-ke-hoach-tong-the/README.md` §5 (schema manifest), `_KHUON-DOT-4.md` §E (luật tên, append-only).
- `docs/my-thuat/dot-4-ke-hoach-tong-the/kiem-ke-hoach-dot-4.py`, `gop-manifest-dot-4.py`, `test_buoc_0_registry.py`.

## Việc cần làm
1. **Khoá phong cách** (`phong_cach_khoa` và mọi biến thể trong 9 tệp `0N-*.json` + khối tương ứng trong `0N-*.md` + `_KHUON-DOT-4.md` + `PROMPT-CHO-AGENT.md`): thay "Naruto ninja aesthetic" / "Naruto-style MMO/RPG" / "Naruto ninja world" bằng `original East-Asian ninja-wuxia fantasy art style (our own IP)` (giữ nguyên phần còn lại của câu). Thay "like classic Dragon Ball 2D sprites" bằng `like classic side-view 2D RPG sprites`.
2. **Mọi `prompt_day_du`** (P1, P2, P3; bỏ qua chuỗi rỗng của mục `da_co`) và khối ```text trùng chữ trong brief MD: áp bảng thay thế §2.2. Cụ thể tối thiểu:
   - "Hidden Leaf" / "Leaf village" → "Ember-Pine village (Tùng Hoả)"; "Hidden Sand" → "Wind-Dune village"; "Hidden Mist"/"Kiri" → "Water-Lotus village"; "Hidden Stone" → "Stone-Ridge village"; "Hidden Cloud" → "Thunder-Cloud village".
   - Băng trán kim loại có ký hiệu ("forehead protector", "headband plate with the leaf spiral emblem", "leaf symbol", "wavy lines" của Sương Mù…) → "a red-orange cloth headband with a small carved wooden hexagonal tag showing the village crest" (Tùng Hoả crest = three pine needles above a small flame; Water-Lotus crest = a lotus above a round wave). KHÔNG mô tả xoáy ốc, KHÔNG tấm kim loại.
   - "flak vest"/"chunin vest" → "a cross-collar padded martial-arts jacket of rough canvas"; "open-toe sandals" → "cloth shoes tied with cord"; bỏ "kunai pouch".
   - NPC/boss theo bảng §2.2: Hokage Đệ Tam → Trưởng Làng "Lão Tùng" (long white beard to the chest, black lacquered scholar's cap with orange trim, bamboo staff with a carved dragon head, no pipe, no conical hat); Iruka → Thầy Huấn Luyện "Mộc Sư Phụ" (short hair in a small top bun, thin moustache, cloth draped over one shoulder, holding a wooden ruler, NO nose scar, NO ponytail); Tazuna → Lão Tiều Phu (leaf raincoat, axe on shoulder, firewood basket); lính gác: bỏ băng gạc ngang mũi, thêm nón nan + giáo ngắn; Kẻ Lạ Mặt: mặt nạ cáo gỗ sơn mài đỏ-đen có vết nứt, khăn trùm xám (bỏ "ANBU", bỏ "porcelain"); Mặt Nạ Vỡ: mảnh mặt nạ cáo gỗ nửa mặt, bỏ băng trán bị gạch, thêm vòng xích sắt đứt ở cổ tay, áo choàng đen viền đỏ sẫm; Học Viên Đào Tẩu: khăn trán lam có thẻ Thuỷ Liên, mạng che mặt lưới đen thay băng quấn (bỏ mọi mô tả kiểu Zabuza).
   - Núi khắc mặt các đời thủ lĩnh → "Spirit-Beast Cliff: a cliff carved with five guardian animals (tiger, crane, turtle, carp, deer) beside a small waterfall".
   - Chiêu: "Great Fireball"/Hào Hoả Cầu → "Blazing Pearl" (Liệt Diệm Châu); Y Liệu/medical ninjutsu → "Spring Revival" (Hồi Xuân Thuật). "chakra" GIỮ NGUYÊN.
   - "kunai" → "throwing knife" (lưỡi lá liễu, chuôi quấn vải, tua rua đỏ thay vòng chuôi); "shuriken" → "throwing star"; "ramen" → "noodle soup"; mọi Kage/Kazekage/Mizukage/Raikage/Tsuchikage → "village elder"/"Chưởng Môn"; ANBU/Chunin/Jonin/Genin → mô tả trung tính (masked guard, mid-rank ninja…).
   - P2: Kakashi, Chú bán mì (Teuchi) → thay bằng NPC riêng (gợi ý: "Kiếm Sư Bạc Tóc", "Chú Bán Mì Nước") mô tả không trùng ngoại hình nguyên tác.
3. **Tên hiển thị tiếng Việt** trong `noi_dung`/brief MD: Làng Lá→Tùng Hoả, Làng Cát→Phong Sa, Làng Sương Mù→Thuỷ Liên, Làng Đá→Thạch Lĩnh, Làng Mây→Lôi Vân; Iruka/Hokage/Tazuna/Kakashi/Zabuza → tên mới ở trên. **Mã làng trong tên tệp (`la`, `cat`, `smu`, `da`, `may`) GIỮ NGUYÊN.**
4. **Đổi tên tệp chưa vẽ** (§2.4): `nen_nuihokage_rong2_x4.png`→`nen_vach_linhthu_rong_x4.png` (2976×768), `master_hokage3_x4_chroma.png`→`master_truong_lang_x4_chroma.png`, `cd_hokage3`/`hokage3_portrait` tương ứng → `truong_lang`, `master_ong_tazuna`→`master_lao_tieu_phu` (+ chân dung), `hu_la_haohoacau_bay_3f`→`hu_la_lietdiem_bay_3f`, `hu_la_haohoacau_no_6f`→`hu_la_lietdiem_no_6f`, `hu_la_ylieu_8f`→`hu_la_hoixuan_8f`, `vp_kunai_luyentap_x4.png`→`vp_phitieu_luyentap_x4.png` (64×64), `kakashi_portrait`/`chu_ramen_portrait` và các tên P2/P3 có tên nguyên tác (`vp_mi_ramen`, `vp_thu_hokage`, `tp_anbu_*`, `ui_bac_anbu/kage/chunin/jonin`, `tp_*chunin*/jonin*/kage*`, `vk_kunai_*`, `vk_shuriken*`) → tên trung tính tự đặt theo luật `_KHUON-DOT-4.md` §E. Ảnh tĩnh có tên mới: **NỐI CUỐI** `docs/my-thuat/kich-thuoc-anh.json` (cùng cỡ với tên cũ), KHÔNG xoá/sửa tên cũ. Ảnh đã có (`da_co`) KHÔNG đổi tên.
5. **Boss chạy 5 khung**: `boss_la_mat_na_vo_run_4f_chroma.png` → `boss_la_mat_na_vo_run_5f_chroma.png`, `so_khung` 5, `kich_thuoc` [4400, 880], mô tả khung cf 2→6 như dải chạy người chơi.
6. **Ảnh tham chiếu mang IP**: gỡ khỏi `dung_tham_chieu` mọi mục và khỏi danh sách "gắn kèm mọi lần" (§5 README): `TOT-naruto-logo`, `TOT-naruto-khung`, `XAU-boss-zabuza`, `master_iruka*`, `iruka_portrait*`, `GOC-iruka-portrait`, `appicon_cu_dragonball`. Icon app vẽ theo phù hiệu Tùng Hoả (mô tả chữ, chưa có ảnh). Giữ khoá trong `anh_tham_chieu` nếu cần nhưng không mục nào trỏ tới.
7. Sinh lại `manifest-dot-4.json` (`python docs/my-thuat/dot-4-ke-hoach-tong-the/gop-manifest-dot-4.py`) và `INDEX-DOT-4.json` (`kiem-ke-hoach-dot-4.py`).
8. Viết test `docs/my-thuat/dot-4-ke-hoach-tong-the/test_ban_quyen_dot4.py` (pytest): quét mọi `prompt_day_du` + `phong_cach_khoa*` của 9 manifest và `manifest-dot-4.json`, và mọi khối ```text trong 9 brief MD; FAIL nếu chứa (không phân biệt hoa thường, theo ranh giới từ): naruto, dragon ball, hokage, konoha, hidden leaf, hidden mist, hidden sand, hidden stone, hidden cloud, kiri, forehead protector, leaf spiral, leaf symbol, anbu, chunin, jonin, genin, kage, kazekage, mizukage, raikage, tsuchikage, iruka, tazuna, kakashi, zabuza, ramen, akatsuki, sharingan, rasengan, chidori, uchiha, uzumaki, sarutobi, kunai, shuriken, flak vest. Test thêm: không `dung_tham_chieu` nào trỏ tới các khoá ở bước 6. Kiểm test có cắn: tạm chèn "Naruto" vào một prompt → test đỏ → bỏ ra.

## Tệp được sửa
`docs/my-thuat/dot-4-ke-hoach-tong-the/*.json|*.md|test_ban_quyen_dot4.py`, `docs/my-thuat/kich-thuoc-anh.json` (chỉ nối cuối). Có thể sửa test registry nếu nó ghim số đếm tên (ghi lý do).

## Tệp không được đụng
`tools/`, `server/`, `assetpack/`, `D:\NRO_Project`, `D:\NRO_GoiBanGiao` (thư mục gốc — mọi việc làm trong worktree hiện tại), ảnh trong `anh-nguon/`, `asset-lock.json`, `docs/my-thuat/lang-la-ke-hoach-asset.md`. **Không commit, không push** — điều phối commit.

## Thế nào là xong
- `python -m pytest docs/my-thuat/dot-4-ke-hoach-tong-the -q` xanh (gồm test mới + test registry).
- `python docs/my-thuat/dot-4-ke-hoach-tong-the/kiem-ke-hoach-dot-4.py --khong-ghi` báo 0 lỗi cứng, MD↔JSON khớp 100 %.
- Đếm lại: số mục mỗi manifest không đổi (trừ đổi tên); in bảng trước/sau số P1/P2/P3.

## Bàn giao
Ghi `handoff/2026-12-08-dot-0a-don-ban-quyen.md`: bảng từng tệp sửa + số chỗ thay, danh sách đổi tên (cũ → mới), tên đã nối vào bảng cỡ, kết quả nguyên văn 2 lệnh kiểm, mục "chỗ còn lệch" và "thứ đã phải đoán".
