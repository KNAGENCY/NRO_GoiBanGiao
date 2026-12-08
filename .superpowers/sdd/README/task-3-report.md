# Task 3 — Lắp thử ba mẫu UI vào Unity và chụp bằng chứng

## Kết luận

**BLOCKED riêng phần bằng chứng HUD trong game.** Phần lắp asset, backup, SHA/kích thước,
popup và button đã PASS. Unity chạy tới popup báo máy chủ mất kết nối; không có tài khoản
test/máy chủ test sẵn trong lượt này nên không thử hoặc đoán credential, không dùng production.
Vì vậy không có ảnh HUD sau login và không được báo toàn bộ Task 3 là PASS.

- Unity cuối lượt: đúng `D:/NRO_Project/Assets`, Edit Mode, không Play, không sắp Play,
  không compile, không update.
- Đã chép đúng 15 PNG runtime: 5 tệp × x2/x3/x4. Không chép x1 vào Unity.
- Backup phục hồi 15/15 ở
  `D:\NRO_GoiBanGiao\.worktrees\dot-4-thi-cong\docs\my-thuat\lang-la-client-assets\mainimage-truoc-dot-4`.
- `Small27083/27084` còn đủ x1..x4 và hash trước/sau không đổi.
- Không đổi production code, `server/internal/game/assets/asset-lock.json`, manifest/hash ký
  hoặc ba PNG canonical.
- Không dùng `kill`/`Stop-Process`. Unity được đóng một lần bằng yêu cầu đóng cửa sổ bình
  thường rồi mở lại; cấu hình auto-start MCP tạm thời đã được trả về trạng thái ban đầu
  (key không tồn tại).

## Source canonical

| Tệp | Kích thước | SHA-256 |
|---|---:|---|
| `ui_hud_khung_trai_x4.png` | 620×164 | `1eb658cc3bffeb74e2105efe178f5950db865b3d8949dfcbf98837156cec13fd` |
| `ui_khung_popup_9o_x4.png` | 40×320 | `0fc7659d319bb756ba954a51dae9b570bef171b24bfe8f4cd457be2d9e6bc2e6` |
| `ui_nut_thuong_3manh_x4.png` | 120×96 | `15edc2e5ebf57e29e05b0276d1d5cacea14952c1abb74103f0275c7228638d6c` |

Nguồn: `D:\NRO_GoiBanGiao\docs\my-thuat\anh-nguon\dot-4\08-giao-dien`.
Hash được kiểm lại trước cả backup và mọi lần install.

## TDD và mutation

### RED ban đầu

Harness gọi tính năng chưa tồn tại; bốn test đều đỏ vì thiếu
`tools/ui-dot4/lap_ba_mau_ui.py`:

```text
4 failed
```

Các test khóa bốn cổng: backup thiếu, Unity đang Play, source sai SHA và mapping chính xác
15 target.

### RED phát hiện từ MCP thật

Lần backup thật đầu tiên bị dừng trước khi tạo backup vì MCP mới bọc state trong
`data.result`; parser cũ chỉ hiểu text thẳng:

```text
UI-DOT4-UNITY-STATE-INVALID raw='{\\"data_path\\":\\"D:/NRO_Project/Assets\\",...'
```

Test hồi quy được thêm trước khi sửa:

```text
_______________ test_doc_duoc_state_tu_lop_boc_json_cua_mcp_moi _______________
E       AssertionError: UI-DOT4-UNITY-STATE-INVALID raw=...
1 failed, 4 deselected in 0.39s
```

Sau khi parser đọc đúng JSON envelope:

```text
.                                                                        [100%]
1 passed, 4 deselected in 0.28s
```

### GREEN cuối

```text
.....                                                                    [100%]
5 passed in 1.28s
```

`git diff --check` sạch.

### Mutation cổng backup

Cố ý thay `verify_backup()` bằng kết quả rỗng trong fixture. Test
`test_preflight_tu_choi_install_khi_backup_thieu` đỏ vì cổng mong đợi
`UI-DOT4-BACKUP-MISSING` không còn chạy và chương trình đi tiếp tới lỗi staging:

