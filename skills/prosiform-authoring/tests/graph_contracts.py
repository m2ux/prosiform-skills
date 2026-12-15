"""Check named flowchart exits against their canonical Contract replies."""

import re
from functools import lru_cache
from pathlib import Path
from urllib.parse import unquote, urlsplit

HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$", re.M)
LINK = re.compile(r'\[([^]]+)\]\(([^)\s]+)(?:\s+"[^"]*")?\)')
TERMINAL = re.compile(r"\b(\w+)\(\(\(([^)]*)\)\)\)")
CLICK = re.compile(r'^\s*click (\w+) href "([^"]+)"', re.M)
EDGE = re.compile(r"^\s*(\w+).*?-->(?:\|([^|]+)\|)?\s*(\w+)", re.M)


def prose(text):
    """Text outside fenced examples, including longer Markdown template fences."""
    result, fence = [], None
    for line in text.splitlines(keepends=True):
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence) and not marker[2].strip():
                fence = None
        elif marker:
            fence = marker[1]
        else:
            result.append(line)
    return "".join(result)


def slug(heading):
    heading = re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", heading)
    heading = re.sub(r"[`*_]", "", heading).strip().casefold()
    return re.sub(r"\s", "-", re.sub(r"[^\w\s-]", "", heading))


@lru_cache(maxsize=32)
def sections(text):
    """Heading anchors and their bodies, including the suffixes repeated headings take."""
    text = prose(text)
    headings = list(HEADING.finditer(text))
    seen, result = {}, {}
    for index, heading in enumerate(headings):
        base = slug(heading[2])
        count = seen.get(base, 0)
        seen[base] = count + 1
        anchor = base if not count else f"{base}-{count}"
        end = next((other.start() for other in headings[index + 1 :] if len(other[1]) <= len(heading[1])), len(text))
        result[anchor] = text[heading.end() : end].strip()
    return result


def resolve(source, target):
    """A local document section's identity and body."""
    parts = urlsplit(target)
    assert not parts.scheme and not parts.netloc and parts.fragment, (source, "reply requires a local section", target)
    path = (source.parent / unquote(parts.path)).resolve() if parts.path else source.resolve()
    assert path.is_file(), (source, "missing reply document", target)
    anchor = unquote(parts.fragment)
    found = sections(path.read_text())
    assert anchor in found, (source, "missing reply section", target)
    return (path, anchor), found[anchor]


def reply_status(body):
    """The literal status after a reply definition's condition or introduction."""
    match = re.search(r":\s*`([^`\n]+)`", body)
    assert match and re.fullmatch(r"[A-Za-z][A-Za-z0-9]*(?:[ -][A-Za-z0-9]+)*", match[1]), (
        "reply definition needs its literal status",
        body,
    )
    return match[1]


def contract_body(path):
    """A source's own or borrowed Contract, with the link-owning document."""
    text = path.read_text()
    own = sections(text)
    if "contract" in own:
        contract, owner = own["contract"], path
    else:
        borrowed = sorted(
            {target for _, target in LINK.findall(prose(text)) if urlsplit(target).fragment == "contract"}
        )
        assert len(borrowed) == 1, (path, "one Contract required")
        (owner, _), contract = resolve(path, borrowed[0])
    return owner, contract


def contract_replies(path):
    """Each canonical reply status with the section identity that defines it, independent of link display labels."""
    owner, contract = contract_body(path)
    answers = sections("# Contract\n" + contract)
    assert "answers" in answers, (path, "Contract Answers required")
    links = LINK.findall(answers["answers"])
    assert links, (path, "Contract Answers needs canonical reply links")
    result = {}
    for _, target in links:
        identity, body = resolve(owner, target)
        status = reply_status(body)
        assert status not in result, (path, "duplicate reply status", status)
        result[status] = {identity}
    return result


def contract_answers(path):
    """A dispatched stage's canonical reply statuses, each defined once, with its section identity."""
    replies = contract_replies(path)
    duplicated = sorted(status for status, identities in replies.items() if len(identities) > 1)
    assert not duplicated, (path, "duplicate reply status", duplicated)
    return {status: next(iter(identities)) for status, identities in replies.items()}


