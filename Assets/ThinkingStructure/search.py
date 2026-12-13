# -*- coding: utf-8 -*-
"""Search the thinking structure. Both passes are BM25: one uses the original words, one expands the query first. Ranks merge with RRF, then tighten by coverage of the original words."""
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
K1 = 1.2
B = 0.75
RRF_K = 60
POOL = 15
TOP = 5

GROUPS = [
    ["level0", "level 0"],
    ["level1", "level 1"],
    ["level2", "level 2"],
    ["level3", "level 3"],
    ["level4", "level 4"],
    ["blink"],
    ["breath"],
    ["jump"],
    ["skybox", "sky"],
    ["keys", "keyboard"],
    ["portal", "dreamportal"],
    ["narration", "hint"],
    ["fireflies", "firefly"],
    ["fog"],
    ["steps"],
]

PIECE = re.compile(r"[A-Za-z][A-Za-z0-9_]*|\d+(?:\.\d+)?|[\u4e00-\u9fff]+")


def pieces(text):
    found = []
    for match in PIECE.finditer(text):
        token = match.group(0)
        if token[0].isascii() and token[0].isalpha():
            found.append(token.lower())
        elif token[0].isdigit():
            found.append(token)
        else:
            if len(token) <= 6:
                found.append(token)
            if len(token) >= 2:
                found.extend(token[i : i + 2] for i in range(len(token) - 1))
    return found


def sections(text):
    title = "Opening"
    buf = []
    blocks = []
    for line in text.splitlines():
        if line.startswith("#"):
            body = "\n".join(buf).strip()
            if body:
                blocks.append((title, body))
            title = line.strip()
            buf = []
        else:
            buf.append(line)
    body = "\n".join(buf).strip()
    if body:
        blocks.append((title, body))
    return blocks


def load_chunks():
    chunks = []
    files = [ROOT / "Directory.md"]
    chain = ROOT / "ThoughtChain.md"
    files.append(chain)
    files.extend(sorted((ROOT / "FunctionLibrary").glob("*.md")))
    files.extend(sorted((ROOT / "ResourceLibrary").glob("*.md")))
    for path in files:
        text = path.read_text(encoding="utf-8")
        if path.name == "ThoughtChain.md":
            marker = "## Nodes"
            if marker in text:
                text = text[text.index(marker) :]
            else:
                continue
        entry = ""
        for line in text.splitlines():
            if line.startswith("Directory entry:"):
                entry = line
                break
        relative = path.relative_to(ROOT).as_posix()
        for title, body in sections(text):
            prefix = f"File: {relative}\n{entry}\n{title}\n"
            chunks.append(
                {
                    "path": relative,
                    "title": title,
                    "body": body,
                    "search": prefix + body,
                }
            )
    return chunks


def bm25(query_tokens, docs):
    total = len(docs)
    counts = []
    lengths = []
    df = {}
    for doc in docs:
        bag = {}
        for token in doc:
            bag[token] = bag.get(token, 0) + 1
        counts.append(bag)
        lengths.append(sum(bag.values()))
        for token in bag:
            df[token] = df.get(token, 0) + 1
    avg = sum(lengths) / total if total else 1
    scores = []
    for index, bag in enumerate(counts):
        score = 0.0
        for token in query_tokens:
            freq = bag.get(token, 0)
            if freq == 0:
                continue
            n = df.get(token, 0)
            idf = math.log(1 + (total - n + 0.5) / (n + 0.5))
            denom = freq + K1 * (1 - B + B * lengths[index] / avg)
            score += idf * (freq * (K1 + 1)) / denom
        scores.append(score)
    return scores


def ranks(scores):
    order = sorted(range(len(scores)), key=lambda i: -scores[i])
    placed = {}
    rank = 0
    for index in order:
        if scores[index] <= 0:
            continue
        rank += 1
        placed[index] = rank
    return placed


def expand(query):
    folded = query.lower()
    extra = []
    hit_groups = []
    for group in GROUPS:
        if any(alias.lower() in folded for alias in group):
            hit_groups.append(group)
            extra.extend(group)
    return query + " " + " ".join(extra), hit_groups


def coverage(chunk, groups, leftovers):
    text = chunk.lower()
    total = len(groups) + len(leftovers)
    if total == 0:
        return 0.0
    hits = 0
    for group in groups:
        if any(alias.lower() in text for alias in group):
            hits += 1
    tokens = set(pieces(chunk))
    for token in leftovers:
        if token in tokens:
            hits += 1
    return hits / total


def once(tokens):
    return list(dict.fromkeys(tokens))


def leftovers(query, groups):
    covered = set()
    for group in groups:
        covered.update(pieces(" ".join(group)))
    return once(token for token in pieces(query) if token not in covered)


def search(query):
    chunks = load_chunks()
    expanded, groups = expand(query)
    raw_docs = [pieces(chunk["search"]) for chunk in chunks]
    raw_scores = bm25(once(pieces(query)), raw_docs)
    wide_scores = bm25(once(pieces(expanded)), raw_docs)
    raw_rank = ranks(raw_scores)
    wide_rank = ranks(wide_scores)
    fused = []
    for index in range(len(chunks)):
        score = 0.0
        if index in raw_rank:
            score += 1 / (RRF_K + raw_rank[index])
        if index in wide_rank:
            score += 1 / (RRF_K + wide_rank[index])
        if score > 0:
            fused.append((index, score))
    fused.sort(key=lambda item: -item[1])
    pool = fused[:POOL]
    rest = leftovers(query, groups)
    ordered = []
    for index, score in pool:
        ordered.append(
            (
                coverage(chunks[index]["search"], groups, rest),
                score,
                index,
            )
        )
    ordered.sort(key=lambda item: (-item[0], -item[1]))
    return chunks, groups, ordered[:TOP]


def excerpt(body):
    for line in body.splitlines():
        line = line.strip()
        if line and not line.startswith("Directory entry"):
            return line[:80]
    return ""


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8")
    query = " ".join(argv).strip()
    if not query:
        raise SystemExit("Usage: python search.py words to find")
    chunks, groups, hits = search(query)
    print(f"Query: {query}")
    if groups:
        print("Expanded: " + "; ".join(" / ".join(group) for group in groups))
    if not hits or hits[0][0] < 1:
        print("No passage covers every original term. A passage with coverage below 1 is not an existing feature.")
    for place, (cover, score, index) in enumerate(hits, start=1):
        chunk = chunks[index]
        print(
            f"{place}. coverage {cover:.2f}  fused {score:.4f}  {chunk['path']}  {chunk['title']}"
        )
        print(f"   {excerpt(chunk['body'])}")


if __name__ == "__main__":
    main(sys.argv[1:])