```text
E assert 'UI-DOT4-BACKUP-MISSING' in 'UI-DOT4-STAGING-COUNT ...'
1 failed
```

Mutation đã được hoàn nguyên bằng patch; full suite xanh lại như trên.

## Unity preflight và cài đặt

Lần kiểm đầu không có listener MCP 8080 nên fail-closed, không backup/copy:

```text
<urlopen error [WinError 10061] No connection could be made because the target machine actively refused it>
```

Sau khi khởi động lại Unity bằng đường chính thức và bật auto-start tạm thời:

```text
MCP_8080_LISTEN=true
UI_DOT4_STATE={"data_path":"D:/NRO_Project/Assets","is_playing":false,
"is_playing_or_will_change":false,"is_compiling":false,"is_updating":false}
```

Pipeline thật:

```text
UI-DOT4-BACKUP-CREATED count=15
Da sinh du 4 muc cho : 3/3 anh
Tong file xuat ra    : 12
UI-DOT4-STAGED count=15
UI-DOT4-INSTALLED count=15
```

Backup gốc trước install được tạo tại
`D:\NRO_Project\.codex-backups\ui-dot4-task3`. Sau đó nó được sao nguyên byte vào
đường bàn giao bắt buộc trong repo:

```text
HANDOFF_BACKUP_FILES=17 PNG=15 JSON=2
HANDOFF_BACKUP_SHA_MISMATCH=0
```

Để sửa đúng thứ tự handoff đã nêu trong brief, lần install cuối được chạy idempotent sau
khi backup repo 15/15 đã tồn tại và được verify; chính backup repo là `--backup-root` của
lần install cuối:

```text
UI-DOT4-INSTALLED count=15
Refresh requested ... resulting_state="idle"
UI-DOT4-VERIFIED count=15
```

Lưu ý audit: lần chép đầu đã có đủ backup gốc ngoài `Assets`, nhưng bản mirror ở đúng đường
repo được tạo ngay sau lần chép đầu. Lần chép cuối đã chạy lại qua đúng backup repo để khép
cổng quy trình; không có tệp gốc nào bị mất.

## SHA backup và bản đã lắp