def graph(text):
    match = re.search(r"^```mermaid[^\n]*\n(.*?)^```\s*$", text, re.M | re.S)
    assert match, "Mermaid graph required"
    return match[1]


def check_file(path, *, complete=True, consumer="caller", contract_source=None):
    """Reachable exits select caller replies or user outcome messages."""
    path = Path(path)
    diagram = graph(path.read_text())
    assert consumer in {"caller", "user", "fragment"}, consumer
    if consumer in {"user", "fragment"}:
        _, contract = contract_body(contract_source or path)
        own = sections("# Contract\n" + contract)
        assert {"given", "leaves"} <= set(own), (path, "root Contract needs Given and Leaves")
        if consumer == "user":
            assert not {"answers", "notices"} & set(own), (path, "user root has no machine Answers or global Notices")
        declared = None
    else:
        declared = contract_replies(path)
    terminals = TERMINAL.findall(diagram)
    assert terminals, (path, "result terminals required")
    links = CLICK.findall(diagram)
    assert len(links) == len(dict(links)), (path, "duplicate node link")
    links = dict(links)
    exits, identities = {}, []
    labels = set()
    for node, label in terminals:
        assert node not in exits, (path, "duplicate terminal definition", node)
        name = " ".join(label.strip().strip('"').casefold().split())
        if consumer != "user":
            assert name, (path, "result terminal needs a visible name", node, label)
        if name:
            assert name not in labels, (path, "distinct terminals share one name", node, label)
            labels.add(name)
        assert node in links, (path, "terminal has no reply link", node)
        identity, body = resolve(path, links[node])
        if consumer == "user":
            assert body, (path, "terminal message is empty", node, links[node])
            status = identity[1]
        else:
            status = reply_status(body)
            if declared is not None:
                assert identity in declared.get(status, set()), (
                    path,
                    "terminal does not select its Contract reply",
                    node,
                    links[node],
                )
        exits[node] = status
        identities.append(identity)
    assert len(identities) == len(set(identities)), (path, "distinct terminals share one reply")
    if declared is not None:
        assert set(exits.values()) <= set(declared), (path, "unknown terminal reply")
    if complete and declared is not None:
        replies = {identity for options in declared.values() for identity in options}
        assert set(identities) == replies, (path, "Contract reply has no result terminal", declared, exits)
    edges = EDGE.findall(diagram)
    assert not any(origin in exits for origin, _, _ in edges), (path, "terminal continues work")
    seen, pending = set(), ["Entry"]
    while pending:
        current = pending.pop()
        if current not in seen:
            seen.add(current)
            pending.extend(target for origin, _, target in edges if origin == current)
    assert set(exits) <= seen, (path, "unreachable result terminal")
    sinks = seen - {origin for origin, _, _ in edges}
    assert sinks <= set(exits), (path, "reachable sink is not a result terminal", sinks - set(exits))
    return exits


def check_dispatches(path):
    """A dispatch has one unconditional continuation or unambiguous canonical routes."""
    path = Path(path)
    diagram = graph(path.read_text())
    links = dict(CLICK.findall(diagram))
    edges = EDGE.findall(diagram)
    for node in re.findall(r"\b(\w+)\(⇉ [^)]+\)", diagram):
        assert node in links, (path, "dispatch target required", node)
        child = (path.parent / unquote(urlsplit(links[node]).path)).resolve()
        answers = set(contract_answers(child))
        outgoing = [(conditions, target) for origin, conditions, target in edges if origin == node]
        if len(outgoing) == 1 and not outgoing[0][0]:
            continue
        assert outgoing and all(conditions.strip() for conditions, _ in outgoing), (
            path,
            node,
            "one unconditional continuation or conditional routes required",
            outgoing,
        )
        routes = [
            status.strip() for conditions, _ in outgoing for status in re.split(r"\s+or\s+", conditions, flags=re.I)
        ]
        assert len(routes) == len(set(routes)), (path, node, "ambiguous reply routes", routes)
        assert set(routes) == answers, (path, node, child, routes, answers)
