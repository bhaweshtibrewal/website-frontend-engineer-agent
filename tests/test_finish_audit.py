import json
import pathlib
import re
import shutil
import subprocess

P = pathlib.Path(__file__).resolve().parents[1] / "skills" / "website-frontend-engineer-agent" / "scripts" / "finish_audit.mjs"
NODE = shutil.which("node")


def test_playwright_is_optional():
    src = P.read_text()
    assert not re.search(r"^import .*['\"]playwright['\"]", src, re.M)
    assert "await import('playwright')" in src


def test_node_syntax():
    if not NODE:
        return  # skipped: node not installed
    assert subprocess.run([NODE, "--check", str(P)], capture_output=True).returncode == 0


def test_helpers():
    if not NODE:
        return  # skipped: node not installed
    code = (
        f"import {{contrast,required,parseColor,normaliseUrls,judge}} from '{P.as_uri()}';"
        "const facts={overflow:{by:2,el:'div.row'},images:['x.png'],meta:{title:'a',description:'',canonical:'c',shareImage:'d'},"
        "texts:[{el:'p',text:'x',fg:'rgb(119, 119, 119)',bg:'rgb(255, 255, 255)',size:16,weight:400}]};"
        "console.log(JSON.stringify({r:Math.round(contrast(parseColor('rgb(0, 0, 0)'),parseColor('rgb(255,255,255)'))),"
        "big:required(24,400),small:required(16,400),bold:required(19,700),"
        "urls:normaliseUrls('http://localhost:3000',['/','about','file:///etc']),"
        "kinds:judge(facts,{url:'u',width:390,tone:'light'},true).map(f=>f.kind)}))"
    )
    out = subprocess.run([NODE, "--input-type=module", "-e", code], capture_output=True, text=True, check=True).stdout
    d = json.loads(out)
    assert d["r"] == 21 and d["big"] == 3 and d["small"] == 4.5 and d["bold"] == 3
    assert d["urls"] == ["http://localhost:3000/", "http://localhost:3000/about"]
    assert d["kinds"] == ["overflow", "broken-image", "missing-meta", "contrast"]


def test_usage_error_exit_code():
    if not NODE:
        return  # skipped: node not installed
    assert subprocess.run([NODE, str(P)], capture_output=True).returncode == 2


def _in_empty_dir(body):
    import os
    import tempfile
    old = os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        try:
            assert not os.path.exists(".crew")
            body(tmp)
        finally:
            os.chdir(old)


def test_runs_with_no_crew_folder():
    def body(tmp):
        if not NODE:
            return  # skipped: node not installed
        r = subprocess.run([NODE, str(P), "not a url"], capture_output=True, text=True, cwd=tmp, timeout=60)
        assert r.returncode == 2, r.stderr
        assert "\n    at " not in r.stderr, "no stack trace with no .crew/ folder"
    _in_empty_dir(body)
