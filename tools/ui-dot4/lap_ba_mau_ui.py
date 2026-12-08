# -*- coding: utf-8 -*-
"""Lắp thử đúng ba mẫu UI Đợt 4, có cổng Unity và backup phục hồi được."""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

from PIL import Image


class PreflightError(RuntimeError):
    pass


DEFAULT_CONTRACT = {
    "unity_root": r"D:\NRO_Project",
    "sources": {
        "ui_hud_khung_trai_x4.png": {
            "size": [620, 164],
            "sha256": "1eb658cc3bffeb74e2105efe178f5950db865b3d8949dfcbf98837156cec13fd",
        },
        "ui_khung_popup_9o_x4.png": {
            "size": [40, 320],
            "sha256": "0fc7659d319bb756ba954a51dae9b570bef171b24bfe8f4cd457be2d9e6bc2e6",
        },
        "ui_nut_thuong_3manh_x4.png": {
            "size": [120, 96],
            "sha256": "15edc2e5ebf57e29e05b0276d1d5cacea14952c1abb74103f0275c7228638d6c",
        },
    },
}

RATIOS = {"x1": 0.25, "x2": 0.5, "x3": 0.75, "x4": 1.0}
RUNTIME_LEVELS = ("x2", "x3", "x4")
HUD_SOURCE = "ui_hud_khung_trai_x4.png"
POPUP_SOURCE = "ui_khung_popup_9o_x4.png"
BUTTON_SOURCE = "ui_nut_thuong_3manh_x4.png"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def image_size(path: Path) -> tuple[int, int]:
    try:
        with Image.open(path) as image:
            return image.size
    except Exception as error:
        raise PreflightError(f"UI-DOT4-PNG-INVALID {path}: {error}") from error


def scaled(size: list[int], level: str) -> tuple[int, int]:
    ratio = RATIOS[level]
    return round(size[0] * ratio), round(size[1] * ratio)


def zoom_name(source_name: str, level: str) -> str:
    return source_name.removesuffix("_x4.png") + f"_{level}.png"


def target_paths(unity_root: Path) -> list[Path]:
    names = (
        "myTexture2dpanel.png",
        "myTexture2dimgPopup.png",
        "btn0left.png",
        "btn0mid.png",
        "btn0right.png",
    )
    return [
        unity_root / "Assets" / "Resources" / "res" / level / "mainimage" / name
        for level in RUNTIME_LEVELS
        for name in names
    ]


def load_contract(path: Path | None, test_mode: bool = False) -> dict:
    if path is None:
        return DEFAULT_CONTRACT
    if not test_mode:
        # Contract tự viết né được khóa SHA nguồn + unity_root: chỉ cho fixture test.
        raise PreflightError("UI-DOT4-CONTRACT-TEST-ONLY")
    try:
        contract = json.loads(path.read_text(encoding="utf-8"))
    except Exception as error:
        raise PreflightError(f"UI-DOT4-CONTRACT-INVALID {path}: {error}") from error
    if not isinstance(contract.get("sources"), dict):
        raise PreflightError("UI-DOT4-CONTRACT-INVALID thieu sources")
    return contract


def verify_sources(source_root: Path, contract: dict) -> None:
    for name, expected in contract["sources"].items():
        path = source_root / name
        if not path.is_file():
            raise PreflightError(f"UI-DOT4-SOURCE-MISSING {path}")
        actual_size = image_size(path)
        if actual_size != tuple(expected["size"]):
            raise PreflightError(
                f"UI-DOT4-SOURCE-SIZE {name} actual={actual_size} expected={tuple(expected['size'])}"
            )
        actual_sha = sha256(path)
        if actual_sha != expected["sha256"]:
            raise PreflightError(
                f"UI-DOT4-SOURCE-SHA {name} actual={actual_sha} expected={expected['sha256']}"
            )