| Zoom / target | Cỡ backup → installed | SHA backup | SHA installed |
|---|---:|---|---|
| x2 `myTexture2dpanel.png` | 309×82 → 310×82 | `0b01a9a2f836951225d689c0bf824c3809f705092d1f79157d55f05ca664846a` | `a490055cfac42ed20f01084663b01be61af7fa96f3bb5da797030fa3fcce2a10` |
| x2 `myTexture2dimgPopup.png` | 20×160 → 20×160 | `161f893fedf5a0b7973146c7c8911b6f9aae8c93a9f23f6c8246fe0671e5034a` | `0ecaa645d5be2103d42db18d6cb4486affb40a3ffb7f0d54f8191b04c35ab7ca` |
| x2 `btn0left.png` | 20×48 → 20×48 | `ba2b42d3d7a99a0aaa9f9dab54f59c9fc12c8a2d2cc90b583f63a05cb2403fb0` | `9f4796a6ce3e850962a9f4e9ae7dfc910208a82a9d64ec1ff56afc91d09eb450` |
| x2 `btn0mid.png` | 20×48 → 20×48 | `04be88cbf9816d6ceb3cca0985ff6399248ebc57108edfeb52c1474e53f55106` | `3ec2e44367202b7094777efe92a93e348b536873c90f217fc0f43f557d7ba88e` |
| x2 `btn0right.png` | 20×48 → 20×48 | `74df3cfeb1ee2686bea659f0cf00e2f97c8c59d4793cec5a4723d719b4a1a05b` | `58f2e9bbf8f34f66aaf17e8c2dffb7b71c847bf280507e478352f2ecdc0351ba` |
| x3 `myTexture2dpanel.png` | 463×123 → 465×123 | `86b8ca87a22371c92a8a1f088c4722a61e9dbfe80c564dc30337e96ff5c431d5` | `99a583bd3c60a268edb8cb492e5db41b007f6bba89b3dbc6fd24cf6a628b62ce` |
| x3 `myTexture2dimgPopup.png` | 30×240 → 30×240 | `e605099bef3f8f7cd96d116ec7e14cf89c1e66f6601456865eedca3a0ca3a6ab` | `5d9ef9d74828f21bd914e35f01edf4081d91b7c1e0008aca15f0a99f0fb0c71f` |
| x3 `btn0left.png` | 30×72 → 30×72 | `899e92bb6ab8cca2b6fc35e316440f54e17e649e069bb4d22ba223343292ffa2` | `f14f281d298753742f9bfb485f9b794523a9869240caba0a0d9840de5fa82636` |
| x3 `btn0mid.png` | 30×72 → 30×72 | `599ebd6bba21243750b867c2a44a8443bcd65c9f9aa1b40370a58376994f663c` | `1d9e3497933203598820349f906c5097710b08ce92dffab8a06bd9e90551c208` |
| x3 `btn0right.png` | 30×72 → 30×72 | `254f5194e70b4e4d2f061fae991ed815cf09c02de1dcc6a61c3ca6b6e1984775` | `979db756b33176a4f80fa461119ab8a99d4dc965772b982d3b8d057ffd8490ae` |
| x4 `myTexture2dpanel.png` | 618×164 → 620×164 | `f049195a041545090cc1fc8d9c94ca316ba2272b3678b293da89a04a24e5d76e` | `e37f1ac4a39649fd0086709b358ec216b11ccaec28630edb6bada09e7419a80a` |
| x4 `myTexture2dimgPopup.png` | 40×320 → 40×320 | `9a9bec501a49f7059eb89d2694dfb538d5c1b6f2b66dd2c3939f6505b6cc4c6e` | `9db5d749fcef37846ac07498631143c341e58738218e5de75117fd65fe7a0b15` |
| x4 `btn0left.png` | 40×96 → 40×96 | `982c0374534e8204e0b0c54b3fbea67d09e48d6f451ce8eafacaa48dd8ad3706` | `cb18ff5e6ee33852f71f3eb84d3ee629c7c034644802a673cbeea937e05579b3` |
| x4 `btn0mid.png` | 40×96 → 40×96 | `82f5decccfdcff2703b6c982f65a30d18ee270111c564e63acb4c5edb50f37bd` | `09d040ea025f9da9389564bb714b68abba8e726341b5f5f60a21ad6b3ba6d311` |
| x4 `btn0right.png` | 40×96 → 40×96 | `7276c92ff6eb2847dc2cd98e239ddbc89267143734e32065c625860f346840f2` | `91124c7f534eb6519c94e126dde3f7710c58a981833b66cd508f9d94923ef995` |

`installation-manifest.json` kiểm lại 15/15: SHA thực tế khớp `installed_sha256`.

## Bằng chứng game thật

Ảnh được chụp bằng Game View trong Play Mode, không dựng/mô phỏng:

```text
D:\NRO_Project\Captures\ui-dot4-task3\ui-dot4-task3-game.png
1454x865
sha256=495c2497e65979b23aa41e1cf1afc4db7be9566032f1ce21f6f3e2fdfe41827b
```

Console ngay trong lượt Play:

```text
Retrieved 0 log entries. (error + warning)
```

Đánh giá trực quan từ ảnh:

- PASS popup x2: nền giấy hiển thị liền mạch; không thấy seam giữa tám lát và không có viền
  trắng trên nền cảnh.
- PASS button x2: hai nút `Có`/`Không` dùng đủ left/mid/right, chữ đọc được, không hở mối.
- BLOCKED HUD: popup mất kết nối che màn và không vào được nhân vật; không có evidence thật
  để đánh giá HP/chakra nằm trong rãnh hoặc anchor HUD.
- Menu Iruka không mở được; ảnh popup đã là evidence rõ ràng thay thế cho ba mảnh button.

Không có screenshot giả và không có credential nào được ghi vào report.

## Bảo vệ Small27083/27084

Hash trước và sau giống nhau:

