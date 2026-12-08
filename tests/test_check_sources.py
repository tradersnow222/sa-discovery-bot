from scripts.check_sources import check_offline, check_online, main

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

