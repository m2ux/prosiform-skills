"""Hold each rule lead to one statement across the references, every link to a target that resolves,
and every link of the skill's sources to a plain label and target that never names the slice's workflow shape."""

import re
import tempfile
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
REFERENCES = ROOT / "references"
LEAD = re.compile(r"^- \*\*(.+?)\*\*", re.M)
FENCE = re.compile(r"^(```|~~~).*?^\1\s*$", re.M | re.S)
CODE = re.compile(r"(`+)(?:(?!\1).)+?\1", re.S)
LINK = re.compile(r"!?\[(?:[^\]\\]|\\.)*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$", re.M)
MARK = chr(96)
LABELLED = re.compile(r"!?\[((?:[^\]\\]|\\.)*)\]\(([^)]*)\)")
SHAPE = "workflow-shape.md"


def leads(text):
    """The bold lead of every rule bullet, as its normalised statement."""
    return [normal(m.group(1)) for m in LEAD.finditer(text)]


def normal(lead):
    return re.sub(r"\s+", " ", lead.strip().rstrip(".")).casefold()


def prose(text):
    """The text outside code fences and inline code, where links are authored."""
    return CODE.sub("", FENCE.sub("", text))


def slug(heading):
    heading = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)
    heading = re.sub(r"[`*_]", "", heading).strip().casefold()
    return re.sub(r"\s", "-", re.sub(r"[^\w\s-]", "", heading))


def slugs(text):
    """The anchor of each heading outside code fences, with the suffixes a repeat takes."""
    seen, found = {}, set()
    for match in HEADING.finditer(FENCE.sub("", text)):
        base = slug(match.group(2))
        count = seen.get(base, 0)
        seen[base] = count + 1
        found.add(base if count == 0 else f"{base}-{count}")
    return found


def broken_links(path):
    """Each relative link or anchor of a document that names nothing."""
    text = path.read_text()
    problems = []
    for target in LINK.findall(prose(text)):
        parts = urlsplit(target)
        if parts.scheme or parts.netloc:
            continue
        document = path if not parts.path else (path.parent / unquote(parts.path)).resolve()
        if not document.is_file():
            problems.append(f"{target}: no file {document}")
        elif parts.fragment and unquote(parts.fragment) not in slugs(document.read_text()):
            problems.append(f"{target}: no heading {parts.fragment} in {document.name}")
    return problems


def marked_links(text):
    """Each link outside code fences whose label or target holds a code mark."""
    return [m.group(0) for m in LABELLED.finditer(FENCE.sub("", text)) if MARK in m.group(1) + m.group(2)]


def shape_links(text):
    """Each link that names a workflow-shape artifact, the skill's statement of the shape being its references."""
    return [target for target in LINK.findall(prose(text)) if urlsplit(target).path.endswith(SHAPE)]


def duplicates(documents):
    """Each lead stated more than once across the documents, with where."""
    where = {}
    for name, text in documents.items():
        for lead in leads(text):
            where.setdefault(lead, []).append(name)
    return {lead: names for lead, names in where.items() if len(names) > 1}


class ReferenceTests(unittest.TestCase):
    def setUp(self):
        self.paths = sorted(REFERENCES.glob("*.md"))
        self.documents = {path.name: path.read_text() for path in self.paths}

    def test_the_five_references_exist(self):
        self.assertEqual(
            ["contracts-and-dispatch.md", "flow.md", "headings-and-sections.md", "trials.md", "wording.md"],
            [path.name for path in self.paths],
        )

    def test_every_rule_bullet_opens_with_a_bold_lead(self):
        for name, text in self.documents.items():
            for line in re.findall(r"^- .*$", text, re.M):
                self.assertRegex(line, r"^- \*\*[^*]+\*\* ", f"{name}: {line[:60]}")

    def test_no_lead_is_stated_twice(self):
        self.assertEqual({}, duplicates(self.documents))

    def test_every_relative_link_and_anchor_resolves(self):
        for path in self.paths:
            self.assertEqual([], broken_links(path), path.name)

    def test_an_edge_condition_pointing_back_at_an_unstated_value_departs(self):
        rule = next(
            line
            for line in self.documents["flow.md"].splitlines()
            if line.startswith("- **An edge's condition names what to test.**")
        )
        self.assertIn("points back at that value without stating it", rule)
        self.assertIn("it names the producer, not the value", rule)

    def test_each_reference_declares_a_group_and_a_rules_section(self):
        for name, text in self.documents.items():
            self.assertTrue(text.startswith("---\nprosiform:\n  default:\n    group: {artifacts: 1}\n---\n"), name)
            self.assertIn("\n## Rules\n", text, name)


class SourceTests(unittest.TestCase):
    def setUp(self):
        self.sources = {str(path.relative_to(ROOT)): path.read_text() for path in sorted(ROOT.rglob("*.md"))}

    def test_no_link_holds_a_code_mark(self):
        found = {name: marked_links(text) for name, text in self.sources.items() if marked_links(text)}
        self.assertEqual({}, found)

    def test_no_source_links_a_workflow_shape_artifact(self):
        found = {name: shape_links(text) for name, text in self.sources.items() if shape_links(text)}
        self.assertEqual({}, found)


class CheckTests(unittest.TestCase):
    """The checks fail on the defects they name."""

    def test_a_repeated_lead_is_reported_across_files(self):
        found = duplicates({"a.md": "- **One rule.** x\n", "b.md": "- **one  Rule** y\n- **Two.** z\n"})
        self.assertEqual({"one rule": ["a.md", "b.md"]}, found)

    def test_a_missing_file_and_a_missing_anchor_are_reported(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "other.md").write_text("# Other\n\n## Known Part\n")
            page = root / "page.md"
            page.write_text(
                "# Page\n\n[a](other.md#known-part) [b](gone.md) [c](other.md#unknown) [d](#page) [e](#nowhere)\n"
                "[f](https://example.com/x#y) `[g](gone.md)`\n"
            )
            problems = broken_links(page)
        self.assertEqual(3, len(problems), problems)
        self.assertTrue(any("gone.md" in p and "no file" in p for p in problems))
        self.assertTrue(any("#unknown" in p for p in problems))
        self.assertTrue(any("#nowhere" in p for p in problems))

    def test_a_code_mark_in_a_label_or_target_is_reported(self):
        tick = MARK
        page = (
            f"[{tick}review.md{tick}](a.md#template) [plain](a.md) [b](a{tick}x{tick}.md)\n"
            f"{tick}[c](a.md){tick}\n{tick * 3}\n[{tick}d{tick}](a.md)\n{tick * 3}\n"
        )
        self.assertEqual([f"[{tick}review.md{tick}](a.md#template)", f"[b](a{tick}x{tick}.md)"], marked_links(page))

    def test_a_link_to_a_workflow_shape_artifact_is_reported(self):
        page = (
            "[flow](../../other-skill/artifacts/workflow-shape.md#flow) [rules](references/flow.md#graph-reading)\n"
            "[shape](https://example.com/skills/x/artifacts/workflow-shape.md#contract-rules)\n"
        )
        self.assertEqual(2, len(shape_links(page)))


if __name__ == "__main__":
    unittest.main()