def load_unity_state(args: argparse.Namespace) -> dict:
    if args.unity_state_file:
        if not args.test_mode or args.contract is None:
            raise PreflightError("UI-DOT4-UNITY-STATE-TEST-ONLY")
        try:
            return json.loads(args.unity_state_file.read_text(encoding="utf-8"))
        except Exception as error:
            raise PreflightError(f"UI-DOT4-UNITY-STATE-INVALID: {error}") from error
    if not args.unity_bridge or not args.unity_state_code:
        raise PreflightError("UI-DOT4-UNITY-STATE-MISSING")
    result = subprocess.run(
        [sys.executable, str(args.unity_bridge), "--code", str(args.unity_state_code)],
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        check=False,
        timeout=140,
    )
    if result.returncode != 0:
        raise PreflightError(
            f"UI-DOT4-UNITY-MCP-UNAVAILABLE exit={result.returncode} {result.stdout}{result.stderr}"
        )
    marker = "UI_DOT4_STATE="
    try:
        envelope = json.loads(result.stdout)
    except json.JSONDecodeError as error:
        raise PreflightError("UI-DOT4-UNITY-MCP-ENVELOPE invalid-json") from error
    data = envelope.get("data") if isinstance(envelope, dict) else None
    if (
        not isinstance(envelope, dict)
        or envelope.get("success") is not True
        or not isinstance(data, dict)
        or type(data.get("result")) is not str
    ):
        raise PreflightError("UI-DOT4-UNITY-MCP-ENVELOPE invalid-shape-or-success")
    mcp_text = data["result"]
    if not mcp_text.startswith(marker):
        raise PreflightError("UI-DOT4-UNITY-STATE-INVALID marker")
    raw = mcp_text[len(marker) :]
    try:
        state, end = json.JSONDecoder().raw_decode(raw)
    except json.JSONDecodeError as error:
        raise PreflightError("UI-DOT4-UNITY-STATE-INVALID json") from error
    if raw[end:] or not isinstance(state, dict):
        raise PreflightError("UI-DOT4-UNITY-STATE-INVALID trailing-or-shape")
    return state


def verify_unity_state(unity_root: Path, state: dict, contract: dict) -> None:
    flags = (
        "is_playing",
        "is_playing_or_will_change",
        "is_compiling",
        "is_updating",
    )
    if not isinstance(state, dict) or any(type(state.get(flag)) is not bool for flag in flags):
        raise PreflightError("UI-DOT4-UNITY-STATE-FLAGS require-four-bools")
    if state.get("is_playing") or state.get("is_playing_or_will_change"):
        raise PreflightError("UI-DOT4-UNITY-PLAYING")
    if state.get("is_compiling") or state.get("is_updating"):
        raise PreflightError("UI-DOT4-UNITY-IMPORT-LOCKED")
    expected_data = (unity_root / "Assets").resolve()
    try:
        actual_data = Path(state["data_path"]).resolve()
    except Exception as error:
        raise PreflightError("UI-DOT4-UNITY-STATE-INVALID thieu data_path") from error
    if actual_data != expected_data:
        raise PreflightError(
            f"UI-DOT4-UNITY-PROJECT actual={actual_data} expected={expected_data}"
        )
    pinned_root = contract.get("unity_root")
    if pinned_root and unity_root.resolve() != Path(pinned_root).resolve():
        raise PreflightError(
            f"UI-DOT4-UNITY-ROOT actual={unity_root.resolve()} expected={Path(pinned_root).resolve()}"
        )


def transformed_source(source_path: Path, wanted: tuple[int, int]) -> Image.Image:
    with Image.open(source_path) as source:
        return (
            source.convert("RGBA")
            .convert("RGBa")
            .resize(wanted, Image.Resampling.LANCZOS)
            .convert("RGBA")
        )


def same_pixels(path: Path, expected: Image.Image) -> bool:
    try:
        with Image.open(path).convert("RGBA") as actual:
            return actual.size == expected.size and actual.tobytes() == expected.tobytes()
    except Exception as error:
        raise PreflightError(f"UI-DOT4-PNG-INVALID {path}: {error}") from error


