import urllib.error

from scripts.check_sources import check_offline, check_online, fetch_status, main

DEAD = ["https://cursor.com/docs/enterprise/audit-logs", "https://cursor.com/docs/enterprise/scim"]
LIVE = "https://cursor.com/docs/enterprise/admin-setup-guide"


def make_repo(root, cited, rows):
    reference = root / "packs" / "pack" / "skills" / "alpha" / "references" / "facts.md"
    reference.parent.mkdir(parents=True)
    reference.write_text("\n".join(f"- A fact ([source]({u})) and more." for u in cited) + "\n", encoding="utf-8")
    register = root / "docs" / "sources.md"
    register.parent.mkdir(parents=True)
    table = "".join(f"| {u} | {d} |\n" for u, d in rows)
    register.write_text("# Sources\n\n| Link | Last checked |\n| --- | --- |\n" + table, encoding="utf-8")
    return root


def test_matching_register_is_clean(tmp_path):
    root = make_repo(tmp_path, [LIVE], [(LIVE, "2026-12-08")])
    assert check_offline(root) == []
    assert main(["check_sources.py", str(root)]) == 0


def test_reference_link_missing_from_register_fails(tmp_path):
    root = make_repo(tmp_path, [LIVE, DEAD[0]], [(LIVE, "2026-12-08")])
    assert check_offline(root) == [f"reference link not in the register: {DEAD[0]}"]
    assert main(["check_sources.py", str(root)]) == 1


def test_stale_row_and_bad_date_fail(tmp_path):
    root = make_repo(tmp_path, [LIVE], [(LIVE, "last week"), (DEAD[1], "2026-12-08")])
    assert check_offline(root) == [
        f"register link not cited by any reference: {DEAD[1]}",
        f"bad last-checked date for {LIVE}: last week",
    ]


def test_online_check_reports_dead_links(tmp_path):
    root = make_repo(tmp_path, [LIVE, *DEAD], [(LIVE, "2026-12-08"), (DEAD[0], "2026-12-08"), (DEAD[1], "2026-12-08")])
    answers = {LIVE: 200, DEAD[0]: 404, DEAD[1]: 404}
    assert check_online(root, fetch=answers.get) == [f"{DEAD[0]} answered 404", f"{DEAD[1]} answered 404"]



def test_impossible_dates_fail(tmp_path):
    root = make_repo(tmp_path, [LIVE], [(LIVE, "2026-13-45")])
    assert check_offline(root) == [f"bad last-checked date for {LIVE}: 2026-13-45"]


def test_unreadable_rows_are_reported_not_skipped(tmp_path):
    root = make_repo(tmp_path, [LIVE], [(LIVE, "2026-12-08")])
    with (root / "docs" / "sources.md").open("a", encoding="utf-8") as register:
        register.write("| not-a-link | 2026-12-08 |\n| https://example.com/only-one-cell |\n")
    assert check_offline(root) == [
        "unreadable register row: | not-a-link | 2026-12-08 |",
        "unreadable register row: | https://example.com/only-one-cell |",
    ]


class FakeResponse:
    status = 200

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


def test_fetch_status_maps_success_http_errors_and_network_failures(monkeypatch):
    def answer(outcome):
        def fake_urlopen(request, timeout):
            if isinstance(outcome, Exception):
                raise outcome
            return outcome
        return fake_urlopen

    error = urllib.error.HTTPError("https://x.example", 404, "Not Found", {}, None)
    for outcome, expected in ((FakeResponse(), 200), (error, 404), (urllib.error.URLError("no route"), "no route")):
        monkeypatch.setattr("urllib.request.urlopen", answer(outcome))
        assert fetch_status("https://x.example") == expected
