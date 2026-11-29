import os
import sys
import unittest
from datetime import datetime, timezone
from unittest import mock

import review_submission as rs

NOW = datetime(2026, 11, 24, tzinfo=timezone.utc)
LISTED = {"https://github.com/istio/istio": "Service Mesh"}


def facts(**overrides):
    base = {
        "full_name": "acme/widget", "stars": 500, "created_at": "2024-01-01T00:00:00Z",
        "pushed_at": "2026-11-01T00:00:00Z", "license": "Apache-2.0", "fork": False,
        "archived": False, "has_release": True, "description": "", "topics": [],
    }
    base.update(overrides)
    return base


def sub(**overrides):
    base = {"name": "widget", "url": "https://github.com/acme/widget",
            "category": "Service Mesh", "description": "Sidecarless mesh data plane."}
    base.update(overrides)
    return base


def verdict(submission, repo_facts):
    return rs.worst(rs.evaluate(submission, repo_facts, LISTED, NOW))


class ParsingTest(unittest.TestCase):
    def test_issue_form(self):
        body = ("### Project name\n\ntiny\n\n### Repository URL\n\nhttps://github.com/a/tiny\n\n"
                "### Proposed category\n\nDatabases\n\n### One-line description\n\nRuns things.\n")
        self.assertEqual(rs.submission_from_issue(body), {
            "name": "tiny", "url": "https://github.com/a/tiny",
            "category": "Databases", "description": "Runs things."})

    def test_issue_without_form_is_not_a_submission(self):
        self.assertIsNone(rs.submission_from_issue("A link in the list is broken."))

    def test_patch_reports_only_new_entries(self):
        patch = ("@@ -1,3 +1,4 @@\n"
                 " - [a](https://github.com/x/a) - A.\n"
                 "+- [b](https://github.com/x/b) - New.\n"
                 "-- [c](https://github.com/x/c) - Old text.\n"
                 "+- [c](https://github.com/x/c) - Reworded.\n")
        self.assertEqual([e["name"] for e in rs.submissions_from_patch(patch)], ["b"])

    def test_readme_maps_entries_to_categories(self):
        readme = "## Table of Contents\n- [Mesh](#mesh)\n## Mesh\n- [a](https://github.com/x/A/) - A.\n"
        self.assertEqual(rs.parse_readme(readme), {"https://github.com/x/a": "Mesh"})


class EvaluateTest(unittest.TestCase):
    def test_mature_project_is_eligible(self):
        self.assertEqual(verdict(sub(), facts()), "pass")

    def test_unfixable_hard_requirements_reject(self):
        for repo_facts in (None, facts(archived=True), facts(license="BUSL-1.1")):
            self.assertEqual(verdict(sub(), repo_facts), "reject")

    def test_fork_fails_without_rejecting(self):
        self.assertEqual(verdict(sub(), facts(fork=True)), "fail")

    def test_website_link_rejects_unless_a_repository_is_named(self):
        site = sub(name="Nife", url="https://nife.io")
        self.assertEqual(verdict(site, None), "reject")
        self.assertEqual(verdict(dict(site, other_repos=["https://github.com/nife/nife"]), None), "fix")

    def test_api_failure_goes_to_maintainer(self):
        findings = rs.evaluate(sub(), rs.FactsUnavailable("403"), LISTED, NOW)
        self.assertEqual(rs.worst(findings), "manual")
        self.assertFalse(rs.is_rejected(findings))

    def test_already_listed_fails_even_after_rename(self):
        renamed = sub(url="https://github.com/old/istio")
        self.assertEqual(verdict(renamed, facts(full_name="istio/istio")), "fail")

    def test_immature_project_is_too_early(self):
        for repo_facts in (facts(stars=rs.MIN_STARS - 1), facts(created_at="2026-10-27T00:00:00Z"),
                           facts(has_release=False), facts(pushed_at="2025-01-01T00:00:00Z")):
            self.assertEqual(verdict(sub(), repo_facts), "early")

    def test_content_repositories_need_no_release(self):
        tutorial = sub(category="Tutorials & Learning")
        self.assertEqual(verdict(tutorial, facts(has_release=False)), "pass")

    def test_fixable_problems_need_changes(self):
        self.assertEqual(verdict(sub(name="Acme/Widget"), facts()), "fix")
        self.assertEqual(verdict(sub(description="服务网格"), facts()), "fix")
        self.assertEqual(verdict(sub(), facts(full_name="acme/widget-ng")), "fix")

    def test_unconfirmed_cases_go_to_maintainer(self):
        self.assertEqual(verdict(sub(), facts(license="NOASSERTION")), "manual")
        self.assertEqual(verdict(sub(url="https://gitlab.com/acme/widget"), None), "manual")

    def test_hard_failure_outranks_everything_else(self):
        self.assertEqual(verdict(sub(name="Bad Name"), facts(archived=True, stars=0)), "reject")


def issue(association="NONE", labels=(), user_type="User"):
    return {"user": {"login": "someone", "type": user_type}, "author_association": association,
            "labels": [{"name": name} for name in labels]}


