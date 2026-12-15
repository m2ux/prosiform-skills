"""Canonical terminal links preserve reply identity, graph exits and caller interfaces."""

import tempfile
import unittest
from pathlib import Path

from graph_contracts import check_dispatches, check_file, contract_answers

ROOT = Path(__file__).resolve().parents[1]


class GraphContractTests(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.root = Path(self.folder.name)
        self.replies = self.root / "replies.md"
        self.replies.write_text("""# Replies

## Complete

Where all work is retained: `complete`, then its path.

## Failed

Where a read reports `stopped`: `failed`, then its reason and path.

## Unknown

An unrelated reply: `unknown`, then its source.

## Empty

## No Literal

The outcome is described without a literal status.
""")
        self.page = self.root / "workflow.md"
        self.source = """# Workflow

## Contract

### Given

- Inputs

### Leaves

- Record

### Answers

- [successful result](replies.md#complete)
- [failed result](replies.md#failed)

## Graph

```mermaid
flowchart TD
    Entry(( )) --> Work(Work)
    Work -->|local success| Done(((Complete)))
    Work -->|local failure| Failed(((Failed)))
    click Work href "#work"
    click Done href "replies.md#complete"
    click Failed href "replies.md#failed"
```

### Work

The locally bound work.
"""
        self.page.write_text(self.source)

    def test_definition_owns_status_not_link_label_node_id_or_edge(self):
        self.assertEqual({"complete", "failed"}, set(contract_answers(self.page)))
        self.assertEqual({"Done": "complete", "Failed": "failed"}, check_file(self.page))
        changed = self.source.replace("Done", "Arbitrary").replace("local success", "not the reply")
        changed = changed.replace("Complete", "Succeeded").replace("successful result", "failed")
        self.page.write_text(changed)
        self.assertEqual("complete", check_file(self.page)["Arbitrary"])

    def test_user_root_selects_messages_without_machine_answers(self):
        root = self.source.split("### Answers\n", 1)[0] + "## Graph\n" + self.source.split("## Graph\n", 1)[1]
        self.page.write_text(root)
        self.replies.write_text(
            "# Messages\n\n## Complete\n\nPresent the completed result.\n\n## Failed\n\nPresent the actual failure.\n"
        )
        self.assertEqual({"Done": "complete", "Failed": "failed"}, check_file(self.page, consumer="user"))
        self.page.write_text(
            root.replace("Done(((Complete)))", "Done((( )))").replace("Failed(((Failed)))", "Failed((( )))")
        )
        self.assertEqual({"Done": "complete", "Failed": "failed"}, check_file(self.page, consumer="user"))
        with self.assertRaises(AssertionError):
            check_file(self.page)
        for invalid in [
            root.replace("### Leaves", "### Answers"),
            root.replace("## Graph", "### Notices\n\nRequired notices.\n\n## Graph"),
            root.replace('replies.md#complete"', 'replies.md#missing"'),
        ]:
            with self.subTest(source=invalid), self.assertRaises(AssertionError):
                self.page.write_text(invalid)
                check_file(self.page, consumer="user")

    def test_refuses_missing_wrong_broken_or_merged_terminal_targets(self):
        invalid = [
            self.source.replace('    click Done href "replies.md#complete"\n', ""),
            self.source.replace('click Done href "replies.md#complete"', 'click Done href "replies.md#unknown"'),
            self.source.replace('replies.md#complete"', 'gone.md#complete"'),
            self.source.replace('replies.md#complete"', 'replies.md#absent"'),
            self.source.replace('replies.md#complete"', 'replies.md#empty"'),
            self.source.replace('replies.md#complete"', 'replies.md#no-literal"'),
            self.source.replace('replies.md#complete"', 'https://example.com/replies.md#complete"'),
            self.source.replace('replies.md#complete"', 'replies.md"'),
            self.source.replace('click Done href "replies.md#complete"', 'click Done href "replies.md#failed"'),
            self.source.replace("    click Done href", '    click Done href "replies.md#failed"\n    click Done href'),
        ]
        for source in invalid:
            with self.subTest(source=source), self.assertRaises(AssertionError):
                self.page.write_text(source)
                check_file(self.page)

    def test_refuses_missing_unreachable_or_continuing_exits(self):
        invalid = [
            self.source.replace("    Work -->|local success| Done(((Complete)))\n", ""),
            self.source.replace("Work -->|local success| Done", "Never -->|local success| Done"),
            self.source.replace("    click Work", "    Done --> More(Work)\n    click Work"),
            self.source.replace("Done(((Complete)))", "Done(( ))"),
            self.source.replace("    click Work", "    Work --> Lost\n    click Work"),
        ]
        for source in invalid:
            with self.subTest(source=source), self.assertRaises(AssertionError):
                self.page.write_text(source)
                check_file(self.page)

    def test_trial_subset_is_explicit_and_still_validates_its_reply(self):
        self.page.write_text(
            self.source.replace("    Work -->|local failure| Failed(((Failed)))\n", "").replace(
                '    click Failed href "replies.md#failed"\n', ""
            )
        )
        self.assertEqual({"Done": "complete"}, check_file(self.page, complete=False))
        with self.assertRaises(AssertionError):
            check_file(self.page)
        self.page.write_text(self.page.read_text().replace('replies.md#complete"', 'replies.md#unknown"'))
        with self.assertRaises(AssertionError):
            check_file(self.page, complete=False)

    def test_borrowed_contract_resolves_links_from_its_owner(self):
        trials = self.root / "trials"
        trials.mkdir()
        page = trials / "entry.md"
        diagram = self.source.split("## Graph\n", 1)[1].replace('"replies.md#', '"../replies.md#')
        page.write_text("# Trial\n\nObserve [contract](../workflow.md#contract).\n\n## Graph\n" + diagram)
        self.assertEqual({"Done": "complete", "Failed": "failed"}, check_file(page))

    def test_inline_fragment_uses_its_own_replies_under_the_parent_contract(self):
        parent = self.source.split("### Answers\n", 1)[0]
        self.page.write_text(parent)
        fragment = self.root / "phase.md"
        fragment.write_text(
            "# Phase\n\nComply with [contract](workflow.md#contract).\n\n## Graph\n"
            + self.source.split("## Graph\n", 1)[1]
        )
        self.assertEqual({"Done": "complete", "Failed": "failed"}, check_file(fragment, consumer="fragment"))
        with self.assertRaises(AssertionError):
            check_file(fragment)
        fragment.write_text(fragment.read_text().replace("replies.md#failed", "replies.md#no-literal"))
        with self.assertRaises(AssertionError):
            check_file(fragment, consumer="fragment")

    def test_inlined_contract_subtree_retains_nested_answers(self):
        nested = self.source.replace("## Contract\n", "## Contract\n\n### Selected Workflow\n")
        for name in ["Given", "Leaves", "Answers"]:
            nested = nested.replace("### " + name + "\n", "#### " + name + "\n")
        self.page.write_text(nested)
        self.assertEqual({"Done": "complete", "Failed": "failed"}, check_file(self.page))

    def test_duplicate_heading_slugs_match_the_selected_section(self):
        self.replies.write_text(self.replies.read_text() + "\n## Complete\n\nOther scope: `other`, then its record.\n")
        self.assertEqual({"complete", "failed"}, set(contract_answers(self.page)))
        self.page.write_text(self.source.replace("replies.md#complete", "replies.md#complete-1"))
        self.assertEqual("other", check_file(self.page)["Done"])

    def test_fenced_template_headings_are_not_reply_targets(self):
        original = self.replies.read_text()
        for marker in ["````", "~~~~"]:
            self.replies.write_text("# Examples\n\n" + marker + "markdown\n" + original + marker + "\n")
            with self.subTest(fence=marker), self.assertRaises(AssertionError):
                check_file(self.page)

    def test_caller_routes_use_definition_statuses(self):
        child = self.root / "child.md"
        child.write_text(self.source)
        parent = self.source.replace("Work(Work)", "Work(⇉ Child)").replace('"#work"', '"child.md"')
        parent = parent.replace("local success", "complete").replace("local failure", "failed")
        self.page.write_text(parent)
        check_dispatches(self.page)
        self.page.write_text(parent.replace("|complete|", "|done|"))
        with self.assertRaises(AssertionError):
            check_dispatches(self.page)

    def test_dispatch_accepts_one_unconditional_continuation(self):
        (self.root / "child.md").write_text(self.source)
        parent = self.source.replace("Work(Work)", "Work(⇉ Child)").replace('"#work"', '"child.md"')
        parent = parent.replace(
            "    Work -->|local success| Done(((Complete)))\n    Work -->|local failure| Failed(((Failed)))",
            "    Work --> Join@{ shape: join }",
        )
        self.page.write_text(parent)
        check_dispatches(self.page)
        self.page.write_text(parent.replace("    Work --> Join@{ shape: join }\n", ""))
        with self.assertRaises(AssertionError):
            check_dispatches(self.page)
        (self.root / "child.md").write_text("# Child\n\nNo Contract.\n")
        self.page.write_text(parent)
        with self.assertRaises(AssertionError):
            check_dispatches(self.page)

    def test_dispatch_refuses_partial_or_ambiguous_continuations(self):
        (self.root / "child.md").write_text(self.source)
        parent = self.source.replace("Work(Work)", "Work(⇉ Child)").replace('"#work"', '"child.md"')
        edges = "    Work -->|local success| Done(((Complete)))\n    Work -->|local failure| Failed(((Failed)))"
        invalid = [
            "    Work -->|complete| Done",
            "    Work --> Join\n    Work --> Other",
            "    Work --> Join\n    Work -->|complete or failed| Other",
            "    Work -->|complete or failed| Join\n    Work -->|failed| Other",
            "    Work -->|complete| Join\n    Work -->|complete| Other\n    Work -->|failed| Failed",
            "    Work -->| | Join",
        ]
        for continuation in invalid:
            with self.subTest(continuation=continuation), self.assertRaises(AssertionError):
                self.page.write_text(parent.replace(edges, continuation))
                check_dispatches(self.page)

    def test_dispatch_accepts_all_answers_on_one_conditional_edge(self):
        (self.root / "child.md").write_text(self.source)
        parent = self.source.replace("Work(Work)", "Work(⇉ Child)").replace('"#work"', '"child.md"')
        parent = parent.replace(
            "    Work -->|local success| Done(((Complete)))\n    Work -->|local failure| Failed(((Failed)))",
            "    Work -->|complete OR failed| Join",
        )
        self.page.write_text(parent)
        check_dispatches(self.page)

    def test_maintained_authoring_graphs_match_their_contracts(self):
        with self.subTest(source="workflow.md"):
            check_file(ROOT / "workflow.md", consumer="user")
            check_dispatches(ROOT / "workflow.md")
        sources = [*sorted((ROOT / "stages").glob("*.md")), *sorted((ROOT / "trials/stages").rglob("*.md"))]
        for path in sources:
            with self.subTest(source=str(path.relative_to(ROOT))):
                check_file(path, complete="trials" not in path.relative_to(ROOT).parts)
                check_dispatches(path)

    def test_refuses_empty_or_duplicate_visible_names(self):
        invalid = [
            self.source.replace("Done(((Complete)))", "Done((( )))"),
            self.source.replace("Done(((Complete)))", 'Done((("")))'),
            self.source.replace("Failed(((Failed)))", "Failed(((complete)))"),
            self.source.replace("Failed(((Failed)))", 'Failed(((" COMPLETE ")))'),
        ]
        for source in invalid:
            with self.subTest(source=source), self.assertRaises(AssertionError):
                self.page.write_text(source)
                check_file(self.page)

    def test_single_word_and_bare_status_names_are_valid(self):
        self.assertEqual({"Done": "complete", "Failed": "failed"}, check_file(self.page))
        self.page.write_text(self.source.replace("(((Complete)))", '((("Complete")))'))
        self.assertEqual("complete", check_file(self.page)["Done"])

    def test_multiword_bare_status_names_are_valid(self):
        original = self.replies.read_text()
        for status, label in [("all answered", '"All Answered"'), ("review-failed", "Review Failed")]:
            with self.subTest(status=status):
                self.replies.write_text(original.replace(": `complete`", ": `" + status + "`"))
                self.page.write_text(self.source.replace("(((Complete)))", "(((" + label + ")))"))
                self.assertEqual(status, check_file(self.page)["Done"])

    def test_a_contract_lists_each_status_from_one_definition(self):
        other = self.root / "other.md"
        other.write_text("# Other\n\n## Failed\n\nWhere other work stops: `failed`, then its reason.\n")
        routed = self.source.replace(
            "- [failed result](replies.md#failed)",
            "- [failed result](replies.md#failed)\n- [other failure](other.md#failed)",
        )
        routed = routed.replace(
            "    Work -->|local failure| Failed(((Failed)))",
            "    Work -->|local failure| Failed(((Failed)))\n    Work -->|other failure| OtherFailed(((Other Failed)))",
        )
        routed = routed.replace(
            '    click Failed href "replies.md#failed"',
            '    click Failed href "replies.md#failed"\n    click OtherFailed href "other.md#failed"',
        )
        self.page.write_text(routed)
        with self.assertRaises(AssertionError):
            check_file(self.page)
        with self.assertRaises(AssertionError):
            contract_answers(self.page)

    def test_file_reviewer_has_succeeded_reply_and_matching_stand_in(self):
        stage = ROOT / "stages/review-workflow-file.md"
        stand_in = ROOT / "trials/stages/review-workflow-file.md"
        self.assertEqual({"succeeded", "failed"}, set(contract_answers(stage)))
        self.assertEqual(contract_answers(stage), contract_answers(stand_in))
        self.assertEqual({"Read": "succeeded", "Failed": "failed"}, check_file(stage))
        self.assertEqual({"Read": "succeeded", "Failed": "failed"}, check_file(stand_in))
        for folder in ["stages", "trials/stages", "trials/shims"]:
            self.assertFalse((ROOT / folder / "read-workflow-file.md").exists())
            self.assertTrue((ROOT / folder / "review-workflow-file.md").is_file())

    def test_file_review_fan_out_joins_child_replies_into_the_review(self):
        parent = ROOT / "stages/review-workflow.md"
        text = parent.read_text()
        self.assertIn("Fork --> Read(⇉ Review Workflow File)", text)
        self.assertIn("Join --> Merge(Merge File Reviews)", text)
        self.assertIn("Merge -->|all file checks complete| Span(Read Rules Across Files)", text)
        self.assertIn("Merge -->|file check failed| Close", text)
        self.assertIn("retaining each failure reason or the file whose check stopped before its reply", text)
        self.assertIn("Span --> Close", text)
        self.assertEqual({"reviewed", "failed"}, set(contract_answers(parent)))


if __name__ == "__main__":
    unittest.main()
