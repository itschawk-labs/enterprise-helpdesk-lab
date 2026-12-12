#!/usr/bin/env python3
"""
Publication-readiness validator for the Enterprise IT Service Desk Laboratory.

Read-only. Checks a repository tree (default: the repository this script lives in) for:

  1. sensitive content   - instance hostnames, non-reserved email addresses, real private
                           network addresses, Windows profile paths, SIDs, secrets/tokens,
                           raw local password-policy and account values;
  2. evidence integrity  - every path listed in EVIDENCE_INDEX.md exists, and every evidence,
                           screenshot, script, configuration and data file is referenced;
  3. cross-references    - every deliverable cites evidence IDs that exist in the index,
                           and every evidence row cites a deliverable that exists;
  4. markdown links      - relative links resolve;
  5. data files          - JSON parses; CSV row counts match data/import_manifest.json;
  6. diagrams            - the diagram set contains the expected number of Mermaid blocks.

Usage:
    python tools/validate_repository.py                 # validate this repository
    python tools/validate_repository.py --root PATH     # validate another tree (e.g. the public candidate)
    python tools/validate_repository.py --strict        # treat warnings as failures
    python tools/validate_repository.py --forbid "Some Name" --forbid other-term

Standard library only. Exit code 0 = no failures.
"""
import argparse
import csv
import fnmatch
import json
import re
import subprocess
import sys
from pathlib import Path

TEXT_EXT = {".md", ".txt", ".json", ".csv", ".js", ".ps1", ".py", ".mmd", ".gitignore",
            ".gitattributes", ".yml", ".yaml", ".html", ".svg"}
BINARY_EXT = {".jpg", ".jpeg", ".png", ".gif", ".pdf"}
SKIP_DIRS = {".git", "__pycache__", ".venv", "node_modules"}

# --- 1. Sensitive-content rules -------------------------------------------------------------
# Each rule: (id, regex, description, allowlist-callable(path, match) -> bool)
RESERVED_EMAIL_DOMAINS = ("example.com", "example.org", "example.net", "users.noreply.github.com",
                          "anthropic.com")


def _email_allowed(path, m):
    dom = m.group(0).split("@", 1)[1].lower()
    return dom.endswith(RESERVED_EMAIL_DOMAINS) or dom.startswith("<")


def _always_flag(path, m):
    return False


def _rule_files_only(*allowed):
    def check(path, m):
        return any(fnmatch.fnmatch(path, a) for a in allowed)
    return check


