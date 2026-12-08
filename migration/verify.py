#!/usr/bin/env python3
"""Vérification hors ligne de la livraison documentaire 09A. Python 3.9+ et Git."""
import csv
import hashlib
import io
import json
import os
from pathlib import Path
import posixpath
import re
import subprocess
import sys
from collections import Counter

if not __debug__:
    raise SystemExit("Exécuter sans optimisation Python.")
if any(k in os.environ for k in ("GIT_DIR", "GIT_INDEX_FILE", "GIT_WORK_TREE",
                                 "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES",
                                 "GIT_COMMON_DIR", "GIT_NAMESPACE", "GIT_SHALLOW_FILE")):
    raise SystemExit("Utiliser des magasins indépendants sans redirection Git.")
os.environ.update(GIT_OPTIONAL_LOCKS="0", GIT_NO_REPLACE_OBJECTS="1",
                  GIT_ALLOW_PROTOCOL="", GIT_NO_LAZY_FETCH="1")

BASE = "23a80e9e43ec57871b0205628e01f20d03eb3257"
TREE = "37acfc4dd97135f2b70acd5d61c85b91293179ab"
PUBLIC = "https://github.com/NaviStorm/NovaOS/blob/"
DOC = "novaOS/docs/novakeystore/"
API = "novaOS/docs/api-publiques/"
LANG = ("fr", "en")
DOCS = [DOC + "contrat." + lang + ".md" for lang in LANG]
NOTICE = "novaOS/LICENSE"
FILES = sorted(DOCS + [NOTICE])
LISTS = ("da305086e11d6fb836dd20d72bd2e35cebf72ba82bdb6c6f7bca68122b2dd43d",
         "244ed8633d5f4d2f6b32b408b29d62f2775528edd4cdd210f867de3691e25cc7")
FIRST = "995aad4dbec8d722f276ac0f9134917738189e86"
FS = "5216a8008ffb96a18d2df03f228acb9d10bd2bce"
RECOVERY = "novaFS/docs/novafs-recovery.md"
OLD_NOTICE = "ded57a4734ba3d008b819e57821ed87afd6c9807"
SIDE = ["797c132921feaceb7b5c10dbf0b5c0b65bac5e02",
        "cc4f80099881c580d7c8d3632b55a0ee641fa7be"]
REVIEW = "components/raccordement/novaauth/retrait/"
MANIFEST = "984fb0735780eecaf6424c05139947c40b9297d1c37a1a176dba2be58f193cde"
GUIDES = ["README.md", "README.en.md"]
ADDED = GUIDES + ["migration/history.tsv", "migration/inventory.json",
                  "migration/verify.py", "migration/SHA256SUMS"]


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), "--no-replace-objects", *args])


def text(repo, *args):
    return git(repo, *args).decode().strip()


def blob(repo, rev, path):
    return git(repo, "cat-file", "blob", rev + ":" + path)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def sums(items):
    return "".join(digest(items[n]) + "  " + n + "\n" for n in sorted(items)).encode()


def entries(repo, rev, paths=()):
    result = {}
    for row in git(repo, "ls-tree", "-rz", rev, "--", *paths).split(b"\0")[:-1]:
        fields, path = row.decode().split("\t", 1)
        mode, kind, oid = fields.split()
        assert kind == "blob" and mode == "100644" and path not in result, path
        result[path] = oid
    return result


def oid(kind, data):
    return hashlib.sha1(f"{kind} {len(data)}\0".encode() + data).hexdigest()


