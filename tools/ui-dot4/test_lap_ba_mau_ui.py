import hashlib
import json
import subprocess
import sys
from pathlib import Path

import pytest
from PIL import Image


SCRIPT = Path(__file__).with_name("lap_ba_mau_ui.py")
ZOOMS = {"x1": 0.25, "x2": 0.5, "x3": 0.75, "x4": 1.0}


def _png(path: Path, size: tuple[int, int], color: tuple[int, int, int, int]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.new("RGBA", size, color).save(path)


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _fixture(tmp_path: Path) -> dict[str, Path]:
    source = tmp_path / "source"
    zoom = tmp_path / "zoom"
    unity = tmp_path / "unity"
    backup = tmp_path / "backup"
    staging = tmp_path / "staging"
    contract_path = tmp_path / "contract.json"
    state_path = tmp_path / "unity-state.json"

    specs = {
        "ui_hud_khung_trai_x4.png": [12, 8],
        "ui_khung_popup_9o_x4.png": [4, 32],
        "ui_nut_thuong_3manh_x4.png": [12, 8],
    }
    colors = {
        "ui_hud_khung_trai_x4.png": (80, 40, 20, 255),
        "ui_khung_popup_9o_x4.png": (230, 170, 90, 255),
        "ui_nut_thuong_3manh_x4.png": (220, 100, 20, 255),
    }
    expected = {}
    for name, size in specs.items():
        path = source / name
        _png(path, tuple(size), colors[name])
        expected[name] = {"size": size, "sha256": _sha(path)}
        stem = name.removesuffix("_x4.png")
        for level, ratio in ZOOMS.items():
            scaled = (round(size[0] * ratio), round(size[1] * ratio))
            _png(zoom / level / f"{stem}_{level}.png", scaled, colors[name])

    contract_path.write_text(json.dumps({"sources": expected}), encoding="utf-8")
    state_path.write_text(
        json.dumps(
            {
                "data_path": str((unity / "Assets").resolve()),
                "is_playing": False,
                "is_playing_or_will_change": False,
                "is_compiling": False,
                "is_updating": False,
            }
        ),
        encoding="utf-8",
    )

    for level in ("x2", "x3", "x4"):
        ratio = ZOOMS[level]
        target_root = unity / "Assets" / "Resources" / "res" / level / "mainimage"
        _png(target_root / "myTexture2dpanel.png", (round(12 * ratio), round(8 * ratio)), (1, 2, 3, 255))
        _png(target_root / "myTexture2dimgPopup.png", (round(4 * ratio), round(32 * ratio)), (4, 5, 6, 255))
        for name in ("btn0left.png", "btn0mid.png", "btn0right.png"):
            _png(target_root / name, (round(4 * ratio), round(8 * ratio)), (7, 8, 9, 255))

    return {
        "source": source,
        "zoom": zoom,
        "unity": unity,
        "backup": backup,
        "staging": staging,
        "contract": contract_path,
        "state": state_path,
    }


def _run(
    fx: dict[str, Path], action: str, *, test_mode: bool = True
) -> subprocess.CompletedProcess[str]:
    command = [
            sys.executable,
            str(SCRIPT),
            action,
            "--source-root",
            str(fx["source"]),
            "--zoom-root",
            str(fx["zoom"]),
            "--unity-root",
            str(fx["unity"]),
            "--backup-root",
            str(fx["backup"]),
            "--staging-root",
            str(fx["staging"]),
            "--contract",
            str(fx["contract"]),
            "--unity-state-file",
            str(fx["state"]),
        ]
    if test_mode:
        command.append("--test-mode")
    return subprocess.run(
        command,
        text=True,
        encoding="utf-8",
        capture_output=True,
        check=False,
    )


def _run_live(
    fx: dict[str, Path], action: str, envelope: dict, *, test_mode: bool = True
) -> subprocess.CompletedProcess[str]:
    bridge = fx["source"].parent / "fake_unity_bridge.py"
    bridge.write_text(
        "import json\n"
        f"envelope = {envelope!r}\n"
        "print(json.dumps(envelope))\n",
        encoding="utf-8",
    )
    return subprocess.run(
        [
            sys.executable,
            str(SCRIPT),
            action,
            *(["--test-mode"] if test_mode else []),
            "--source-root",
            str(fx["source"]),
            "--zoom-root",
            str(fx["zoom"]),
            "--unity-root",
            str(fx["unity"]),
            "--backup-root",
            str(fx["backup"]),
            "--staging-root",
            str(fx["staging"]),
            "--contract",
            str(fx["contract"]),
            "--unity-bridge",
            str(bridge),
            "--unity-state-code",
            str(fx["source"].parent / "state.cs"),
        ],
        text=True,
        encoding="utf-8",
        capture_output=True,
        check=False,
    )


def test_preflight_tu_choi_install_khi_backup_thieu(tmp_path: Path) -> None:
    """Bắt đột biến bỏ cổng backup rồi ghi thẳng vào Unity."""
    fx = _fixture(tmp_path)
    before = {
        p.relative_to(fx["unity"]): _sha(p)
        for p in fx["unity"].rglob("*.png")
    }

    result = _run(fx, "install")

    assert result.returncode == 2
    assert "UI-DOT4-BACKUP-MISSING" in result.stdout
    assert before == {
        p.relative_to(fx["unity"]): _sha(p)
        for p in fx["unity"].rglob("*.png")
    }


def test_preflight_tu_choi_khi_unity_dang_play(tmp_path: Path) -> None:
    """Bắt đột biến cho phép chép asset khi Unity đang Play."""
    fx = _fixture(tmp_path)
    state = json.loads(fx["state"].read_text(encoding="utf-8"))
    state["is_playing"] = True
    fx["state"].write_text(json.dumps(state), encoding="utf-8")

    result = _run(fx, "backup")

    assert result.returncode == 2
    assert "UI-DOT4-UNITY-PLAYING" in result.stdout
    assert not fx["backup"].exists()


def test_tu_choi_source_sai_sha_truoc_khi_backup(tmp_path: Path) -> None:
    """Bắt đột biến dùng một PNG cùng tên/cỡ nhưng không phải bản canonical."""
    fx = _fixture(tmp_path)
    _png(fx["source"] / "ui_hud_khung_trai_x4.png", (12, 8), (99, 40, 20, 255))

    result = _run(fx, "backup")

    assert result.returncode == 2
    assert "UI-DOT4-SOURCE-SHA" in result.stdout
    assert not fx["backup"].exists()


def test_doc_duoc_state_tu_lop_boc_json_cua_mcp_moi(tmp_path: Path) -> None:
    """Khóa đúng output execute_code: state nằm trong data.result."""
    fx = _fixture(tmp_path)
    bridge = tmp_path / "fake_unity_bridge.py"
    state = json.loads(fx["state"].read_text(encoding="utf-8"))
    bridge.write_text(
        "import json\n"
        f"state = {state!r}\n"
        "print(json.dumps({'success': True, 'data': "
        "{'result': 'UI_DOT4_STATE=' + json.dumps(state), 'compiler': 'codedom'}}))\n",
        encoding="utf-8",
    )

    result = subprocess.run(
        [
            sys.executable,
            str(SCRIPT),
            "backup",
            "--source-root",
            str(fx["source"]),
            "--zoom-root",
            str(fx["zoom"]),
            "--unity-root",
            str(fx["unity"]),
            "--backup-root",
            str(fx["backup"]),
            "--staging-root",
            str(fx["staging"]),
            "--contract",
            str(fx["contract"]),
            "--unity-bridge",
            str(bridge),
            "--unity-state-code",
            str(tmp_path / "state.cs"),
            "--test-mode",
        ],
        text=True,
        encoding="utf-8",
        capture_output=True,
        check=False,
    )

    assert result.returncode == 0, result.stdout + result.stderr
    assert "UI-DOT4-BACKUP-CREATED count=15" in result.stdout


def test_live_mcp_tu_choi_envelope_success_false(tmp_path: Path) -> None:
    """Bắt đột biến tin data.result dù MCP báo chính lời gọi đã thất bại."""
    fx = _fixture(tmp_path)
    state = json.loads(fx["state"].read_text(encoding="utf-8"))
    result = _run_live(
        fx,
        "backup",
        {
            "success": False,
            "data": {"result": "UI_DOT4_STATE=" + json.dumps(state)},
        },
    )

    assert result.returncode == 2
    assert "UI-DOT4-UNITY-MCP-ENVELOPE" in result.stdout
    assert not fx["backup"].exists()


@pytest.mark.parametrize(
    "envelope",
    [
        {"data": {"result": "UI_DOT4_STATE={}"}},
        {"success": True, "data": {"wrong_key": "UI_DOT4_STATE={}"}},
        {"success": True, "data": {"result": False}},
    ],
)
def test_live_mcp_tu_choi_envelope_thieu_key_hoac_sai_kieu(
    tmp_path: Path, envelope: dict
) -> None:
    """Khóa đủ success/data/result và result bắt buộc là chuỗi."""
    fx = _fixture(tmp_path)

    result = _run_live(fx, "backup", envelope)

    assert result.returncode == 2
    assert "UI-DOT4-UNITY-MCP-ENVELOPE" in result.stdout
    assert not fx["backup"].exists()


def test_live_mcp_tu_choi_result_co_du_lieu_thua(tmp_path: Path) -> None:
    """Khóa data.result đúng chính xác marker + một JSON state, không nhận log ghép thêm."""
    fx = _fixture(tmp_path)
    state = json.loads(fx["state"].read_text(encoding="utf-8"))

    result = _run_live(
        fx,
        "backup",
        {
            "success": True,
            "data": {"result": "UI_DOT4_STATE=" + json.dumps(state) + "\nnoise"},
        },
    )

    assert result.returncode == 2
    assert "UI-DOT4-UNITY-STATE-INVALID" in result.stdout
    assert not fx["backup"].exists()


@pytest.mark.parametrize(
    ("field", "bad_value"),
    [
        ("is_playing", None),
        ("is_playing_or_will_change", 0),
        ("is_compiling", "false"),
        ("is_updating", None),
    ],
)
def test_unity_state_bat_buoc_du_bon_co_bool(
    tmp_path: Path, field: str, bad_value: object
) -> None:
    """Bắt fail-open do thiếu cờ hoặc nhận 0/chuỗi thay cho bool thật."""
    fx = _fixture(tmp_path)
    state = json.loads(fx["state"].read_text(encoding="utf-8"))
    if bad_value is None:
        del state[field]
    else:
        state[field] = bad_value
    fx["state"].write_text(json.dumps(state), encoding="utf-8")

    result = _run(fx, "backup")

    assert result.returncode == 2
    assert "UI-DOT4-UNITY-STATE-FLAGS" in result.stdout
    assert not fx["backup"].exists()


def test_unity_state_file_khong_duoc_dung_nhu_cong_production(tmp_path: Path) -> None:
    """Bắt đường tắt dùng file state tĩnh cho một lần install thật."""
    fx = _fixture(tmp_path)
    result = _run(fx, "install", test_mode=False)

    assert result.returncode == 2
    # Không --test-mode: cổng contract hoặc cổng state-file đều phải chặn.
    assert "TEST-ONLY" in result.stdout


def test_zoom_cung_co_nhung_sai_pixel_bi_tu_choi(tmp_path: Path) -> None:
    """Bắt payload zoom cũ/hỏng vẫn lọt vì validator chỉ nhìn kích thước."""
    fx = _fixture(tmp_path)
    path = fx["zoom"] / "x2" / "ui_hud_khung_trai_x2.png"
    with Image.open(path).convert("RGBA") as image:
        image.putpixel((0, 0), (255, 0, 255, 255))
        image.save(path)

    result = _run(fx, "stage")

    assert result.returncode == 2
    assert "UI-DOT4-ZOOM-CONTENT" in result.stdout
    assert not fx["staging"].exists()


def test_verify_tu_choi_target_installed_bi_doi_pixel(tmp_path: Path) -> None:
    """Bắt verify xanh giả khi Unity target không còn khớp installation manifest."""
    fx = _fixture(tmp_path)
    assert _run(fx, "stage").returncode == 0
    assert _run(fx, "backup").returncode == 0
    assert _run(fx, "install").returncode == 0
    target = (
        fx["unity"]
        / "Assets/Resources/res/x2/mainimage/myTexture2dimgPopup.png"
    )
    with Image.open(target).convert("RGBA") as image:
        image.putpixel((0, 0), (1, 99, 3, 255))
        image.save(target)

    result = _run(fx, "verify")

    assert result.returncode == 2
    assert "UI-DOT4-INSTALLED-SHA" in result.stdout


def test_verify_tu_choi_target_installed_bi_thieu(tmp_path: Path) -> None:
    """Bắt target thuộc tập 15 file bị mất sau install."""
    fx = _fixture(tmp_path)
    assert _run(fx, "stage").returncode == 0
    assert _run(fx, "backup").returncode == 0
    assert _run(fx, "install").returncode == 0
    target = fx["unity"] / "Assets/Resources/res/x3/mainimage/btn0right.png"
    target.unlink()

    result = _run(fx, "verify")

    assert result.returncode == 2
    assert "UI-DOT4-INSTALLED-MISSING" in result.stdout


@pytest.mark.parametrize("mutation", ["missing", "extra"])
def test_verify_tu_choi_install_manifest_thieu_hoac_thua_target(
    tmp_path: Path, mutation: str
) -> None:
    """Bắt manifest không còn là tập đúng 15 target canonical."""
    fx = _fixture(tmp_path)
    assert _run(fx, "stage").returncode == 0
    assert _run(fx, "backup").returncode == 0
    assert _run(fx, "install").returncode == 0
    path = fx["backup"] / "installation-manifest.json"
    manifest = json.loads(path.read_text(encoding="utf-8"))
    if mutation == "missing":
        manifest["files"].pop()
    else:
        manifest["files"].append(
            {
                "relative_path": "Assets/Resources/res/x4/mainimage/extra.png",
                "installed_sha256": "0" * 64,
                "size": [1, 1],
            }
        )
    path.write_text(json.dumps(manifest), encoding="utf-8")

    result = _run(fx, "verify")

    assert result.returncode == 2
    assert "UI-DOT4-INSTALLED-TARGETS" in result.stdout


def test_backup_manifest_phai_pin_dung_unity_root_tuyet_doi(tmp_path: Path) -> None:
    """Bắt dùng backup hợp lệ về byte nhưng thuộc snapshot/project khác."""
    fx = _fixture(tmp_path)
    assert _run(fx, "stage").returncode == 0
    assert _run(fx, "backup").returncode == 0
    path = fx["backup"] / "backup-manifest.json"
    manifest = json.loads(path.read_text(encoding="utf-8"))
    manifest["unity_root"] = str((tmp_path / "unity-khac").resolve())
    path.write_text(json.dumps(manifest), encoding="utf-8")

    result = _run(fx, "verify")

    assert result.returncode == 2
    assert "UI-DOT4-BACKUP-UNITY-ROOT" in result.stdout


def test_rollback_phuc_hoi_dung_15_target(tmp_path: Path) -> None:
    """Bắt rollback thiếu hành vi khôi phục byte cũ sau một install hợp lệ."""
    fx = _fixture(tmp_path)
    original = {
        path.relative_to(fx["unity"]): _sha(path)
        for path in fx["unity"].rglob("*.png")
    }
    assert _run(fx, "stage").returncode == 0
    assert _run(fx, "backup").returncode == 0
    assert _run(fx, "install").returncode == 0

    result = _run(fx, "rollback")

    assert result.returncode == 0, result.stdout + result.stderr
    assert "UI-DOT4-ROLLED-BACK count=15" in result.stdout
    assert original == {
        path.relative_to(fx["unity"]): _sha(path)
        for path in fx["unity"].rglob("*.png")
    }


def test_rollback_tu_choi_unity_play_va_backup_hong(tmp_path: Path) -> None:
    """Bắt rollback ghi khi Unity Play hoặc khi bản phục hồi sai SHA."""
    fx = _fixture(tmp_path)
    assert _run(fx, "backup").returncode == 0
    state = json.loads(fx["state"].read_text(encoding="utf-8"))
    state["is_playing"] = True
    fx["state"].write_text(json.dumps(state), encoding="utf-8")

    playing = _run(fx, "rollback")

    assert playing.returncode == 2
    assert "UI-DOT4-UNITY-PLAYING" in playing.stdout

    state["is_playing"] = False
    fx["state"].write_text(json.dumps(state), encoding="utf-8")
    backup_file = next((fx["backup"] / "Assets").rglob("*.png"))
    with Image.open(backup_file).convert("RGBA") as image:
        image.putpixel((0, 0), (99, 88, 77, 255))
        image.save(backup_file)

    corrupt = _run(fx, "rollback")

    assert corrupt.returncode == 2
    assert "UI-DOT4-BACKUP-SHA" in corrupt.stdout


def test_backup_stage_install_dung_15_target_va_khong_tao_x1(tmp_path: Path) -> None:
    """Khóa đúng ba asset logic thành 15 file runtime x2/x3/x4."""
    fx = _fixture(tmp_path)
    original = {
        p.relative_to(fx["unity"]): _sha(p)
        for p in fx["unity"].rglob("*.png")
    }

    staged = _run(fx, "stage")
    backed_up = _run(fx, "backup")
    installed = _run(fx, "install")

    assert staged.returncode == 0, staged.stdout + staged.stderr
    assert backed_up.returncode == 0, backed_up.stdout + backed_up.stderr
    assert installed.returncode == 0, installed.stdout + installed.stderr
    assert "UI-DOT4-INSTALLED count=15" in installed.stdout
    assert len(list(fx["staging"].rglob("*.png"))) == 15
    assert not (fx["unity"] / "Assets" / "Resources" / "res" / "x1" / "mainimage").exists()

    manifest = json.loads((fx["backup"] / "backup-manifest.json").read_text(encoding="utf-8"))
    assert len(manifest["files"]) == 15
    for item in manifest["files"]:
        relative = Path(item["relative_path"])
        assert item["sha256"] == original[relative]
        assert _sha(fx["backup"] / relative) == original[relative]

    for level in ("x2", "x3", "x4"):
        runtime = fx["unity"] / "Assets" / "Resources" / "res" / level / "mainimage"
        with Image.open(runtime / "myTexture2dimgPopup.png") as popup:
            assert popup.size == (round(4 * ZOOMS[level]), round(32 * ZOOMS[level]))
        for name in ("btn0left.png", "btn0mid.png", "btn0right.png"):
            with Image.open(runtime / name) as button_piece:
                assert button_piece.size == (round(4 * ZOOMS[level]), round(8 * ZOOMS[level]))


# --- Review round 2/5: không bao giờ chép đè ảnh lạ đang nằm trong Unity ---


def _snapshot(root: Path) -> dict[Path, str]:
    return {p.relative_to(root): _sha(p) for p in root.rglob("*.png")}


def _sua_pixel(path: Path, color: tuple[int, int, int, int]) -> None:
    with Image.open(path).convert("RGBA") as image:
        image.putpixel((0, 0), color)
        image.save(path)


def test_rollback_tu_choi_khi_target_bi_sua_sau_install(tmp_path: Path) -> None:
    """Bắt rollback đè mất ảnh người khác vẽ lại trong Unity sau khi install."""
    fx = _fixture(tmp_path)
    assert _run(fx, "stage").returncode == 0
    assert _run(fx, "backup").returncode == 0
    assert _run(fx, "install").returncode == 0
    _sua_pixel(fx["unity"] / "Assets/Resources/res/x2/mainimage/btn0left.png", (5, 66, 7, 255))
    before = _snapshot(fx["unity"])

    result = _run(fx, "rollback")

    assert result.returncode == 2
    assert "UI-DOT4-TARGET-UNKNOWN" in result.stdout
    assert before == _snapshot(fx["unity"])


def test_install_tu_choi_khi_target_khong_khop_backup_hay_staged(tmp_path: Path) -> None:
    """Bắt install đè ảnh đã bị đổi sau lúc backup (backup không còn cứu được)."""
    fx = _fixture(tmp_path)
    assert _run(fx, "stage").returncode == 0
    assert _run(fx, "backup").returncode == 0
    _sua_pixel(fx["unity"] / "Assets/Resources/res/x3/mainimage/myTexture2dpanel.png", (9, 9, 9, 255))
    before = _snapshot(fx["unity"])

    result = _run(fx, "install")

    assert result.returncode == 2
    assert "UI-DOT4-TARGET-UNKNOWN" in result.stdout
    assert before == _snapshot(fx["unity"])


def test_install_va_rollback_lap_lai_van_dung(tmp_path: Path) -> None:
    """Cổng mới vẫn cho install/rollback chạy lại (idempotent) trên trạng thái đã biết."""
    fx = _fixture(tmp_path)
    original = _snapshot(fx["unity"])
    assert _run(fx, "stage").returncode == 0
    assert _run(fx, "backup").returncode == 0
    for _ in range(2):
        installed = _run(fx, "install")
        assert installed.returncode == 0, installed.stdout
    for _ in range(2):
        rolled = _run(fx, "rollback")
        assert rolled.returncode == 0, rolled.stdout
    assert original == _snapshot(fx["unity"])


def test_backup_moi_tu_choi_khi_unity_da_mang_ban_lap(tmp_path: Path) -> None:
    """Bắt backup mới chụp nhầm ảnh UI mới làm 'bản gốc' (rollback về sau vô dụng)."""
    fx = _fixture(tmp_path)
    assert _run(fx, "stage").returncode == 0
    assert _run(fx, "backup").returncode == 0
    assert _run(fx, "install").returncode == 0
    fx["backup"] = tmp_path / "backup-moi"

    result = _run(fx, "backup")

    assert result.returncode == 2
    assert "UI-DOT4-BACKUP-ALREADY-INSTALLED" in result.stdout
    assert not (fx["backup"] / "backup-manifest.json").exists()


def test_install_kiem_zoom_voi_nguon_canonical(tmp_path: Path) -> None:
    """Bắt sửa tay cả zoom lẫn staging cho khớp nhau rồi install vẫn lắp."""
    fx = _fixture(tmp_path)
    assert _run(fx, "stage").returncode == 0
    assert _run(fx, "backup").returncode == 0
    _sua_pixel(fx["zoom"] / "x2" / "ui_hud_khung_trai_x2.png", (255, 0, 255, 255))
    _sua_pixel(fx["staging"] / "Assets/Resources/res/x2/mainimage/myTexture2dpanel.png", (255, 0, 255, 255))
    before = _snapshot(fx["unity"])

    result = _run(fx, "install")

    assert result.returncode == 2
    assert "UI-DOT4-ZOOM-CONTENT" in result.stdout
    assert before == _snapshot(fx["unity"])


def test_contract_tu_viet_chi_dung_duoc_trong_test_mode(tmp_path: Path) -> None:
    """Bắt chế độ thật nhận --contract tự viết để né khóa SHA nguồn/unity_root."""
    fx = _fixture(tmp_path)
    state = json.loads(fx["state"].read_text(encoding="utf-8"))

    result = _run_live(
        fx,
        "backup",
        {"success": True, "data": {"result": "UI_DOT4_STATE=" + json.dumps(state)}},
        test_mode=False,
    )

    assert result.returncode == 2
    assert "UI-DOT4-CONTRACT-TEST-ONLY" in result.stdout
    assert not fx["backup"].exists()


def test_contract_unity_root_khac_bi_tu_choi(tmp_path: Path) -> None:
    """Chạy qua nhánh khóa unity_root của contract (trước chưa test nào chạm)."""
    fx = _fixture(tmp_path)
    contract = json.loads(fx["contract"].read_text(encoding="utf-8"))
    contract["unity_root"] = str((tmp_path / "unity-khac").resolve())
    fx["contract"].write_text(json.dumps(contract), encoding="utf-8")

    result = _run(fx, "backup")

    assert result.returncode == 2
    assert "UI-DOT4-UNITY-ROOT" in result.stdout
    assert not fx["backup"].exists()


def test_install_tu_choi_khi_unity_dang_play(tmp_path: Path) -> None:
    """Cổng Play phải chặn cả install chứ không chỉ backup."""
    fx = _fixture(tmp_path)
    assert _run(fx, "stage").returncode == 0
    assert _run(fx, "backup").returncode == 0
    state = json.loads(fx["state"].read_text(encoding="utf-8"))
    state["is_playing"] = True
    fx["state"].write_text(json.dumps(state), encoding="utf-8")
    before = _snapshot(fx["unity"])

    result = _run(fx, "install")

    assert result.returncode == 2
    assert "UI-DOT4-UNITY-PLAYING" in result.stdout
    assert before == _snapshot(fx["unity"])


# --- Review round 3/5: rollback phải cứu được install bị gián đoạn ---


def test_rollback_cuu_duoc_install_bi_gian_doan(tmp_path: Path) -> None:
    """Install chết sau vài file, chưa kịp ghi installation-manifest: rollback vẫn phải về đúng byte gốc."""
    fx = _fixture(tmp_path)
    original = _snapshot(fx["unity"])
    assert _run(fx, "stage").returncode == 0
    assert _run(fx, "backup").returncode == 0
    for relative in (
        "Assets/Resources/res/x2/mainimage/myTexture2dpanel.png",
        "Assets/Resources/res/x3/mainimage/btn0mid.png",
    ):
        (fx["unity"] / relative).write_bytes((fx["staging"] / relative).read_bytes())
    assert not (fx["backup"] / "installation-manifest.json").exists()

    result = _run(fx, "rollback")

    assert result.returncode == 0, result.stdout + result.stderr
    assert original == _snapshot(fx["unity"])


# --- Review round 4/5: rollback chỉ tin staging hợp lệ; không phụ thuộc ảnh nguồn ---


def test_rollback_khong_tin_staging_tro_vao_chinh_unity(tmp_path: Path) -> None:
    """Gõ nhầm --staging-root = project Unity thì ảnh lạ tự 'khớp staged' — phải vẫn bị chặn."""
    fx = _fixture(tmp_path)
    assert _run(fx, "stage").returncode == 0
    assert _run(fx, "backup").returncode == 0
    assert _run(fx, "install").returncode == 0
    _sua_pixel(fx["unity"] / "Assets/Resources/res/x2/mainimage/btn0left.png", (5, 66, 7, 255))
    before = _snapshot(fx["unity"])
    fx["staging"] = fx["unity"]

    result = _run(fx, "rollback")

    assert result.returncode == 2
    assert "UI-DOT4-TARGET-UNKNOWN" in result.stdout
    assert before == _snapshot(fx["unity"])


def test_rollback_khong_tin_staging_sai_noi_dung(tmp_path: Path) -> None:
    """Staging bị sửa tay cho trùng ảnh lạ trong Unity: rollback không được coi đó là bản đã biết."""
    fx = _fixture(tmp_path)
    assert _run(fx, "stage").returncode == 0
    assert _run(fx, "backup").returncode == 0
    relative = "Assets/Resources/res/x2/mainimage/btn0left.png"
    _sua_pixel(fx["unity"] / relative, (5, 66, 7, 255))
    (fx["staging"] / relative).write_bytes((fx["unity"] / relative).read_bytes())
    before = _snapshot(fx["unity"])

    result = _run(fx, "rollback")

    assert result.returncode == 2
    assert "UI-DOT4-TARGET-UNKNOWN" in result.stdout
    assert before == _snapshot(fx["unity"])


def test_rollback_van_chay_khi_anh_nguon_da_doi(tmp_path: Path) -> None:
    """Họa sĩ sửa ảnh nguồn sau khi lắp: đường cứu hộ rollback không được chết theo SOURCE-SHA."""
    fx = _fixture(tmp_path)
    original = _snapshot(fx["unity"])
    assert _run(fx, "stage").returncode == 0
    assert _run(fx, "backup").returncode == 0
    assert _run(fx, "install").returncode == 0
    _png(fx["source"] / "ui_hud_khung_trai_x4.png", (12, 8), (99, 40, 20, 255))

    result = _run(fx, "rollback")

    assert result.returncode == 0, result.stdout + result.stderr
    assert original == _snapshot(fx["unity"])


def test_rollback_van_chay_khi_thu_muc_zoom_mat(tmp_path: Path) -> None:
    """Review round 5/5: zoom thiếu/hỏng chỉ làm staging mất tin cậy, không được làm rollback văng lỗi."""
    import shutil

    fx = _fixture(tmp_path)
    original = _snapshot(fx["unity"])
    assert _run(fx, "stage").returncode == 0
    assert _run(fx, "backup").returncode == 0
    assert _run(fx, "install").returncode == 0
    shutil.rmtree(fx["zoom"] / "x2")

    result = _run(fx, "rollback")

    assert result.returncode == 0, result.stdout + result.stderr
    assert original == _snapshot(fx["unity"])