| Tệp | SHA-256 trước = sau |
|---|---|
| x1 `Small27083.png` | `b0775cba09eadf2fde241b35daa28cdcd03af6d23e99e0decd32b42f13f6d220` |
| x1 `Small27084.png` | `0a447e754f64bb1fb3cf809c9cbd22ab9292a06e44b546048c42f8169696c836` |
| x2 `Small27083.png` | `052c48aa8b5e4f2c40bcd0d1bb7a4b93276276285dfa3e8a971b435dc88fdfee` |
| x2 `Small27084.png` | `766cbe1c226e1098bca94ad5f756a0e7059a48df628615698b62605c1a4442df` |
| x3 `Small27083.png` | `e93cf7cf69e59a49eaaa011e5f0ec7b6e385408ba1b4025b9231832d7c87ec46` |
| x3 `Small27084.png` | `7359eaaa4f99f52ab55ef789204ee299285fdf5e230f5963667a6ca4fd1004f1` |
| x4 `Small27083.png` | `1594258d650464372a84556d099c6f0fad9551bbf0efe58e7403336fee183eee` |
| x4 `Small27084.png` | `ee47e805225f2ff19df563f1f1c75298e4ae8511f50abd3e376f773211cf9448` |

## Phục hồi

Backup giữ nguyên cây đường dẫn `Assets/Resources/res/x2..x4/mainimage`. Khi cần rollback,
chỉ sao 15 PNG dưới
`docs/my-thuat/lang-la-client-assets/mainimage-truoc-dot-4/Assets/Resources/` trở lại
`D:\NRO_Project\Assets\Resources\` lúc Unity đang Edit Mode/idle, rồi refresh asset.
`backup-manifest.json` chứa SHA và kích thước bản cũ; `installation-manifest.json` chứa SHA
bản đã lắp. Không cần và không được đụng `Small27083/27084` hay asset-lock khi rollback.

## Review fix round 1/5 — khóa fail-open và làm lại đúng thứ tự

### Acknowledge sai lệch lịch sử

Giữ nguyên ghi nhận audit ở trên: **lần copy đầu tiên trong lịch sử đã xảy ra trước khi bản
mirror backup nằm ở đúng đường repo**. Bản gốc khi đó có backup ngoài `Assets`, nên dữ liệu
phục hồi không mất, nhưng thứ tự này vẫn lệch precondition của brief. Lần install idempotent
cũ không thể sửa ngược lịch sử đó.

Round này thêm rollback có kiểm soát, rồi chạy một chuỗi ghi mới theo đúng thứ tự:
backup repo đã tồn tại và được verify 15/15 → state Unity live an toàn → rollback 15/15 →
state Unity live an toàn lần nữa → fresh install 15/15 → refresh chính thức → verify 15/15.

### RED review

Test hồi quy được thêm trước code. Bản cũ đỏ đúng 13 ca:

```text
....FFFFFFFFFFFFF.                                                       [100%]
13 failed, 5 passed in 6.70s
```

Các lỗi bị khóa: MCP `success:false` vẫn lọt; bốn cờ Unity thiếu/sai kiểu vẫn lọt;
`--unity-state-file` dùng được cho install không-test; zoom sai pixel nhưng cùng cỡ vẫn lọt;
verify không đọc installation manifest/không bắt target đổi; backup manifest không khóa
Unity root; chưa có rollback an toàn.

### GREEN và mutation

Sau sửa, suite đầy đủ (thêm ca envelope thiếu key/sai kiểu/result có dữ liệu thừa và target
installed bị mất):

```text
.......................                                                  [100%]
23 passed in 8.22s
```

Bốn mutation độc lập đều bị test giết, rồi đã hoàn nguyên:

```text
# bỏ điều kiện envelope.success is True
FAILED test_live_mcp_tu_choi_envelope_success_false
assert 0 == 2

# bỏ so pixel zoom với phép biến đổi canonical
FAILED test_zoom_cung_co_nhung_sai_pixel_bi_tu_choi
assert 0 == 2

# bỏ so SHA target Unity với installation manifest + staging
FAILED test_verify_tu_choi_target_installed_bi_doi_pixel
assert 0 == 2