def project(source, emit):
    """Recalcul des objets sans copier de parent du dépôt source."""
    def record(kind, data):
        key = oid(kind, data)
        emit(kind, key, data)
        return key

    def subtree(items):
        children = {}
        for path, key in items.items():
            head, sep, rest = path.partition("/")
            children.setdefault(head, {})[rest] = key
        raw = bytearray()
        for name in sorted(children, key=lambda n: n + ("" if "" in children[n] else "/")):
            child = children[name]
            if "" in child:
                assert len(child) == 1
                mode, key = "100644", child[""]
            else:
                mode, key = "40000", subtree(child)
            raw.extend((mode + " " + name).encode() + b"\0" + bytes.fromhex(key))
        return record("tree", bytes(raw))

    assert text(source, "rev-parse", BASE + "^{tree}") == TREE
    graph = text(source, "rev-list", "--reverse", "--topo-order", "--parents", BASE)
    mapping, states, parents, rows = {}, {}, {}, {}
    cached = set()
    for line in graph.splitlines():
        original, *previous = line.split()
        items = entries(source, original, FILES)
        candidates = sorted({mapping[x] for x in previous if mapping[x]})
        # Une branche latérale déjà contenue dans une autre n'ajoute pas de parent.
        keep = [x for x in candidates if not any(x in parents[y] for y in candidates)]
        if not items:
            assert not keep
            mapped, reason = "", "outside"
        elif len(keep) == 1 and states[keep[0]] == items:
            mapped, reason = keep[0], "unchanged"
        else:
            assert len(keep) <= 1, "Revoir toute fusion qui contribue deux états distincts."
            for key in items.values():
                if key not in cached:
                    assert record("blob", git(source, "cat-file", "blob", key)) == key
                    cached.add(key)
            raw = git(source, "cat-file", "commit", original)
            assert oid("commit", raw) == original
            header, message = raw.split(b"\n\n", 1)
            lines = header.splitlines()
            assert [x.split()[0] for x in lines] == (
                [b"tree"] + [b"parent"] * len(previous) + [b"author", b"committer"])
            assert [x.decode().split()[1] for x in lines[1:-2]] == previous
            new = ["tree " + subtree(items)] + ["parent " + p for p in keep]
            body = b"\n".join([x.encode() for x in new] + lines[-2:]) + b"\n\n" + message
            mapped, reason = record("commit", body), "projected"
            states[mapped] = items
            parents[mapped] = set(keep) | set().union(*(parents[x] for x in keep))
        mapping[original] = mapped
        rows[original] = (original, ",".join(previous), mapped, reason)
    assert len(mapping) == 663 and not set(SIDE).intersection(mapping)
    assert set(states) == parents[mapping[BASE]] | {mapping[BASE]}
    table = "source\tparents\tprojection\treason\n" + "".join(
        "\t".join(rows[h]) + "\n" for h in sorted(rows))
    return mapping[BASE], table.encode(), dict(Counter(x[-1] for x in rows.values()))


def evidence(source, projection, table, reasons):
    def read(path, rev=BASE):
        return blob(source, rev, path)

    def metadata(path, rev=BASE):
        raw = read(path, rev)
        return dict(blob=entries(source, rev, [path])[path], mode="100644",
                    bytes=len(raw), sha256=digest(raw))

    data = {n: read(n) for n in FILES}
    imported = {n: metadata(n) for n in FILES}
    assert (digest(sums({n: data[n] for n in DOCS})), digest(sums(data))) == LISTS
    sdk = json.loads(read("components/novasdk.lock.json"))
    assert sdk["files"][NOTICE] == imported[NOTICE]
    assert data[NOTICE] == read("LICENSE", OLD_NOTICE)
    for n in ("components/LICENSE", API + "reference/licences/NovaOS-MIT.txt"):
        assert data[NOTICE] == read(n)
    assert data[NOTICE].startswith(b"MIT License\n\nCopyright (c) 2026 NaviStorm")
    assert read(RECOVERY, FS) == read(RECOVERY, FIRST)
    for rev in SIDE:
        assert entries(source, rev, DOCS) == entries(source, FIRST, DOCS)

    def rows(path, rev=BASE):
        return list(csv.DictReader(io.StringIO(read(path, rev).decode())))

    register = API + "registre.csv"
    catalogue = API + "catalogue/historique-natif.csv"
    registry = rows(register)
    assert len(registry) == 257 and len({r["domain"] for r in registry}) == 17
    references = [r["id"] for r in registry if r["evidence"] == DOCS[0]]
    ks = [r for r in registry if r["domain"] == "keystore"]
    assert len(ks) == len({r["id"] for r in ks}) == 15
    assert sorted(references) == sorted(["identity.crypto"] + [r["id"] for r in ks])
    historic = [r for r in rows(catalogue) if r["domain"] == "keystore"]
    original = [r for r in rows(register, SIDE[1]) if r["domain"] == "keystore"]
    assert len(historic) == len(original) == 15
    status = dict(owner="NovaKeyStore", implementation="proposed", abi="IPC-proposed",
                  stability="design", target="pre-v0.30.0", qualification="not-run",
                  native_selectors="-", docs_fr="design", docs_en="design")
    operations = {}
    for r in ks:
        assert all(r[k] == val for k, val in status.items())
        assert r["api"].startswith("proposal:keystore.")
        op = r["api"].split(".")[-1]
        assert r["id"] == "keystore." + ("audit" if op == "watch" else op)
        assert [x["api"] for x in original if x["id"] == r["id"]] == [r["api"]]
        cat, = [x for x in historic if x["id"] == "nova." + r["id"]]
        assert cat["declaration"] == r["api"] and cat["reference"] == PUBLIC + SIDE[1] + "/" + register
        assert cat["implementation"] == "proposed" and cat["qualification"] == "not-run"
        operations[op] = dict(id=r["id"], api=r["api"], authority=r["authority"])

    links = {}
    for lang, path in zip(LANG, DOCS):
        raw = data[path].decode()
        code = chr(96)
        names = [name for line in raw.splitlines() if line.startswith("| " + code)
                 for name in re.findall(code + r"([a-z]+)" + code, line.split("|")[1])]
        assert len(names) == 15 and sorted(names) == sorted(operations)
        for pos, name in enumerate(names, 1):
            operations[name][lang + "_position"] = pos
        old = read(path, FIRST).decode()
        assert read(API + "contrat." + lang + ".md", FIRST)
        assert old.replace("../../../" + RECOVERY, PUBLIC + FS + "/" + RECOVERY) == raw
        local, outside = {}, []
        for ref in re.findall(r"\]\(([^)]+)\)", raw):
            if ref.startswith(PUBLIC):
                assert ref == PUBLIC + FS + "/" + RECOVERY
                local[ref] = metadata(RECOVERY, FS)
            elif ref.startswith("https://"):
                outside.append(ref)
            else:
                target = posixpath.normpath(posixpath.join(DOC, ref))
                assert target in DOCS + [API + "contrat." + lang + ".md"]
                local[ref] = dict(target=target, shipped=target in FILES, **metadata(target))
        assert len(local) == 3 and len(outside) == 3
        links[path] = dict(git=local, external_not_checked=outside)

    manifest = read(REVIEW + "SHA256SUMS")
    assert digest(manifest) == MANIFEST
    checks = [line.split("  ", 1) for line in manifest.decode().splitlines()]
    assert len(checks) == len({n for _, n in checks}) == 20
    for expected, n in checks:
        assert digest(read(n)) == expected, n
    proof = REVIEW + "evidence/abi.txt"
    assert proof in dict((n, h) for h, n in checks)
    log = read(proof).decode()
    for token in ("Ran 9 tests", "48 sélecteurs", "Ran 5 tests",
                  "test_contrat_novakeystore_dans_les_deux_langues"):
        assert token in log
    return dict(base=BASE, tree=TREE, projection=projection, reasons=reasons,
                history_sha256=digest(table), files=imported, notice=NOTICE,
                sdk_notice_owner_commit=sdk["commit"], contracts_sha256=LISTS[0],
                with_notice_sha256=LISTS[1], prior_notice=OLD_NOTICE + ":LICENSE",
                lateral_sources=SIDE, status=status, operations=operations, links=links,
                evidence_readers=sorted(references), register=metadata(register),
                catalogue=metadata(catalogue), reused_08C=dict(manifest=MANIFEST,
                proof=proof, sha256=digest(read(proof)), replayed=False))


