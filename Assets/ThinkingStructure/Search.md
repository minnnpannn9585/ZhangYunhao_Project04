# Search

When you do not yet know which file to open, run this in this folder:

```text
python search.py words to find
```

Open only the files it names whose coverage is 1. On every project change, still open Principles and Responsibilities. When the first hit's coverage is not 1, stop and ask. Do not write a nearby passage up as a feature that already exists.

Sources and choices are in `ResourceLibrary/StrongerAISearch.md`. This file only records how to search.

## Four steps

1. Split the function library, the resource library, the directory, and the Nodes section of the thought chain into blocks by heading. Each block starts with the file path, the directory entry, and the heading. The weight table in the thought chain is not searched.
2. The first pass runs BM25 on the original words. `k1 = 1.2`, `b = 0.75`. A run of Han characters is counted as the whole run and as two-character pieces. English and numbers are counted as whole words.
3. When the query contains one name from an alias group, add the other names in that group to the second pass, then run BM25 again.
4. The two passes compare rank only. Merge them with RRF, constant `k = 60`. Keep 15 hits, then score coverage by whether the original word or an alias really appears in the block, and keep 5.

Aliases only connect names already in use, for example level 1 and Level 1, or firefly and fireflies. Do not invent a new name.

This library is small. Both passes scan every block. No vector model and no reranker is attached.