def review(submission=None, repo_facts=None):
    submission = submission or sub()
    return submission, rs.evaluate(submission, repo_facts, LISTED, NOW)


class DecideTest(unittest.TestCase):
    def decide(self, reviews, item=None, pr_blocker=None):
        return rs.decide(reviews, rs.close_blockers(item or issue(), pr_blocker))

    def test_rejected_submissions_are_closed(self):
        for rejected in (review(sub(name="Nife", url="https://nife.io")),
                         review(repo_facts=facts(archived=True)),
                         review(repo_facts=facts(stars=rs.MIN_STARS - 1)),
                         review(repo_facts=None)):
            self.assertEqual(self.decide([rejected]), ("reject", True))

    def test_fork_or_missing_release_alone_is_not_closed(self):
        self.assertEqual(self.decide([review(repo_facts=facts(fork=True, stars=1))]), ("fail", False))
        self.assertEqual(self.decide([review(repo_facts=facts(has_release=False))]), ("early", False))
        self.assertEqual(self.decide([review(repo_facts=facts(has_release=False, stars=1))]), ("reject", True))

    def test_formatting_problems_are_not_closed(self):
        self.assertEqual(self.decide([review(sub(name="Acme Widget"), facts())]), ("fix", False))
        listed = sub(url="https://github.com/istio/istio")
        self.assertEqual(self.decide([review(listed, facts(full_name="istio/istio"))]), ("fail", False))
        self.assertEqual(self.decide([review(listed, None)]), ("fail", False))

    def test_maintainers_bots_and_overrides_are_never_closed(self):
        archived = review(repo_facts=facts(archived=True))
        for item in (issue("OWNER"), issue("MEMBER"), issue("COLLABORATOR"),
                     issue(user_type="Bot"), issue(labels=[rs.OVERRIDE_LABEL])):
            self.assertEqual(self.decide([archived], item), ("fail", False))
        too_early = review(repo_facts=facts(stars=1))
        self.assertEqual(self.decide([too_early], issue("OWNER")), ("early", False))

    def test_pull_request_with_other_changes_is_not_closed(self):
        archived = review(repo_facts=facts(archived=True))
        self.assertEqual(self.decide([archived], pr_blocker="touches other files"), ("fail", False))

    def test_mixed_pull_request_asks_for_changes(self):
        good, bad = review(repo_facts=facts()), review(sub(name="old"), facts(archived=True))
        self.assertEqual(self.decide([good, bad]), ("fix", False))
        self.assertEqual(self.decide([bad, bad]), ("reject", True))

    def test_api_failure_is_not_closed(self):
        unavailable = review(repo_facts=rs.FactsUnavailable("rate limited"))
        self.assertEqual(self.decide([unavailable]), ("manual", False))
        self.assertEqual(self.decide([unavailable, review(repo_facts=facts(archived=True))]), ("fix", False))


class PatchScopeTest(unittest.TestCase):
    def test_only_pure_additions_may_be_closed(self):
        added = "@@ -1,2 +1,3 @@\n - [a](https://github.com/x/a) - A.\n+- [b](https://github.com/x/b) - B.\n"
        self.assertTrue(rs.scan_patch(added)[1])
        for extra in ("+Some new prose.\n", "+++note\n", "----\n", "-- [c](https://github.com/x/c) - Gone.\n"):
            self.assertFalse(rs.scan_patch(added + extra)[1])

    def test_repositories_named_in_text(self):
        text = ("See https://github.com/o/r/blob/main/CONTRIBUTING.md, https://github.com/o/r and "
                "https://nife.io/docs/start, source at https://github.com/acme/widget. "
                "Mirror: https://gitlab.com/acme/widget/-/tree/main, https://github.com/acme and "
                "https://git.example.org/widget.git")
        self.assertEqual(rs.repositories_in(text, "o/r"),
                         ["https://github.com/acme/widget", "https://gitlab.com/acme/widget",
                          "https://git.example.org/widget.git"])

    def test_forges_are_not_websites(self):
        self.assertTrue(rs.is_website("https://nife.io"))
        self.assertTrue(rs.is_website("https://www.example.com/"))
        for url in ("https://sqlite.org/src", "https://forge.example.org/!widget", "https://example.org/:repo",
                    "https://gitlab.com/a/b", "https://git.example.org/repo.git", "https://github.com/a",
                    "https://forge.example.org/acme/widget", "n/a"):
            self.assertFalse(rs.is_website(url))


class AiReplyTest(unittest.TestCase):
    def test_valid_reply_is_sanitised(self):
        reply = rs.parse_ai_reply('{"relevance": "no", "category_fit": "yes", "notes": "cc @owner [x](http://evil)"}')
        self.assertEqual(reply["relevance"], "no")
        for unsafe in ("@owner", "[", "://"):
            self.assertNotIn(unsafe, reply["notes"])

    def test_malformed_reply_is_rejected(self):
        for content in ("not json", "[]", '{"relevance": "approve", "category_fit": "yes"}', None):
            self.assertIsNone(rs.parse_ai_reply(content))