def verify_zoom_outputs(source_root: Path, zoom_root: Path, contract: dict) -> None:
    for name, expected in contract["sources"].items():
        for level in RATIOS:
            path = zoom_root / level / zoom_name(name, level)
            if not path.is_file():
                raise PreflightError(f"UI-DOT4-ZOOM-MISSING {path}")
            actual = image_size(path)
            wanted = scaled(expected["size"], level)
            if actual != wanted:
                raise PreflightError(
                    f"UI-DOT4-ZOOM-SIZE {path.name} actual={actual} expected={wanted}"
                )
            transformed = transformed_source(source_root / name, wanted)
            if not same_pixels(path, transformed):
                raise PreflightError(f"UI-DOT4-ZOOM-CONTENT {path}")


def stage_outputs(
    source_root: Path, zoom_root: Path, staging_root: Path, contract: dict
) -> None:
    verify_zoom_outputs(source_root, zoom_root, contract)
    for level in RUNTIME_LEVELS:
        output = staging_root / "Assets" / "Resources" / "res" / level / "mainimage"
        output.mkdir(parents=True, exist_ok=True)

        shutil.copy2(
            zoom_root / level / zoom_name(HUD_SOURCE, level),
            output / "myTexture2dpanel.png",
        )

        popup_path = zoom_root / level / zoom_name(POPUP_SOURCE, level)
        with Image.open(popup_path).convert("RGBA") as popup:
            cell_height = popup.height // 8
            if cell_height * 8 != popup.height:
                raise PreflightError(f"UI-DOT4-POPUP-SLICE {popup_path}")
            rebuilt = Image.new("RGBA", popup.size)
            for index in range(8):
                top = index * cell_height
                rebuilt.paste(popup.crop((0, top, popup.width, top + cell_height)), (0, top))
            rebuilt.save(output / "myTexture2dimgPopup.png", "PNG", optimize=True)

        button_path = zoom_root / level / zoom_name(BUTTON_SOURCE, level)
        with Image.open(button_path).convert("RGBA") as button:
            piece_width = button.width // 3
            if piece_width * 3 != button.width:
                raise PreflightError(f"UI-DOT4-BUTTON-SLICE {button_path}")
            for index, name in enumerate(("btn0left.png", "btn0mid.png", "btn0right.png")):
                left = index * piece_width
                button.crop((left, 0, left + piece_width, button.height)).save(
                    output / name, "PNG", optimize=True
                )
    verify_staging(staging_root, zoom_root, contract)
    print("UI-DOT4-STAGED count=15")