def check(source, delivery, rev):
    for repo in (source, delivery):
        assert text(repo, "rev-parse", "--is-shallow-repository") == "false"
        assert not text(repo, "for-each-ref", "refs/replace")
        gitdir = Path(text(repo, "rev-parse", "--absolute-git-dir"))
        assert not (gitdir / "info/grafts").exists()
        for name in ("alternates", "http-alternates"):
            assert not (gitdir / "objects/info" / name).exists()
    tip = text(delivery, "rev-parse", "--verify", rev + "^{commit}")
    assert set(entries(delivery, tip)) == set(FILES + ADDED)
    git(delivery, "fsck", "--full", "--strict")
    seen = set()

    def compare(kind, key, raw):
        assert git(delivery, "cat-file", kind, key) == raw
        seen.add(key)

    projection, table, reasons = project(source, compare)
    assert text(delivery, "rev-list", "--parents", "-1", tip).split() == [tip, projection]
    assert entries(delivery, projection) == entries(source, BASE, FILES)
    assert entries(delivery, tip, FILES) == entries(source, BASE, FILES)
    assert set(text(delivery, "rev-list", "--objects", "--no-object-names", projection).split()) == seen
    content = {n: blob(delivery, tip, n) for n in FILES + ADDED}
    manifest = content.pop("migration/SHA256SUMS")
    assert sums(content) == manifest
    assert content["migration/history.tsv"] == table
    report = evidence(source, projection, table, reasons)
    assert content["migration/inventory.json"] == (
        json.dumps(report, sort_keys=True, indent=2, ensure_ascii=False) + "\n").encode()
    for guide in GUIDES:
        links = re.findall(r"\]\(([^)]+)\)", content[guide].decode())
        assert all(PUBLIC + BASE + "/" + n in links for n in DOCS)
        for ref in links:
            if ref.startswith(PUBLIC):
                commit, path = ref[len(PUBLIC):].split("/", 1)
                assert re.fullmatch("[0-9a-f]{40}", commit)
                assert blob(source, commit, path)
            else:
                assert ref in FILES + ADDED, ref
    print(json.dumps(dict(commit=tip, tree=text(delivery, "rev-parse", tip + "^{tree}"),
                          projection=projection, history=reasons, operations=len(report["operations"]),
                          manifest_sha256=digest(manifest), entries=len(content)), sort_keys=True))


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit("python3 -IB migration/verify.py NOVAOS [REVISION_09A]")
    check(Path(sys.argv[1]).resolve(), Path(__file__).resolve().parents[1],
          sys.argv[2] if len(sys.argv) == 3 else "HEAD")
