from hashlib import sha256
from pathlib import Path
import re

readme = Path("README.md")
content = readme.read_text(encoding="utf-8")

for name in ("hero", "stats", "top", "career"):
    card = Path(f"wrapped/cards/{name}.svg")
    version = sha256(card.read_bytes()).hexdigest()[:16]

    pattern = rf'(wrapped/cards/{name}\.svg)(?:\?[^"]*)?(")'
    content, count = re.subn(
        pattern,
        lambda match: f'{match.group(1)}?v={version}{match.group(2)}',
        content,
    )

    if count != 1:
        raise SystemExit(
            f"Alamat {name}.svg ditemukan {count} kali; README tidak diubah."
        )

readme.write_text(content, encoding="utf-8")
print("Versi alamat kartu diperbarui sesuai isi gambar.")