def relative_target(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def verify_staging(staging_root: Path, zoom_root: Path, contract: dict) -> None:
    expected_sizes = {}
    for level in RUNTIME_LEVELS:
        expected_sizes[level, "myTexture2dpanel.png"] = scaled(
            contract["sources"][HUD_SOURCE]["size"], level
        )
        expected_sizes[level, "myTexture2dimgPopup.png"] = scaled(
            contract["sources"][POPUP_SOURCE]["size"], level
        )
        button_full = scaled(contract["sources"][BUTTON_SOURCE]["size"], level)
        for name in ("btn0left.png", "btn0mid.png", "btn0right.png"):
            expected_sizes[level, name] = (button_full[0] // 3, button_full[1])
    files = sorted(staging_root.rglob("*.png"))
    if len(files) != 15:
        raise PreflightError(f"UI-DOT4-STAGING-COUNT actual={len(files)} expected=15")
    for (level, name), wanted in expected_sizes.items():
        path = staging_root / "Assets" / "Resources" / "res" / level / "mainimage" / name
        if not path.is_file():
            raise PreflightError(f"UI-DOT4-STAGING-MISSING {path}")
        if image_size(path) != wanted:
            raise PreflightError(
                f"UI-DOT4-STAGING-SIZE {path} actual={image_size(path)} expected={wanted}"
            )
        if name == "myTexture2dpanel.png":
            source = zoom_root / level / zoom_name(HUD_SOURCE, level)
            with Image.open(source).convert("RGBA") as expected:
                if not same_pixels(path, expected):
                    raise PreflightError(f"UI-DOT4-STAGING-CONTENT {path}")
        elif name == "myTexture2dimgPopup.png":
            source = zoom_root / level / zoom_name(POPUP_SOURCE, level)
            with Image.open(source).convert("RGBA") as expected:
                if not same_pixels(path, expected):
                    raise PreflightError(f"UI-DOT4-STAGING-CONTENT {path}")
        else:
            source = zoom_root / level / zoom_name(BUTTON_SOURCE, level)
            index = {"btn0left.png": 0, "btn0mid.png": 1, "btn0right.png": 2}[name]
            with Image.open(source).convert("RGBA") as button:
                piece_width = button.width // 3
                expected = button.crop(
                    (index * piece_width, 0, (index + 1) * piece_width, button.height)
                )
                if not same_pixels(path, expected):
                    raise PreflightError(f"UI-DOT4-STAGING-CONTENT {path}")


def guard_targets(unity_root: Path, allowed: dict[str, set[str]]) -> None:
    """Chặn ghi nếu bất kỳ target nào đang mang ảnh lạ (người khác đã sửa) — kiểm hết trước khi chép file đầu tiên."""
    for target in target_paths(unity_root):
        relative = relative_target(target, unity_root)
        if not target.is_file() or sha256(target) not in allowed[relative]:
            raise PreflightError(f"UI-DOT4-TARGET-UNKNOWN {relative}")


def create_backup(unity_root: Path, backup_root: Path, staging_root: Path) -> None:
    targets = target_paths(unity_root)
    missing = [path for path in targets if not path.is_file()]
    if missing:
        raise PreflightError("UI-DOT4-TARGET-MISSING " + ", ".join(map(str, missing)))
    manifest_path = backup_root / "backup-manifest.json"
    if manifest_path.exists():
        verify_backup(unity_root, backup_root)
        print("UI-DOT4-BACKUP-VERIFIED count=15 existing=True")
        return
    for target in targets:
        staged = staging_root / target.relative_to(unity_root)
        if staged.is_file() and sha256(staged) == sha256(target):
            # Unity đã mang bản sắp lắp: chụp nó làm "bản gốc" thì rollback vô dụng.
            raise PreflightError(f"UI-DOT4-BACKUP-ALREADY-INSTALLED {relative_target(target, unity_root)}")
    files = []
    for target in targets:
        relative = target.relative_to(unity_root)
        backup = backup_root / relative
        if backup.exists():
            raise PreflightError(f"UI-DOT4-BACKUP-UNTRACKED {backup}")
        backup.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(target, backup)
        files.append(
            {
                "relative_path": relative.as_posix(),
                "sha256": sha256(target),
                "size": list(image_size(target)),
            }
        )
    manifest = {
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "unity_root": str(unity_root.resolve()),
        "files": files,
    }
    backup_root.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    verify_backup(unity_root, backup_root)
    print("UI-DOT4-BACKUP-CREATED count=15")


def verify_backup(unity_root: Path, backup_root: Path) -> dict:
    manifest_path = backup_root / "backup-manifest.json"
    if not manifest_path.is_file():
        raise PreflightError("UI-DOT4-BACKUP-MISSING manifest")
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except Exception as error:
        raise PreflightError(f"UI-DOT4-BACKUP-INVALID {error}") from error
    pinned_root = manifest.get("unity_root")
    if (
        type(pinned_root) is not str
        or not Path(pinned_root).is_absolute()
        or Path(pinned_root).resolve() != unity_root.resolve()
    ):
        raise PreflightError("UI-DOT4-BACKUP-UNITY-ROOT")
    expected = {relative_target(path, unity_root) for path in target_paths(unity_root)}
    file_items = manifest.get("files")
    if not isinstance(file_items, list) or not all(isinstance(item, dict) for item in file_items):
        raise PreflightError("UI-DOT4-BACKUP-INVALID files")
    records = {item.get("relative_path"): item for item in file_items}
    if len(file_items) != len(expected) or set(records) != expected:
        raise PreflightError(
            f"UI-DOT4-BACKUP-MISSING expected={len(expected)} actual={len(file_items)}"
        )
    for relative, item in records.items():
        backup = backup_root / Path(relative)
        if not backup.is_file() or sha256(backup) != item.get("sha256"):
            raise PreflightError(f"UI-DOT4-BACKUP-SHA {relative}")
        if list(image_size(backup)) != item.get("size"):
            raise PreflightError(f"UI-DOT4-BACKUP-SIZE {relative}")
    return manifest


def verify_installation(
    unity_root: Path, backup_root: Path, staging_root: Path
) -> dict:
    manifest_path = backup_root / "installation-manifest.json"
    if not manifest_path.is_file():
        raise PreflightError("UI-DOT4-INSTALLED-MISSING manifest")
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except Exception as error:
        raise PreflightError(f"UI-DOT4-INSTALLED-INVALID {error}") from error
    pinned_root = manifest.get("unity_root")
    if (
        type(pinned_root) is not str
        or not Path(pinned_root).is_absolute()
        or Path(pinned_root).resolve() != unity_root.resolve()
    ):
        raise PreflightError("UI-DOT4-INSTALLED-UNITY-ROOT")
    expected = {relative_target(path, unity_root) for path in target_paths(unity_root)}
    file_items = manifest.get("files")
    if not isinstance(file_items, list) or not all(isinstance(item, dict) for item in file_items):
        raise PreflightError("UI-DOT4-INSTALLED-INVALID files")
    records = {item.get("relative_path"): item for item in file_items}
    if len(file_items) != len(expected) or set(records) != expected:
        raise PreflightError("UI-DOT4-INSTALLED-TARGETS")
    backup = verify_backup(unity_root, backup_root)
    backup_records = {item["relative_path"]: item for item in backup["files"]}
    for relative, item in records.items():
        target = unity_root / Path(relative)
        staged = staging_root / Path(relative)
        if not target.is_file():
            raise PreflightError(f"UI-DOT4-INSTALLED-MISSING {relative}")
        actual_sha = sha256(target)
        if actual_sha != item.get("installed_sha256") or actual_sha != sha256(staged):
            raise PreflightError(f"UI-DOT4-INSTALLED-SHA {relative}")
        actual_size = list(image_size(target))
        if actual_size != item.get("size") or actual_size != list(image_size(staged)):
            raise PreflightError(f"UI-DOT4-INSTALLED-SIZE {relative}")
        if item.get("backup_sha256") != backup_records[relative].get("sha256"):
            raise PreflightError(f"UI-DOT4-INSTALLED-BACKUP-SHA {relative}")
    return manifest


def install(
    unity_root: Path,
    backup_root: Path,
    staging_root: Path,
    source_root: Path,
    zoom_root: Path,
    contract: dict,
) -> None:
    backup = verify_backup(unity_root, backup_root)
    verify_zoom_outputs(source_root, zoom_root, contract)
    verify_staging(staging_root, zoom_root, contract)
    backup_records = {item["relative_path"]: item for item in backup["files"]}
    guard_targets(
        unity_root,
        {
            relative: {item["sha256"], sha256(staging_root / Path(relative))}
            for relative, item in backup_records.items()
        },
    )
    installed = []
    for target in target_paths(unity_root):
        relative = target.relative_to(unity_root)
        source = staging_root / relative
        shutil.copy2(source, target)
        installed.append(
            {
                "relative_path": relative.as_posix(),
                "backup_sha256": backup_records[relative.as_posix()]["sha256"],
                "installed_sha256": sha256(target),
                "size": list(image_size(target)),
            }
        )
    (backup_root / "installation-manifest.json").write_text(
        json.dumps(
            {
                "installed_at_utc": datetime.now(timezone.utc).isoformat(),
                "unity_root": str(unity_root.resolve()),
                "files": installed,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    verify_installation(unity_root, backup_root, staging_root)
    print("UI-DOT4-INSTALLED count=15")


def trusted_staging(staging_root: Path, zoom_root: Path, contract: dict) -> bool:
    """Staging chỉ là 'trạng thái đã biết' khi khớp từng pixel với zoom (trỏ nhầm vào Unity có ảnh lạ thì trượt)."""
    try:
        verify_staging(staging_root, zoom_root, contract)
    except (PreflightError, OSError):  # OSError gồm cả file zoom thiếu và PIL.UnidentifiedImageError
        return False
    return True


def rollback(
    unity_root: Path, backup_root: Path, staging_root: Path, zoom_root: Path, contract: dict
) -> None:
    backup = verify_backup(unity_root, backup_root)
    records = {item["relative_path"]: item for item in backup["files"]}
    allowed = {relative: {item["sha256"]} for relative, item in records.items()}
    # Install chết giữa chừng (chưa ghi installation-manifest) để lại vài file bản staged: vẫn là trạng thái đã biết.
    if trusted_staging(staging_root, zoom_root, contract):
        for relative in allowed:
            allowed[relative].add(sha256(staging_root / Path(relative)))
    installed_path = backup_root / "installation-manifest.json"
    if installed_path.is_file():
        try:
            installed = json.loads(installed_path.read_text(encoding="utf-8"))["files"]
            for item in installed:
                allowed[item["relative_path"]].add(item["installed_sha256"])
        except Exception as error:
            raise PreflightError(f"UI-DOT4-INSTALLED-INVALID {error}") from error
    guard_targets(unity_root, allowed)
    for target in target_paths(unity_root):
        relative = relative_target(target, unity_root)
        shutil.copy2(backup_root / Path(relative), target)
    for target in target_paths(unity_root):
        relative = relative_target(target, unity_root)
        item = records[relative]
        if sha256(target) != item["sha256"]:
            raise PreflightError(f"UI-DOT4-ROLLBACK-SHA {relative}")
        if list(image_size(target)) != item["size"]:
            raise PreflightError(f"UI-DOT4-ROLLBACK-SIZE {relative}")
    print("UI-DOT4-ROLLED-BACK count=15")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=("stage", "backup", "install", "verify", "rollback"))
    parser.add_argument("--source-root", type=Path, required=True)
    parser.add_argument("--zoom-root", type=Path, required=True)
    parser.add_argument("--unity-root", type=Path, required=True)
    parser.add_argument("--backup-root", type=Path, required=True)
    parser.add_argument("--staging-root", type=Path, required=True)
    parser.add_argument("--contract", type=Path)
    parser.add_argument("--unity-state-file", type=Path)
    parser.add_argument("--test-mode", action="store_true")
    parser.add_argument("--unity-bridge", type=Path)
    parser.add_argument("--unity-state-code", type=Path)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        contract = load_contract(args.contract, args.test_mode)
        if args.action != "rollback":
            # Rollback chỉ chép lại byte backup: ảnh nguồn đổi không được khóa đường cứu hộ.
            verify_sources(args.source_root, contract)
        if args.action == "stage":
            stage_outputs(args.source_root, args.zoom_root, args.staging_root, contract)
            return 0
        state = load_unity_state(args)
        verify_unity_state(args.unity_root, state, contract)
        if args.action == "backup":
            create_backup(args.unity_root, args.backup_root, args.staging_root)
        elif args.action == "install":
            install(
                args.unity_root,
                args.backup_root,
                args.staging_root,
                args.source_root,
                args.zoom_root,
                contract,
            )
        elif args.action == "rollback":
            rollback(
                args.unity_root, args.backup_root, args.staging_root, args.zoom_root, contract
            )
        else:
            verify_zoom_outputs(args.source_root, args.zoom_root, contract)
            verify_staging(args.staging_root, args.zoom_root, contract)
            verify_backup(args.unity_root, args.backup_root)
            verify_installation(args.unity_root, args.backup_root, args.staging_root)
            print("UI-DOT4-VERIFIED count=15")
        return 0
    except (PreflightError, subprocess.TimeoutExpired) as error:
        print(error)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