class RenderTest(unittest.TestCase):
    def test_comment_carries_marker_and_worst_verdict(self):
        reviews = [(sub(), [("pass", "Adoption", "ok")]),
                   (sub(name="other"), [("early", "Adoption", "few stars")])]
        body = rs.render("o/r", reviews, True, "early")
        self.assertTrue(body.startswith(rs.MARKER))
        self.assertIn("Too early", body)

    def test_rejection_explains_what_failed_and_how_to_appeal(self):
        reviews = [review(repo_facts=facts(stars=3))]
        body = rs.render("o/r", reviews, True, "reject")
        for expected in ("Stars: 3 (minimum 50)", "pull request is closed", "CONTRIBUTING.md", "/review"):
            self.assertIn(expected, body)


class MainFlowTest(unittest.TestCase):
    """Runs main() against a fake GitHub API and records the write calls it makes."""

    FORM = ("### Project name\n\nwidget\n\n### Repository URL\n\nhttps://github.com/acme/widget\n\n"
            "### Proposed category\n\nService Mesh\n\n### One-line description\n\nA mesh.\n")

    def run_main(self, item, repo_status=200, repo=None, env=None, reopen_status=200):
        item = dict({"user": {"login": "someone", "type": "User"}, "author_association": "NONE",
                     "labels": [], "state": "open", "body": self.FORM}, **item)
        repo = dict({"full_name": "acme/widget", "stargazers_count": 500, "archived": False,
                     "created_at": "2020-01-01T00:00:00Z", "pushed_at": "2100-01-01T00:00:00Z",
                     "license": {"spdx_id": "MIT"}}, **(repo or {}))
        writes = []

        def fake_api(method, path, token, body=None, accept=None):
            if method != "GET":
                writes.append((method, path.split("/o/r/")[-1], body))
                if body == {"state": "open"}:
                    return reopen_status, {}
                return (201 if method == "POST" and path.endswith("/comments") else 200), {}
            if path.endswith("/issues/7"):
                return 200, item
            if path.endswith("/comments?per_page=100"):
                return 200, []
            if path.endswith("/tags?per_page=1"):
                return 200, [{"name": "v1"}]
            return repo_status, repo

        argv = ["review_submission.py", "--repo", "o/r", "--number", "7"]
        with mock.patch.object(rs, "api", fake_api), mock.patch.object(sys, "argv", argv), \
                mock.patch.dict(os.environ, env or {}, clear=True), \
                mock.patch("builtins.print"):
            rs.main()
        return writes

    def labels(self, writes):
        return [body["labels"][0] for method, path, body in writes if path == "issues/7/labels"]

    def state_changes(self, writes):
        return [body for method, path, body in writes if method == "PATCH" and path == "issues/7"]

    def test_archived_project_is_commented_labelled_then_closed(self):
        writes = self.run_main({}, repo={"archived": True})
        self.assertEqual([path for _, path, _ in writes],
                         ["issues/7/comments", "labels", "issues/7/labels", "issues/7"])
        self.assertEqual(self.labels(writes), ["review/rejected"])
        self.assertEqual(writes[-1][2], {"state": "closed", "state_reason": "not_planned"})

    def test_maintainer_issue_and_api_failure_stay_open(self):
        owner = self.run_main({"author_association": "OWNER"}, repo={"archived": True})
        self.assertEqual((self.labels(owner), self.state_changes(owner)), (["review/not-eligible"], []))
        limited = self.run_main({}, repo_status=403)
        self.assertEqual((self.labels(limited), self.state_changes(limited)), (["review/needs-maintainer"], []))

    def test_passing_rerun_reopens_what_the_agent_closed(self):
        closed = {"state": "closed", "labels": [{"name": "review/rejected"}]}
        by_agent = self.run_main(dict(closed, closed_by={"type": "Bot"}))
        self.assertEqual(self.state_changes(by_agent), [{"state": "open"}])
        self.assertEqual(self.labels(by_agent), ["review/eligible"])
        by_maintainer = self.run_main(dict(closed, closed_by={"type": "User"}))
        self.assertEqual(self.state_changes(by_maintainer), [])

    def test_failed_reopen_keeps_the_rejected_label_for_a_retry(self):
        closed = {"state": "closed", "labels": [{"name": "review/rejected"}], "closed_by": {"type": "Bot"}}
        writes = self.run_main(closed, reopen_status=503)
        self.assertEqual(self.labels(writes), [])
        self.assertIn("maintainer will reopen", writes[-1][2]["body"])

    def test_maintainer_reopening_overrides_the_agent(self):
        def rejected():
            return {"labels": [{"name": "review/rejected"}]}
        env = {"EVENT_ACTION": "reopened", "EVENT_ACTOR": "maintainer"}
        writes = self.run_main(rejected(), repo={"archived": True}, env=env)
        self.assertIn(rs.OVERRIDE_LABEL, self.labels(writes))
        self.assertEqual(self.state_changes(writes), [])
        by_author = self.run_main(rejected(), repo={"archived": True}, env=dict(env, EVENT_ACTOR="someone"))
        self.assertEqual(len(self.state_changes(by_author)), 1)


if __name__ == "__main__":
    unittest.main()
