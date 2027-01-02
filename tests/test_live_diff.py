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


def test_long_rows_of_digits_do_not_stand_still():
    import time
    begin = time.monotonic()
    for text in ("1," * 300_000, "[your" * 60_000, "{{" * 100_000, "$1," * 100_000):
        assert pair("<p>%s 29 €</p>" % text, "<p>%s 39 €</p>" % text)[0] == 1
    took = time.monotonic() - begin
    assert took < 20, took
    assert list(L.money("1.234,50 € and 12 EUR and $1,234.50 and v1.29 €")) == ["1.234,50€", "12EUR", "$1,234.50"]


def test_broken_addresses_and_data_do_not_end_the_run():
    odd = "<link rel=canonical href='http://[x'><a href='http://[x'>x</a><a href='/a.html'>a</a><script type='application/ld+json'>{'@type':[{}]}</script>"
    files = {"index.html": odd, "a.html": "<h1>A</h1> http://localhost[x"}
    with server(files) as a, server(files) as b:
        rc, out, err = run(a, b)
        assert rc == 0 and "2 pages compared" in out and not err, (out, err)
    with server(dict(files, **{"sitemap.xml": "<loc>http://[x</loc><loc>/a.html</loc>"})) as a, server(files) as b:
        assert run(a, b)[0] == 0
    deep = "<p>x</p><script type='application/ld+json'>%s</script>" % ("[" * 200_000)
    assert pair(deep, deep)[0] == 0 and pair("<p>x</p>", "<p>x</p><script type='application/ld+json'>{\"@type\":[{\"a\":1},\"Product\"]}</script>")[0] == 0
    rc, out, err = run("http://[x", SCRIPTS / "sample-site" / "live")
    assert rc == 2 and "is not a web address" in err, err


def test_another_host_is_never_read_and_never_taken_for_the_live_page():
    asked = []

    class Login(Quiet):
        def do_GET(self):
            asked.append(self.path)
            super().do_GET()
    other = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Login)
    threading.Thread(target=other.serve_forever, daemon=True).start()
    login = "http://localhost:%d/login" % other.server_port
    keep = Quiet.do_GET

    def do_get(self):
        if self.path in Quiet.away:
            self.send_response(302)
            self.send_header("Location", login)
            self.end_headers()
        else:
            keep(self)
    try:
        Quiet.do_GET = do_get
        Quiet.away = ("/app",)
        home = "<a href='/app'>app</a><a href='/old'>old</a>"
        with server({"index.html": home, "fresh.html": "<p>x</p>"}) as a, tempfile.TemporaryDirectory() as tmp:
            new = pathlib.Path(tmp)
            for name, text in (("index.html", home), ("app.html", "<title>App</title>"), ("old.html", "<p>here again</p>")):
                (new / name).write_text(text)
            rc, out, _ = run(a, new)
            assert rc == 0 and "1 pages compared" in out and "title:" not in out, out
            assert "/app (live leads to %s)" % login in out and "/old (live leads to /fresh.html)" in out, out
            rc, out, _ = run(new, a)
            assert "LOOK /app: leads to %s now" % login in out, out
            (new / "app.html").unlink()
            assert "STOP /app: gone" in run(a, new)[1]
            Quiet.away = ("/",)
            for argv in ((a, new), (new, a)):
                rc, out, err = run(*argv)
                assert rc == 2 and "leads to " + login in err, (out, err)
        assert asked == [], asked
    finally:
        Quiet.do_GET = keep
        other.shutdown()
        other.server_close()


def test_a_page_cannot_write_on_your_screen():
    rc, out, _ = pair("<title>T</title><p>Hi</p>", "<title>T\x1b[2J\u200b\nSTOP 0</title><p>TODO</p>")
    assert 'LOOK /: title: "T[2J STOP 0" was "T"' in out and not [c for c in out if c != "\n" and not c.isprintable()], ascii(out)


# Found in the script sweep of 2 January 2027. Each of these failed before v0.5.4. No server: the answers of a site are given.
def _diff(old, new, path="/x", **more):
    return " | ".join(f"{a} {b}" for a, b in L.compare(path, L.Page("<title>A</title>" + old), L.Page("<title>A</title>" + new), **more))


def test_hidden_from_google_in_every_spelling():
    for tags in ('<meta name=robots content=noindex><meta name=googlebot content="max-snippet:-1">', '<meta name=robots content="none, noarchive">'):
        assert "noindex is on" in _diff("<p>a", tags + "<p>a"), tags
    assert "noindex is on" in _diff("<p>a", "<p>a", new_robots="googlebot: none")
    assert _diff("<p>a", '<meta name=robots content="index, follow"><p>a') == ""


def test_prices_in_more_currencies():
    for old, new in (("¥1,200", "¥1,500"), ("199 kr", "299 kr"), ("49 zł", "59 zł"), ("CAD 49", "CAD 59"), ("AED 49", "AED 59"), ("499 INR", "599 INR"), ("₩49", "₩59")):
        assert "prices differ" in _diff(f"<p>{old}</p>", f"<p>{new}</p>"), old


def test_a_form_or_a_mail_link_that_goes_elsewhere():
    field = "<input name=email></form>"
    said = _diff('<form action="https://formspree.example/f/abc">' + field, "<form>" + field)
    assert "LOOK a form is sent to" in said and "formspree.example/f/abc" in said, said
    assert _diff('<form action="/send">' + field, '<form action="https://a.example/send">' + field, preview_ok={"a.example"}) == ""
    said = _diff('<a href="mailto:hello@a.example?subject=x">x</a>', '<a href="mailto:me@b.example">x</a>')
    assert "LOOK" in said and "hello@a.example" in said, said
    assert _diff('<a href="tel:+1 (2) 34">x</a>', '<a href="tel:+1234">x</a>') == ""


def test_canonical_of_the_new_page():
    assert "canonical" in _diff("<p>a", '<link rel=canonical href="https://a.example/"><p>a')
    assert _diff("<p>a", '<link rel=canonical href="https://a.example/x/"><p>a') == ""
    assert _diff('<link rel=canonical href="https://a.example/x">', '<link rel=canonical href="/x">') == ""


def test_no_false_alarm_on_words_and_classes():
    assert "draft" not in _diff("<p>hola", "<p>Todo incluido") and "draft" in _diff("<p>hola", "<p>TODO price")
    assert "tracker" not in _diff("<p>a", '<div class="g-recaptcha">a</div>')
    assert "title" not in L.Page("<svg><title>icon</title></svg><p>a").meta
    assert "me.workers.dev" in _diff("<p>a", '<a href="https://a.me.workers.dev/x">a</a>')


def _site(answers):
    s = L.Site("https://a.example")
    s.get = lambda p: answers.get(p, (404, "", "", p))
    return s


def test_a_sitemap_is_read_in_full_or_named():
    import gzip
    loc = "<loc>https://a.example%s</loc>"
    assert L.text_of(gzip.compress((loc % "/a").encode()), None) == loc % "/a"
    s = _site({"/sitemap.xml": (200, loc % "/s1.xml.gz" + loc % "/s2.xml" + loc % "/item?id=1" + loc % "/item?id=2&amp;b=3", "", ""), "/s1.xml.gz": (200, loc % "/a", "", "")})
    assert s.pages(200)[0] == ["/", "/item?id=1", "/item?id=2&b=3", "/a"]
    assert s.lost == ["/s2.xml"]
