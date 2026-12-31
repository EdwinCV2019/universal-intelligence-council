"""Optional maintainer tool. Run from the repository root with Python 3."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo
root = Path("consejo-adaptive")
files = {p: (root / p).read_bytes() for p in ("SKILL.md","references/profundidad.md")}
for client in ("gemini", "claude-ai", "claude-code"):
    for name, data in files.items():
        if client == "claude-code" and name == "SKILL.md":
            data = data.replace(b"---\n", b"---\ndisable-model-invocation: true\n", 1)
        target = Path("ports") / client / root / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
Path("dist").mkdir(exist_ok=True)
archive = Path("dist/UIC-Adaptive-Gemini.zip")
with ZipFile(archive, "w") as z:
    for name, data in files.items():
        z.writestr(ZipInfo(name), data)
with ZipFile(archive) as z:
    assert z.testzip() is None and z.namelist() == list(files)
    assert all(z.read(n) == data for n, data in files.items())
