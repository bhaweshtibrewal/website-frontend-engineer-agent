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
    assert "createRequire" in src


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
    for argv in (["http://x.example", "--theme-attr", "dark"], ["http://x.example", "--dark"], ["--urls"]):
        assert subprocess.run([NODE, str(P), *argv], capture_output=True).returncode == 2, argv


def ratios(texts, canvas):
    """Contrast findings for texts on a page whose sheet has the given colour."""
    code = (f"import {{judge}} from '{P.as_uri()}';console.log(JSON.stringify(judge({{overflow:null,images:[],meta:{{}},canvas:{json.dumps(canvas)},"
            f"texts:{json.dumps(texts)}}},{{url:'u',width:390,tone:'dark'}},false).map(f=>f.detail)))")
    return json.loads(subprocess.run([NODE, "--input-type=module", "-e", code], capture_output=True, text=True, check=True).stdout)


def test_no_dark_theme_is_a_white_page():
    """The old version took black for granted in the dark run and called black text on a white page a failure."""
    if not NODE:
        return  # skipped: node not installed
    t = {"el": "p", "text": "x", "fg": "rgb(0, 0, 0)", "layers": [], "size": 16, "weight": 400}
    assert ratios([t], "rgb(255, 255, 255)") == []
    assert len(ratios([t], "rgb(18, 18, 18)")) == 1


def test_see_through_layers_and_opacity():
    if not NODE:
        return  # skipped: node not installed
    glass = {"el": "p", "text": "x", "fg": "rgb(255, 255, 255)", "layers": ["rgba(255, 255, 255, 0.1)", "rgb(0, 0, 0)"], "size": 16, "weight": 400}
    assert ratios([glass], "rgb(255, 255, 255)") == []
    faded = {"el": "p", "text": "y", "fg": "rgb(0, 0, 0)", "opacity": 0.4, "layers": [], "size": 16, "weight": 400}
    assert "2.84:1" in ratios([faded], "rgb(255, 255, 255)")[0]


def test_finds_playwright_in_the_project_folder():
    """The old version looked only beside the script, so an installed Playwright was called missing."""
    if not NODE:
        return  # skipped: node not installed
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        none = subprocess.run([NODE, str(P), "http://127.0.0.1:9/"], capture_output=True, text=True, cwd=tmp)
        assert none.returncode == 2 and "Playwright is not in this project" in none.stderr
        mod = pathlib.Path(tmp, "node_modules", "playwright")
        mod.mkdir(parents=True)
        (mod / "index.js").write_text("exports.chromium = { launch: async () => { throw new Error('no browser here'); } };")
        sub = pathlib.Path(tmp, "site")
        sub.mkdir()
        r = subprocess.run([NODE, str(P), "http://127.0.0.1:9/"], capture_output=True, text=True, cwd=sub)
        assert r.returncode == 2 and "no browser starts" in r.stderr and "no browser here" in r.stderr, r.stderr


def test_an_empty_list_is_not_a_pass():
    if not NODE:
        return  # skipped: node not installed
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        f = pathlib.Path(tmp, "urls.txt")
        f.write_text("# nothing yet\n")
        r = subprocess.run([NODE, str(P), "--urls", str(f)], capture_output=True, text=True)
        assert r.returncode == 2 and "holds no address" in r.stderr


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
