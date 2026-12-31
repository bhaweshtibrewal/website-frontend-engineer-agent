"""live_diff.py: what a new site would lose. Two small folders and two servers on this machine, no outside request."""
import contextlib
import functools
import http.server
import importlib.util
import io
import pathlib
import tempfile
import threading

SCRIPTS = pathlib.Path(__file__).resolve().parents[1] / "skills/website-frontend-engineer-agent/scripts"
spec = importlib.util.spec_from_file_location("live_diff", SCRIPTS / "live_diff.py")
L = importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)


def run(live, new, *more):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        rc = L.main(["--live", str(live), "--new", str(new), *more])
    return rc, out.getvalue(), err.getvalue()


def pair(old, new, path="index.html", *more):
    """Run on two folders with one page each, given as the inside of the body or a whole page."""
    with tempfile.TemporaryDirectory() as tmp:
        for name, text in (("a", old), ("b", new)):
            f = pathlib.Path(tmp, name, path)
            f.parent.mkdir(parents=True)
            f.write_text(text, encoding="utf-8")
        for name in ("a", "b"):
            home = pathlib.Path(tmp, name, "index.html")
            if not home.exists():
                home.write_text("<h1>Home</h1>")
        return run(pathlib.Path(tmp, "a"), pathlib.Path(tmp, "b"), *more)


def test_sample_says_do_not_publish():
    s = SCRIPTS / "sample-site"
    rc, out, _ = run(s / "live", s / "new")
    assert rc == 1 and "4 pages compared" in out and "STOP 6, LOOK 5" in out and "DO NOT PUBLISH YET" in out, out
    for part in ("/glaze-calculator: gone", "noindex is on", "Only live: $29. Only new: $19", "localhost:3000", "legal text differs: 1 line(s) gone", "form fields gone: studio"):
        assert part in out, part
    rc, out, _ = run(s / "live", s / "live")
    assert rc == 0 and "STOP 0, LOOK 0" in out


def test_accepted_differences_are_counted_and_not_hidden():
    with tempfile.TemporaryDirectory() as tmp:
        f = pathlib.Path(tmp, "ok.txt")
        f.write_text("STOP /: prices differ. Only live: $9. Only new: $12\n")
        rc, out, _ = pair("<p>$9</p>", "<p>$12</p>", "index.html", "--accept", str(f))
        assert rc == 0 and "accepted 1" in out, out


def test_prices_in_many_shapes():
    for old, new in (("$1,234.50", "$1,234.00"), ("29 €", "39 €"), ("₹4,999", "₹5,999"), ("EUR 10", "EUR 12")):
        rc, out, _ = pair("<p>%s</p>" % old, "<p>%s</p>" % new)
        assert rc == 1 and "prices differ" in out, (old, out)
    assert pair("<p>€ 29 a month</p>", "<p>€29 a&nbsp;month</p>")[0] == 0


def test_legal_text_ignores_wrapping_but_not_words():
    assert pair("<p>We delete it\n after 30 days</p>", "<div><p>We delete it after 30 days</p></div>", "terms.html")[0] == 0
    assert pair("<p>We delete it after 30 days</p>", "<p>We delete it after 90 days</p>", "legal/agb.html")[0] == 1
    assert pair("<p>We delete it after 30 days</p>", "<p>We delete it after 90 days</p>", "about.html")[0] == 0


def test_forms_mail_drafts_and_empty_pages():
    assert "form(s) gone" in pair("<form><input name=a></form>", "<p>Hi</p>")[1]
    assert "mail or phone link is gone" in pair("<a href='tel:1'>Call</a>", "<p>Call</p>")[1]
    assert "draft text is left" in pair("<p>Hi</p>", "<p>Lorem ipsum dolor</p>")[1]
    assert "nearly no text" in pair("<p>%s</p>" % ("word " * 80), "<div id=root></div><script>let a='word word word'</script>")[1]
    assert "broken JSON" in pair("<p>a</p>", "<p>a</p><script type='application/ld+json'>{'a':1,}</script>")[1]


class Quiet(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/old":
            self.send_response(301)
            self.send_header("Location", "/fresh.html")
            self.end_headers()
        elif self.path == "/lost":
            self.send_response(302)
            self.send_header("Location", "/")
            self.end_headers()
        else:
            super().do_GET()

    def log_message(self, *args):
        pass


@contextlib.contextmanager
def server(files):
    with tempfile.TemporaryDirectory() as tmp:
        for name, text in files.items():
            pathlib.Path(tmp, name).write_text(text)
        s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=tmp))
        threading.Thread(target=s.serve_forever, daemon=True).start()
        try:
            yield "http://127.0.0.1:%d" % s.server_port
        finally:
            s.shutdown()
            s.server_close()


def test_sitemap_links_and_redirects():
    live = {"index.html": "<a href='/a.html'>a</a><a href='/old'>o</a>", "a.html": "<h1>A</h1>", "fresh.html": "<p>x</p>"}
    with server(live) as a, server({"index.html": live["index.html"], "a.html": "<h1>A</h1>", "fresh.html": "<p>x</p>"}) as b:
        rc, out, _ = run(a, b)
        assert rc == 0 and "3 pages compared, taken from links" in out and "/old: leads to /fresh.html" in out, out
    with server(dict(live, **{"sitemap.xml": "<urlset><url><loc>https://www.x.example/a.html</loc></url></urlset>"})) as a, server(live) as b:
        rc, out, _ = run(a, b)
        assert "links on the live site" in out, "a sitemap for another host does not count: " + out
    with tempfile.TemporaryDirectory() as tmp, server(dict(live, lost="<p>here</p>")) as b:
        d = pathlib.Path(tmp)
        (d / "index.html").write_text(live["index.html"])
        (d / "lost.html").write_text("<p>here</p>")
        rc, out, _ = run(d, b)
        assert rc == 1 and "/lost: sent to the home page" in out, out


def test_nothing_compared_is_never_a_pass():
    with tempfile.TemporaryDirectory() as tmp:
        empty = pathlib.Path(tmp, "pages.txt")
        empty.write_text("\n# none\n")
        s = SCRIPTS / "sample-site" / "live"
        for argv in ((tmp, s), (s, "http://127.0.0.1:9"), ("http://127.0.0.1:9", s), (s, tmp + "/no"), (s, s, "--pages", str(empty)), (s, s, "--pages", "/no.txt")):
            rc, out, err = run(*argv)
            assert rc == 2 and "Nothing is lost" not in out and "stopped" in err, (argv, out, err)
