#!/usr/bin/env python3
"""按 CHECKSUMS.sha256 校验插件包 —— 少文件、多文件、内容变了都要报出来。

⚠️ 判据落在**三个方向**，缺一不可：
    缺失   清单里有、包里没有
    多余   包里有、清单里没有（最容易漏，也是被塞东西的入口）
    不符   两边都有但哈希对不上

只查其中一个方向的校验器会给出虚假的安全感。
"""
from __future__ import annotations

import hashlib
import sys
from pathlib import Path

PLUGIN_ROOT = Path(__file__).resolve().parents[1]
CHECKSUM_FILE = PLUGIN_ROOT / "CHECKSUMS.sha256"
IGNORED_NAMES = {".DS_Store"}
# ⚠️ 安装后的插件缓存里会出现运行时产物（`.in_use/<pid>` 是 Claude Code 的进程锁）。
#    它们不属于分发包 —— 不忽略的话，用户装完自查会看到「多余」而误以为包被篡改。
#    **误报会毁掉判据的可信度**，比漏报更伤。
IGNORED_DIRS = {".in_use", "__pycache__", ".git"}


def package_files() -> set[str]:
    files: set[str] = set()
    for path in PLUGIN_ROOT.rglob("*"):
        if not path.is_file() or path == CHECKSUM_FILE:
            continue
        if path.name in IGNORED_NAMES or path.suffix == ".pyc":
            continue
        if IGNORED_DIRS & set(path.parts):
            continue
        files.add(path.relative_to(PLUGIN_ROOT).as_posix())
    return files


def expected_hashes() -> dict[str, str]:
    expected: dict[str, str] = {}
    for n, raw in enumerate(CHECKSUM_FILE.read_text(encoding="utf-8").splitlines(), 1):
        if not raw.strip():
            continue
        try:
            digest, rel = raw.split("  ", 1)
        except ValueError as exc:
            raise ValueError(f"第 {n} 行格式非法: {raw!r}") from exc
        expected[rel.strip()] = digest.strip()
    return expected


def sha256(rel: str) -> str:
    h = hashlib.sha256()
    with (PLUGIN_ROOT / rel).open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    if not CHECKSUM_FILE.is_file():
        print("🔴 找不到 CHECKSUMS.sha256", file=sys.stderr)
        return 2
    expected = expected_hashes()
    actual = package_files()

    missing = sorted(set(expected) - actual)
    extra = sorted(actual - set(expected))
    changed = sorted(r for r in (set(expected) & actual) if sha256(r) != expected[r])

    for label, items in (("缺失", missing), ("多余", extra), ("不符", changed)):
        for r in items:
            print(f"🔴 {label}: {r}", file=sys.stderr)

    if missing or extra or changed:
        print(f"\n校验失败：缺失 {len(missing)} · 多余 {len(extra)} · 不符 {len(changed)}", file=sys.stderr)
        return 1
    print(f"✅ 校验通过：{len(expected)} 个文件")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
