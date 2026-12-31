#!/usr/bin/env python3
"""Blood 엔진을 검사하고 WebAssembly로 빌드해 index.html 안에 넣는다.

준비: Blood 0.0.28, Clang 16 이상, wasm-ld
사용: python3 blood/build.py
"""
import base64
import pathlib
import re
import subprocess
import tempfile

here = pathlib.Path(__file__).resolve().parent
page = here.parent / "index.html"


def blood(*args):
    subprocess.run(["blood", *args], cwd=here, check=True)


blood("test")
with tempfile.TemporaryDirectory() as tmp:
    out = pathlib.Path(tmp) / "drawgraph.wasm"
    blood("build", "drawgraph.root", "-o", str(out), "--emit", "cdylib", "--target", "wasm32-unknown-unknown")
    code = base64.b64encode(out.read_bytes()).decode()

text = page.read_text(encoding="utf-8")
text, count = re.subn(r"(BL\.load\(Uint8Array\.from\(atob\(')[^']*(')", lambda m: m[1] + code + m[2], text)
if count != 1:
    raise SystemExit("index.html에서 엔진을 넣을 자리를 찾지 못했어요.")
page.write_text(text, encoding="utf-8")
print(f"넣었어요: {len(code) * 3 // 4:,}바이트")
