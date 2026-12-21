from hashlib import sha256
from pathlib import Path
import re
import shutil

readme = Path("README.md")
cards_dir = Path("wrapped/cards")
content = readme.read_text(encoding="utf-8")
updates = []

for name in ("hero", "stats", "top", "career", "about", "stack"):
    source = cards_dir / f"{name}.svg"
    version = sha256(source.read_bytes()).hexdigest()[:16]
    target = cards_dir / f"{name}-{version}.svg"

    pattern = rf'wrapped/cards/{name}(?:-[0-9a-f]+)?\.svg(?:\?[^"]*)?'
    replacement = f"wrapped/cards/{target.name}"

    updated, count = re.subn(pattern, replacement, content)

    if count != 1:
        raise SystemExit(
            f"Alamat {name}.svg ditemukan {count} kali. Proses dihentikan."
        )

    content = updated
    updates.append((name, source, target))

for name, source, target in updates:
    shutil.copyfile(source, target)

    for old in cards_dir.glob(f"{name}-*.svg"):
        if old != target and re.fullmatch(
            rf"{name}-[0-9a-f]+\.svg", old.name
        ):
            old.unlink()

readme.write_text(content, encoding="utf-8")
print("README sekarang menggunakan nama file kartu sesuai versinya.")