SENSITIVE_RULES = [
    ("instance-host", re.compile(r"(?i)\b[a-z0-9-]*\d{3,}[a-z0-9-]*\.service-now\.com\b"),
     "ServiceNow instance hostname", _always_flag),
    ("instance-id", re.compile(r"\bdev\d{5,}\b"), "Personal Developer Instance identifier", _always_flag),
    ("email", re.compile(r"(?i)\b[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}\b"),
     "email address outside reserved/noreply domains", _email_allowed),
    ("private-ipv4-172", re.compile(r"\b172\.(1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3}\b"),
     "RFC 1918 172.16/12 address (the synthetic dataset uses 10.0.0.0/8 only)", _always_flag),
    ("private-ipv4-192", re.compile(r"\b192\.168\.\d{1,3}\.\d{1,3}\b"),
     "RFC 1918 192.168/16 address (the synthetic dataset uses 10.0.0.0/8 only)", _always_flag),
    ("win-profile-path", re.compile(r"(?i)\b[A-Z]:[\\/]+Users[\\/]+(?!<|Public\b|Default\b)[A-Za-z0-9._ -]+"),
     "Windows user-profile path", _always_flag),
    ("sid", re.compile(r"\bS-1-5-21-\d+-\d+-\d+"), "Windows account SID", _always_flag),
    ("private-key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "private key", _always_flag),
    ("aws-key", re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "AWS access key", _always_flag),
    ("github-token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b"), "GitHub token", _always_flag),
    ("jwt", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b"), "JWT", _always_flag),
    ("bearer", re.compile(r"(?i)\bBearer\s+[A-Za-z0-9._~+/=-]{16,}"), "bearer token", _always_flag),
    ("basic-auth", re.compile(r"(?i)\bBasic\s+[A-Za-z0-9+/]{16,}={0,2}"), "basic-auth header", _always_flag),
    ("secret-assign", re.compile(r"(?i)\b(password|passwd|pwd|secret|api[_-]?key|client[_-]?secret|token)\s*[:=]\s*['\"][^'\"\s<]{6,}['\"]"),
     "hard-coded secret", _always_flag),
    ("raw-pw-policy", re.compile(r"(?i)(Minimum password length|Maximum password age \(days\)|Minimum password age \(days\)|Length of password history maintained):\s+(?!<)\S"),
     "raw local password-policy value", _always_flag),
    ("raw-pw-expiry", re.compile(r"(?i)password (expires|last set):?\s+(?!<)\d"), "raw password age/expiry", _always_flag),
    ("raw-cred-count", re.compile(r"(?i)Credential Manager entries for this user:\s+\d"), "raw stored-credential count", _always_flag),
]


def iter_files(root: Path):
    for p in sorted(root.rglob("*")):
        if p.is_dir() or any(part in SKIP_DIRS for part in p.relative_to(root).parts):
            continue
        yield p


def rel(root, p):
    return p.relative_to(root).as_posix()


def is_text(p: Path):
    return p.suffix.lower() in TEXT_EXT or p.name in {".gitignore", ".gitattributes", "LICENSE"}


def read_text(p: Path):
    return p.read_text(encoding="utf-8-sig", errors="replace")


class Report:
    def __init__(self):
        self.fail, self.warn, self.ok = [], [], []

    def add(self, level, area, msg):
        {"FAIL": self.fail, "WARN": self.warn, "OK": self.ok}[level].append((area, msg))


def check_sensitive(root, rep, forbid, self_path):
    hits = 0
    for p in iter_files(root):
        r = rel(root, p)
        if p.resolve() == self_path:
            continue  # this file contains the patterns themselves
        if is_text(p):
            text = read_text(p)
            for n, line in enumerate(text.splitlines(), 1):
                for rid, rx, desc, allowed in SENSITIVE_RULES:
                    for m in rx.finditer(line):
                        if allowed(r, m):
                            continue
                        hits += 1
                        rep.add("FAIL", "sensitive", f"{r}:{n} [{rid}] {desc}: {m.group(0)[:60]}")
                for term in forbid:
                    if term.lower() in line.lower():
                        hits += 1
                        rep.add("FAIL", "sensitive", f"{r}:{n} [forbidden-term] '{term}'")
        elif p.suffix.lower() in BINARY_EXT:
            data = p.read_bytes()
            for rid in ("instance-host", "instance-id", "private-ipv4-172", "private-ipv4-192", "win-profile-path"):
                rx = dict((x[0], x[1]) for x in SENSITIVE_RULES)[rid]
                for m in re.finditer(rx.pattern.encode(), data):
                    hits += 1
                    rep.add("FAIL", "sensitive", f"{r} [{rid}] embedded in binary metadata: {m.group(0)[:40]!r}")
            if b"Exif" in data[:64] and b"GPS" in data[:65536]:
                rep.add("WARN", "sensitive", f"{r} contains EXIF data that may include GPS tags")
    if hits == 0:
        rep.add("OK", "sensitive", "no sensitive-pattern matches in text or image metadata")


# --- 2/3. Evidence index and deliverables ---------------------------------------------------
ROW = re.compile(r"^\|\s*(E\d+[a-z]?)\s*\|\s*([^|]*)\|\s*([^|]*)\|\s*([^|]*)\|")


def expand_ref(ref: str):
    ref = re.sub(r"\(.*?\)", "", ref).strip().strip("`")
    if not ref:
        return None
    # "E71a-E71f_queue_*.jpg" -> glob "E71?_queue_*.jpg"
    ref = re.sub(r"E(\d+)[a-z]-E\1[a-z]", r"E\1?", ref)
    return ref


def check_evidence(root, rep):
    idx = root / "EVIDENCE_INDEX.md"
    dlv = root / "DELIVERABLES.md"
    if not idx.exists() or not dlv.exists():
        rep.add("FAIL", "evidence", "EVIDENCE_INDEX.md or DELIVERABLES.md missing")
        return
    all_files = {rel(root, p) for p in iter_files(root)}
    referenced = set()
    evidence_ids, ev_to_d = set(), {}
    for line in read_text(idx).splitlines():
        m = ROW.match(line)
        if not m:
            continue
        eid, did, _desc, files = (x.strip() for x in m.groups())
        evidence_ids.add(eid)
        ev_to_d[eid] = [d.strip() for d in re.split(r"[,/ ]+", did) if d.strip()]
        for ref in files.split(";"):
            pat = expand_ref(ref)
            if not pat:
                continue
            if pat.endswith("/"):
                matches = {f for f in all_files if f.startswith(pat)}
            elif any(c in pat for c in "*?["):
                matches = {f for f in all_files if fnmatch.fnmatch(f, pat)}
            else:
                matches = {pat} if pat in all_files else set()
            if not matches:
                rep.add("FAIL", "evidence", f"{eid}: referenced path not found: {pat}")
            referenced |= matches
    # orphans
    evidence_roots = ("documentation/evidence/", "screenshots/", "scripts/", "configuration/", "data/")
    md_text = "\n".join(read_text(p) for p in iter_files(root) if p.suffix == ".md")
    for f in sorted(all_files):
        if f.startswith(evidence_roots) and f not in referenced:
            if Path(f).name in md_text or f in md_text:
                continue
            rep.add("WARN", "evidence", f"file not referenced by EVIDENCE_INDEX.md or any document: {f}")
    # deliverables -> evidence
    deliverable_ids = set()
    for line in read_text(dlv).splitlines():
        m = re.match(r"^\|\s*(D\d+)\s*\|", line)
        if not m:
            continue
        deliverable_ids.add(m.group(1))
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        for a, b in re.findall(r"E(\d+)(?:-E?(\d+))?", cells[-1]):
            lo, hi = int(a), int(b or a)
            for n in range(lo, hi + 1):
                if f"E{n:02d}" not in evidence_ids and f"E{n}" not in evidence_ids:
                    if b and n not in (lo, hi):
                        continue  # ranges may include unused IDs
                    rep.add("FAIL", "crossref", f"{m.group(1)} cites E{n:02d}, which is not in EVIDENCE_INDEX.md")
    for eid, ds in ev_to_d.items():
        for d in ds:
            if d.startswith("D") and d not in deliverable_ids:
                rep.add("FAIL", "crossref", f"{eid} cites {d}, which is not in DELIVERABLES.md")
    rep.add("OK", "evidence", f"{len(evidence_ids)} evidence rows, {len(deliverable_ids)} deliverables, "
                              f"{len(referenced)} files referenced from the index")


# --- 4. Markdown links ----------------------------------------------------------------------
LINK = re.compile(r"(?<!\!)\[[^\]]*\]\(([^)\s]+)\)|!\[[^\]]*\]\(([^)\s]+)\)")


def check_links(root, rep):
    bad = 0
    n = 0
    for p in iter_files(root):
        if p.suffix != ".md":
            continue
        text = read_text(p)
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        for m in LINK.finditer(text):
            target = m.group(1) or m.group(2)
            if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                continue
            n += 1
            path = target.split("#", 1)[0]
            if not path:
                continue
            dest = (p.parent / path).resolve()
            if not dest.exists():
                bad += 1
                rep.add("FAIL", "links", f"{rel(root, p)}: broken relative link -> {target}")
    if not bad:
        rep.add("OK", "links", f"{n} relative markdown links resolve")


# --- 5. Data files --------------------------------------------------------------------------
def check_data(root, rep):
    bad = 0
    js = [p for p in iter_files(root) if p.suffix == ".json"]
    for p in js:
        try:
            json.loads(read_text(p))
        except Exception as e:  # noqa: BLE001
            bad += 1
            rep.add("FAIL", "data", f"{rel(root, p)}: JSON does not parse ({e})")
    if not bad:
        rep.add("OK", "data", f"{len(js)} JSON files parse")
    man = root / "data" / "import_manifest.json"
    if man.exists():
        m = json.loads(read_text(man))
        files = m.get("files") or m.get("datasets") or []
        checked = 0
        for f in files:
            name, expected = f.get("file"), f.get("records")
            if not name or expected is None:
                continue
            p = root / name
            if not p.exists():
                rep.add("FAIL", "data", f"manifest lists missing file {name}")
                continue
            with p.open(encoding="utf-8-sig", newline="") as fh:
                rows = sum(1 for _ in csv.DictReader(fh))
            checked += 1
            if rows != expected:
                rep.add("FAIL", "data", f"{name}: {rows} rows, manifest says {expected}")
        if checked:
            rep.add("OK", "data", f"{checked} CSV row counts match data/import_manifest.json")


# --- 6. Diagrams ----------------------------------------------------------------------------
def check_diagrams(root, rep, expected):
    d = root / "documentation" / "diagrams"
    if not d.exists():
        rep.add("FAIL", "diagrams", "documentation/diagrams missing")
        return
    blocks = 0
    for p in sorted(d.glob("*.md")):
        blocks += len(re.findall(r"^```mermaid\s*$", read_text(p), flags=re.M))
    level = "OK" if blocks == expected else "FAIL"
    rep.add(level, "diagrams", f"{blocks} Mermaid diagrams found (expected {expected})")


# --- Git ------------------------------------------------------------------------------------
def check_history(root, rep, forbid):
    """Scan every blob in the object database (reachable or not) and every commit identity."""
    if not (root / ".git").exists():
        rep.add("WARN", "history", "not a Git repository; history not scanned")
        return
    listing = subprocess.run(["git", "-C", str(root), "cat-file", "--batch-all-objects", "--batch-check"],
                             capture_output=True, text=True).stdout.split("\n")
    blobs = [l.split()[0] for l in listing if l.split()[1:2] == ["blob"]]
    commits = [l.split()[0] for l in listing if l.split()[1:2] == ["commit"]]
    hits = 0
    rules = [(rid, rx, desc, allowed) for rid, rx, desc, allowed in SENSITIVE_RULES]
    self_blob = subprocess.run(["git", "hash-object", str(Path(__file__).resolve())],
                               capture_output=True, text=True).stdout.strip()
    for b in blobs:
        if b == self_blob:
            continue
        data = subprocess.run(["git", "-C", str(root), "cat-file", "blob", b], capture_output=True).stdout
        text = data.decode("utf-8", errors="replace")
        if "tools/validate_repository.py" in text[:4000] and "SENSITIVE_RULES" in text:
            continue  # an earlier revision of this validator
        for rid, rx, desc, allowed in rules:
            for m in rx.finditer(text):
                if allowed("", m):
                    continue
                hits += 1
                rep.add("FAIL", "history", f"blob {b[:10]} [{rid}] {desc}: {m.group(0)[:60]}")
        for term in forbid:
            if term.lower() in text.lower():
                hits += 1
                rep.add("FAIL", "history", f"blob {b[:10]} [forbidden-term] '{term}'")
    for c in commits:
        hdr = subprocess.run(["git", "-C", str(root), "cat-file", "commit", c], capture_output=True, text=True).stdout
        for m in SENSITIVE_RULES[2][1].finditer(hdr):
            if not _email_allowed("", m):
                hits += 1
                rep.add("FAIL", "history", f"commit {c[:10]} identity/message email: {m.group(0)}")
    if not hits:
        rep.add("OK", "history", f"{len(blobs)} blobs and {len(commits)} commits in the object database are clean")


def check_git(root, rep):
    if not (root / ".git").exists():
        rep.add("WARN", "git", "not a Git repository")
        return
    def git(*a):
        return subprocess.run(["git", "-C", str(root), *a], capture_output=True, text=True).stdout
    remotes = git("remote").split()
    rep.add("OK" if not remotes else "WARN", "git", f"remotes configured: {remotes or 'none'}")
    status = git("status", "--porcelain")
    rep.add("OK" if not status.strip() else "WARN", "git",
            "working tree clean" if not status.strip() else f"uncommitted changes: {len(status.splitlines())} paths")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--strict", action="store_true", help="warnings count as failures")
    ap.add_argument("--forbid", action="append", default=[], help="extra term that must not appear")
    ap.add_argument("--diagrams", type=int, default=6, help="expected number of Mermaid diagrams")
    ap.add_argument("--history", action="store_true",
                    help="also scan every blob and commit in the Git object database (incl. unreachable)")
    ap.add_argument("--skip", action="append", default=[],
                    choices=["sensitive", "evidence", "links", "data", "diagrams", "git"])
    a = ap.parse_args()
    root = Path(a.root).resolve()
    rep = Report()
    if "sensitive" not in a.skip:
        check_sensitive(root, rep, a.forbid, Path(__file__).resolve())
    if "evidence" not in a.skip:
        check_evidence(root, rep)
    if "links" not in a.skip:
        check_links(root, rep)
    if "data" not in a.skip:
        check_data(root, rep)
    if "diagrams" not in a.skip:
        check_diagrams(root, rep, a.diagrams)
    if "git" not in a.skip:
        check_git(root, rep)
    if a.history:
        check_history(root, rep, a.forbid)
    print(f"Validating {root}")
    for level, items in (("FAIL", rep.fail), ("WARN", rep.warn), ("OK", rep.ok)):
        for area, msg in items:
            print(f"[{level}] {area}: {msg}")
    failed = len(rep.fail) + (len(rep.warn) if a.strict else 0)
    print(f"\nSummary: {len(rep.ok)} OK, {len(rep.warn)} WARN, {len(rep.fail)} FAIL"
          f"{' (strict)' if a.strict else ''} -> {'PASS' if not failed else 'FAIL'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
