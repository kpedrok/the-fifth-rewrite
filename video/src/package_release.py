"""Assemble only the reviewed, shareable outputs. Exclude local takes and caches."""

from hashlib import sha256
from shutil import copyfile
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile

from paths import OUT, REPO, VIDEO

paper = "The-Fifth-Rewrite.pdf"
copyfile(REPO / "paper" / paper, OUT / paper)
files = {
    "READ-ME.txt": VIDEO / "READ-ME.txt",
    "paper/" + paper: OUT / paper,
    "video/Fifth-Rewrite-Narration.pdf": OUT / "Fifth-Rewrite-Narration.pdf",
    "video/Narration.txt": OUT / "Narration.txt",
    "video/The-Fifth-Rewrite.srt": OUT / "The-Fifth-Rewrite.srt",
    "video/The-Fifth-Rewrite.mp4": OUT / "The-Fifth-Rewrite.mp4",
    "Rehearsal-Only.mp4": OUT / "Rehearsal-Only.mp4",
    "Recording-Studio.html": OUT / "Recording-Studio.html",
}
kit = OUT / "The-Fifth-Rewrite-Kit.zip"
with ZipFile(kit, "w", compression=ZIP_DEFLATED, compresslevel=4) as z:
    for name, path in files.items():
        z.write(path, name, ZIP_STORED if path.suffix == ".mp4" else ZIP_DEFLATED)
with ZipFile(kit) as z:
    assert set(z.namelist()) == set(files) and z.testzip() is None
    assert all(z.read(name) == path.read_bytes() for name, path in files.items())
assets = sorted(p for p in [*files.values(), kit] if p.parent == OUT)
(OUT / "SHA256SUMS").write_text(
    "".join(f"{sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in assets)
)
print(f"Checked {len(assets)} release assets and all files in {kit.name}.")
