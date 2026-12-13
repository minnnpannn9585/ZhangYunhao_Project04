# Stronger AI search

This is a reference. It is not a feature of this project. Do not use a sentence from here to change the function library unless the user explicitly asks for that sentence to be written in. The practice already in place in the thinking structure is written in `Search.md`.

## What these sources do in common

When retrieval is poor, the generation step is usually not the poor part. Several sources put the improvement before and after retrieval:

- Before retrieval: rewrite a vague question, expand it, or add other names for the same thing.
- During retrieval: literal match and semantic match each take one path. The literal path is good at numbers, proper names, and identifiers. The semantic path is good at a different wording. The two scores cannot be added directly. Merge the ranks.
- Chunking: a chunk that is too large makes one vector flatten several topics. A chunk that is too small drops the context. Put, in front of the chunk, which piece it comes from and what it is about.
- After retrieval: take more candidates first, then use a slower and more accurate step to keep the truly relevant ones in front. Hand only the kept passages to the model.
- When the candidates do not match the question, drop that result, rewrite the question, and search again. Do not keep writing from the wrong material.

## Videos

Bilibili, Shiian, "Raise RAG accuracy! A close look at hybrid retrieval and rerank", https://www.bilibili.com/video/BV1AUCFYpEis/ , 2024-12-25.

It covers a Dify knowledge base: chunk length and overlap, vector retrieval, full-text retrieval, a hybrid of the two, and rerank. Hybrid retrieval recalls first. Rerank then scores the candidates and the question together again. The video cites Azure AI Search on hybrid retrieval beating vector retrieval alone: https://techcommunity.microsoft.com/t5/ai-azure-ai-services-blog/azure-ai-search-outperforming-vector-search-with-hybrid/ba-p/3929167

Bilibili, "RAG core points (multi-source retrieval + intelligent rerank + advanced tuning)", https://www.bilibili.com/video/BV1vU4JzvEmM/ , 2025-10-10.

The parts of the series that bear directly on search are: do not cut a sentence when chunking, dynamic overlap, how to choose between BM25 and a vector engine, hybrid retrieval, query expansion, HyDE, how to fuse several result paths, and rerank.

Bilibili, "RAG from 0 to 1", https://www.bilibili.com/video/BV1ZqnyztEoq/ , 2025-09-30.

Chapter 9 splits retrieval into sparse and dense, then query enhancement (Query2doc, HyDE, splitting into sub-questions), multiple indexes, fusion, reranking, iterative retrieval, and Self-RAG. Chapter 8 uses Ragas to see whether the retrieved material can really support the answer.

Bilibili, a Chinese repost of Andrew Ng's DeepLearning.AI RAG course, https://www.bilibili.com/video/BV1FsfsBJEtj/ , 2026-02-25.

Modules 2 and 3 cover keyword retrieval (TF-IDF, BM25), semantic retrieval, hybrid search, narrowing the range with metadata first, chunking, cross-encoders, and reranking.

Bilibili, OceanBase and LangChain, "Agentic RAG in practice 4: hybrid retrieval on seekdb", https://www.bilibili.com/video/BV139qQBZEok/ , 2025-12-19.

It puts hybrid retrieval inside agent retrieval: several retrieval methods used together, to raise recall. Episode 3 of the same series is Corrective RAG, with a score and a fallback.

Tencent Cloud developer-community video, "Two-path retrieval + rerank", https://cloud.tencent.com/developer/video/82116 .

One path does vector similarity on the original text. One path does keywords with BM25. Weights then rank the two paths together. The example in the video gives the vector path more weight.

Stanford CS329Z, lecture 3, Diyi Yang, YouTube https://www.youtube.com/watch?v=psLc-46GqY0 . A written digest: https://digest.hustwj.com/youtube/%E6%96%AF%E5%9D%A6%E7%A6%8F%20CS329Z%20%E7%AC%AC%E4%B8%89%E8%AE%B2%EF%BC%9A%E4%BB%8E%20BM25%20%E5%88%B0%E8%83%BD%E8%87%AA%E5%B7%B1%E5%86%B3%E5%AE%9A%E4%BD%95%E6%97%B6%E6%A3%80%E7%B4%A2%E7%9A%84%20RAG

BM25 is still the baseline that needs no training. An exact word is hard for a vector to replace completely. Vector retrieval catches a different wording. The two paths merge with reciprocal rank fusion (RRF), because the raw scores on the two sides cannot be added. Chunks can be a fixed length, overlapped, split by sentence, or given the document's context in front of the chunk. Corrective RAG first gives the retrieval result a confidence: keep it if it matches, rewrite the query and search again if it does not, and do both if it is unclear.

## Article

Anthropic, "Contextual Retrieval", 2024-09-19, https://www.anthropic.com/research/contextual-retrieval

Before a chunk is indexed, add 50 to 100 words of context that say which piece it comes from and what the surroundings are about. The same batch of chunks is indexed both as vectors and as BM25. In their experiment, adding context alone to vector retrieval dropped the failure rate of the top 20 from 5.7% to 3.7%. Adding BM25 dropped it to 2.9%. Taking the top 150 first, then keeping the top 20 with a rerank model, dropped it to 1.9%. Rerank is more accurate, and also slower.

## What was not attached this time

Vector embeddings, HyDE, cross-encoder rerank, and Ragas scoring each need another model or labeled data. This thinking-structure library has only a few dozen files, and the search script does not attach these. Until they are attached, do not call the script's result semantic retrieval or model rerank.