# bỏ khóa unity_root trong backup manifest
FAILED test_backup_manifest_phai_pin_dung_unity_root_tuyet_doi
expected UI-DOT4-BACKUP-UNITY-ROOT, got UI-DOT4-INSTALLED-MISSING
```

Harness mới chỉ chấp nhận live MCP khi JSON envelope có `success` đúng boolean `true`,
`data.result` đúng kiểu chuỗi và đúng chính xác `UI_DOT4_STATE=<một JSON object>`; cả bốn
cờ phải hiện diện và có kiểu boolean. File state tĩnh chỉ được mở bằng `--test-mode` cùng
contract fixture. Zoom/staging được so pixel với nguồn canonical và phép resize premultiplied;
verify đọc đúng tập 15 record, SHA và cỡ trong installation manifest. Backup manifest pin
đường Unity tuyệt đối; rollback kiểm state live và SHA backup trước khi ghi, rồi kiểm SHA/cỡ
15 target sau phục hồi.

### Chuỗi Unity thật sau GREEN

Preflight live chỉ đọc:

```text
{"success":true,"message":"Code executed successfully.","data":{"result":"UI_DOT4_STATE={\"data_path\":\"D:/NRO_Project/Assets\",\"is_playing\":false,\"is_playing_or_will_change\":false,\"is_compiling\":false,\"is_updating\":false}","compiler":"codedom"}}
UI-DOT4-VERIFIED count=15
```

Chuỗi write mới, mỗi action tự gọi lại state live:

```text
UI-DOT4-ROLLED-BACK count=15
UI-DOT4-INSTALLED count=15
{"success":true,"message":"Refresh requested.","data":{"refresh_triggered":true,"compile_requested":false,"resulting_state":"idle"}}
UI-DOT4-VERIFIED count=15
```

`installation-manifest.json` mới có `installed_at_utc=2026-09-08T04:59:31.558819+00:00`;
15 SHA installed không đổi so với bảng phía trên. Tám hash `Small27083/27084` sau chuỗi
khớp toàn bộ bảng bảo vệ phía trên. Hash asset-lock sau chuỗi vẫn là
`33097c29a89f41bc64b282984185a6d4986a473e86e5f21d4f241aa63cdd4cbf`.

Không Play/login/server và không tạo screenshot mới trong round này. Vì vậy kết luận vẫn là
**BLOCKED riêng bằng chứng HUD trong game**; ảnh popup/button thật cũ vẫn hợp lệ, không được
nâng trạng thái HUD thành PASS.

## Review round 2/5 — không chép đè ảnh lạ trong Unity (08/12/2026)

Người soát: agent Claude `opus` độc lập, chỉ đọc, soát toàn bộ `git diff main...dot-4-thi-cong`
(người viết là Codex). Kết quả: **0 lỗi quan trọng**, 1 lỗi mức vừa, 4 lỗi nhỏ. Không thấy
đường fail-open nào ghi vào Unity khi đang Play/compile, envelope MCP sai hay SHA nguồn sai.
Không có khóa/mật khẩu/token/IP trong diff.

| # | Mức | Phát hiện | Xử lý |
|---|---|---|---|
| 1 | Vừa | `backup`/`install`/`rollback` chỉ kiểm backup khớp sổ của nó, không kiểm ảnh **đang nằm trong Unity** trước khi chép: rollback đè mất ảnh người khác vừa vẽ lại; backup mới (root khác) chụp nhầm ảnh UI mới làm "bản gốc" | Sửa: `guard_targets` kiểm hết 15 target trước file đầu tiên — install chỉ chép khi ảnh hiện tại = backup hoặc = staged; rollback chỉ khi = backup hoặc = installed; backup mới từ chối khi Unity đã mang bản staged (`UI-DOT4-TARGET-UNKNOWN`, `UI-DOT4-BACKUP-ALREADY-INSTALLED`) |
| 2 | Nhỏ | `install` không gọi `verify_zoom_outputs` → sửa tay cả zoom lẫn staging cho khớp vẫn lắp | Sửa: install kiểm zoom với nguồn canonical |
| 3 | Nhỏ | Chế độ thật nhận `--contract` tự viết → né khóa SHA nguồn + `unity_root` | Sửa: `--contract` chỉ nhận khi có `--test-mode` (`UI-DOT4-CONTRACT-TEST-ONLY`) |
| 4 | Nhỏ | Test chưa chạm nhánh khóa `unity_root` của contract; cổng Play chỉ thử `backup` | Thêm test (code vốn đúng, test xanh ngay) |
| 5 | Nhỏ | `DEFAULT_CONTRACT` + 2 manifest ghim `D:\NRO_Project` → sang máy khác công cụ dừng (an toàn, không ghi bừa) | Giữ nguyên: fail-closed là đúng ý; ghi nhận |

### RED → GREEN

8 test mới (+ `_run_live` nhận `test_mode`, test state-file chấp nhận cổng TEST-ONLY nào chặn trước):

```text
FAILED test_rollback_tu_choi_khi_target_bi_sua_sau_install
FAILED test_install_tu_choi_khi_target_khong_khop_backup_hay_staged
FAILED test_backup_moi_tu_choi_khi_unity_da_mang_ban_lap
FAILED test_install_kiem_zoom_voi_nguon_canonical
FAILED test_contract_tu_viet_chi_dung_duoc_trong_test_mode
5 failed, 26 passed
```

Sau sửa: `31 passed`. Thêm `test_install_va_rollback_lap_lai_van_dung` khóa tính lặp lại được
(install×2, rollback×2 về đúng byte gốc).

### Mutation (5/5 chết, đã hoàn nguyên)

| Đột biến | Kết quả |
|---|---|
| bỏ `guard_targets` trong rollback | 1 failed |
| bỏ `guard_targets` trong install | 1 failed |
| bỏ `verify_zoom_outputs` trong install | 1 failed |
| bỏ cổng `--contract` chỉ-test | 1 failed |
| bỏ cổng backup-đã-mang-bản-lắp | 1 failed |

Không chạy lại Unity thật trong vòng này (đổi chỉ thêm cổng chặn, không đổi byte lắp).

## Review round 3/5 — rollback cứu được install bị gián đoạn (08/12/2026)

Người soát: agent Claude `sonnet` độc lập, chỉ đọc (người viết bản sửa vòng 2 là `opus`).
Đường ghi đè ảnh lạ được xác nhận đã bịt; `guard_targets` kiểm cả 15 file trước file đầu tiên.

| # | Mức | Phát hiện | Xử lý |
|---|---|---|---|
| 1 | Quan trọng | Install chết sau vài file (chưa ghi `installation-manifest.json`) → rollback chỉ nhận SHA backup → `UI-DOT4-TARGET-UNKNOWN`, Unity kẹt nửa cũ nửa mới | Sửa: rollback nhận thêm SHA bản staged (trạng thái đã biết do chính công cụ chép) |
| 2 | Nhỏ | Backup chết giữa chừng → lần sau `UI-DOT4-BACKUP-UNTRACKED`, phải xoá tay | Giữ: fail-closed, không mất dữ liệu |
| 3 | Nhỏ | `--test-mode` chỉ là cờ dòng lệnh, cố ý gõ thì giả được state | Giữ: rào chống nhầm, không phải ranh giới bảo mật (máy cá nhân) |
| 4 | Nhỏ | Khe thời gian giữa `guard_targets` và `copy2` | Giữ: khó xảy ra, Editor đã được kiểm idle ngay trước |

RED: `1 failed, 31 passed` (`test_rollback_cuu_duoc_install_bi_gian_doan`). GREEN: `32 passed`.
Mutation: bỏ dòng thêm SHA staged vào `allowed` → `1 failed`; hoàn nguyên → `32 passed`.

## Review round 4/5 — rollback chỉ tin staging hợp lệ (08/12/2026)

Người soát: agent Claude `opus` độc lập, chỉ đọc (người viết bản sửa vòng 3 là phiên điều phối;
vòng 3 do `sonnet` soát). Phạm vi: toàn bộ diff, trọng tâm `2c3f206`, `9a7d1af` và phần ít được
soát (`xu_ly_ui_dot4.py`, `artqa.py`, `task6b_closure.py`). Kết quả: **0 lỗi quan trọng**,
68 test xanh, luồng stage → backup → install → verify → rollback → install lại thông suốt,
không có bí mật.

| # | Mức | Phát hiện | Xử lý |
|---|---|---|---|
| 1 | Nhỏ (hồi quy do vòng 3) | Rollback tin mọi ảnh trong `--staging-root`; trỏ nhầm vào Unity/thư mục sửa tay thì ảnh lạ "khớp staged" và bị đè | Sửa: chỉ thêm SHA staged khi staging qua `verify_staging` (khớp từng pixel zoom); hỏng thì chỉ tin backup + installed |
| 2 | Nhỏ | `main` luôn chạy `verify_sources` → ảnh nguồn đổi là rollback chết | Sửa: rollback bỏ kiểm nguồn (nó chỉ chép lại byte backup) |
| 3 | Nhỏ | `xu_ly_ui_dot4.py`: thay ảnh cùng tên/cỡ vào chỗ ảnh đã xử lý thì bước xử lý ghi đè vùng vẽ | Giữ, ghi nợ: công cụ một lần cho 3 ảnh đã chốt, đã có backup lần đầu |
| 4 | Nhỏ | Docstring `xu_ly_ui_dot4.py:5` hứa "từ chối trước khi ghi bất kỳ file nào" nhưng file 1 có thể đã ghi | Giữ, ghi nợ: chạy lại vẫn phục hồi được từ backup |
| 5 | Nhỏ | `artqa.py` cổng review không còn ghim đủ bộ ảnh theo `review_id` | Giữ, ghi nợ: closure phía sau vẫn dừng (KeyError) nên không ra đầu ra hỏng |
| 6 | Nhỏ | `test_task6b_c1.py` chỉ test chiều từ chối | Giữ, ghi nợ: người soát chạy tay bộ đúng → 34 slot |

RED: `3 failed, 32 passed` (staging trỏ vào Unity, staging sửa tay, rollback khi nguồn đổi).
GREEN: `35 passed`. Mutation: bỏ `verify_staging` trong `trusted_staging` → 1 failed; rollback
vẫn kiểm nguồn → 1 failed. Đột biến "bỏ kiểm staging nằm trong Unity" **sống** → phân tích:
staging đã khớp từng pixel zoom thì vị trí không quan trọng → xoá luôn đoạn kiểm thừa đó.

## Review round 5/5 — vòng cuối (08/12/2026)

Người soát: agent Claude `sonnet` độc lập, chỉ đọc (bản sửa vòng 4 do `opus` viết). Kết quả:
**0 lỗi quan trọng**, 35 test xanh, không có bí mật trong diff. Xác nhận: không còn đường đè ảnh
lạ (chỉ còn khe TOCTOU đã ghi "Giữ" ở vòng 3); luồng hợp lệ không bị chặn nhầm; bỏ
`verify_sources` ở rollback không mở lỗ (rollback chỉ chép byte backup đã khóa SHA/cỡ/`unity_root`).
Stage lại rồi install đè bản installed cũ bị chặn `TARGET-UNKNOWN` là đúng: phải rollback trước.

| # | Mức | Phát hiện | Xử lý |
|---|---|---|---|
| 1 | Nhỏ | `--zoom-root` thiếu/hỏng → `verify_staging` ném `FileNotFoundError`/`UnidentifiedImageError` ngoài `PreflightError` → rollback văng traceback | Sửa: `trusted_staging` bắt thêm `OSError` (gồm `UnidentifiedImageError`) → staging mất tin cậy, rollback vẫn chạy |
| 2 | Nhỏ | Rollback không kiểm `unity_root` của `installation-manifest.json` | Giữ: backup manifest đã khóa `unity_root`, không hậu quả |

RED: `1 failed, 35 passed` (`test_rollback_van_chay_khi_thu_muc_zoom_mat`). GREEN: `36 passed`.
(Đột biến tương đương RED: chỉ bắt `PreflightError` → test đỏ.)

**Kết luận 5 vòng:** vòng 5 không còn lỗi quan trọng → đủ điều kiện gộp về mặt soát mã.

## Bằng chứng HUD trong game (08/12/2026) — CÓ ẢNH THẬT, chưa PASS thẩm mỹ

**Lý do lượt trước BLOCKED đã gỡ được:** máy chủ Go local (`server/cmd/nroserver`, CSDL `nro`
trên PostgreSQL local) + tài khoản thử local ghi sẵn trong `server/CHOI-THU.bat`. Không dùng
production, không ghi credential mới vào báo cáo.

Chuỗi chạy: `D:\NRO_Project` không còn `Library/` → mở Unity nhập lại toàn bộ (chỉ thư mục bị
ignore, `git status` client sạch trước/sau) → bật tạm EditorPref `MCPForUnity.AutoStartOnLoad`
(registry `..._h2539145689`), đóng/mở Unity bình thường → MCP 8080 → mở `Assets/Scenes/Nro1.unity`
→ Play → client tự vào `GameScr`. Lần chụp đầu (09:34) bị boss sinh sau 10 phút giết nhân vật
(HP 0, khung mục tiêu boss) — đúng bẫy README `tools/unity-mcp`; khởi động lại máy chủ rồi chụp
ngay khi nhân vật sống `hp=150/150`. Kết thúc: Stop Play, tắt máy chủ, đóng Unity, **gỡ lại
EditorPref** (key không tồn tại, như trạng thái ban đầu). 15 target UI trước khi Play khớp
`installed_sha256` 15/15. Console lỗi: `Retrieved 0 log entries`.

Ảnh (Game View, Play Mode, 1446×855): bản gốc `D:\NRO_Project\Captures\ui-dot4-task3\ui-dot4-hud-game-song.png`
(sha256 `ed31f340e9a89318606487584aee970aa9af388ab4bba80fc0a8ad31c2fd10f9`), chép vào repo
`docs/my-thuat/review/ui-dot4-hud-2026-12-08/` kèm ảnh phóng to HUD ×4 và ảnh so khung cũ/mới x2.

Đánh giá:

- **PASS** — khung `myTexture2dpanel` đợt 4 được client nạp và vẽ đúng chỗ (góc trên trái), viền
  đồng/cam liền, không seam, không viền trắng trên nền trời.
- **PASS** — thanh HP (`myTexture2dHP`, cam) nằm gọn trong rãnh trên, đầu phải khớp đầu rãnh; số
  `150` đọc được.
- **FAIL (ảnh đợt 4)** — chính texture mới có một **khối nâu phẳng hình chữ nhật** (~140×58 px ở
  x2) ở vùng chân dung/tên, và một khối gần đen phủ rãnh trên. Đây là vùng "xoá chữ" do
  `xu_ly_ui_dot4.py` sơn bằng màu đặc, mép vuông. Trong game nó che mất phần trang trí bên trái của
  khung, nhìn như một ô dán đè (xem `so-khung-cu-moi-x2.png`). Cần sửa ảnh nguồn/vùng sơn theo
  đúng hình khung, rồi lắp lại bằng công cụ (rollback → install).
- **Không do ảnh: thanh chakra trống** dù `cMP=150/150, perCentMp=100`. Client
  (`GameScr.cs` ~5622) vẽ `imgMP` bị cắt theo `num3` tính từ `GameScr.gI().dMP`, mà `dMP=0`
  (đọc trực tiếp qua MCP) → rộng 1 px. Lỗi client có sẵn, ngoài phạm vi nhánh này; ghi nợ.

**Kết luận:** phần "bằng chứng HUD" không còn BLOCKED (đã có ảnh thật sau login), nhưng
**không nâng thành PASS**: HUD đợt 4 đạt về lắp đặt/hiển thị, **chưa đạt thẩm mỹ** vì khối nâu
phẳng trong texture; thanh chakra trống là lỗi client riêng.
