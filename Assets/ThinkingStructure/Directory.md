# Directory

This is the dictionary for the knowledge base. When a function needs to be written, check this directory for a corresponding entry. If there is one, link to it and expand that entry. If there is not, create a new entry.

The thought chain is a summary. It helps a long, deep line of thought, keeps track of what has been done, and records what you have said. The function library records and improves functions. When a new function is finished, the process of how it was made is recorded there, and a repeated task can be reused directly. The resource library is a reference for carrying a function out better. It stores helpful videos and written materials you have seen on various platforms.

When moving to another project, keep this usage, the algorithm in the thought chain, and an empty weight table. Clear the previous project's content from the function library and the resource library, then fill them again with that project's own functions.

## Retrieval order

Read in this order:

1. Thought chain. Read what you have said, from the highest weight to the lowest, then read what has been done.
2. This directory. Before writing a function, look it up in the table below.
3. Function library. When you do not yet know which file to open, follow `Search.md` and run `search.py`, and open only the files it names. On every change, also open Principles and Responsibilities.
4. Resource library. Open one only when search names it, or when this change needs a video or a written note already stored there. A stored resource does not change a function unless you ask for one sentence to be written into the function library.

Sentences in the function library are the original development document. Each sentence stands. They outrank habit and convenience, and they outrank the short sentences in the thought chain and in the resource library. If a feature file and the code disagree, or a number or a step is missing, stop and ask.

## Writing a feature

Look in the table below first.

- An existing entry: link to it and expand only that one file.
- No entry: add a row first, with the entry id, the name, and the new file in the function library, then write the feature into that new file.

The sentences "write the lesson into this file" and "add the missing check to this file" in Principles stay as written. When carrying them out: put the feature text in the one feature file the directory points to, and append the important node to the thought chain. Do not continue a second copy after Principles.

A feature changes only when the user has changed the idea. Do not turn a reference into a new feature.

## Function entries

| id | Entry | Location | When to open |
| --- | --- | --- | --- |
| F-Principles | Hard constraints before a change: the duty to read, ask when it is unclear, scene geometry, forbidden items, add the missing check after a wrong change, write the record when finished | FunctionLibrary/Principles.md, the first half, through RECORD | Every change |
| F-Simple | The simplest method, the camera stays at the scene pose, rigidbody and gravity, do not generate a level in code | The SIMPLE section of FunctionLibrary/Principles.md | Every change |
| F-Responsibilities | The single location of each job | FunctionLibrary/Responsibilities.md | Every change |
| F-Models | Models on a saved level | FunctionLibrary/Models.md | When making a model, a texture, or a Meshy asset |
| F-Keys | 27 keys and five functions | FunctionLibrary/Keys.md | When changing keys, the keyboard, blink, breath, or first person |
| F-Dialogue | The bottom dialogue box and the words on the pictures | FunctionLibrary/Dialogue.md | When changing the dialogue box or the dialogue face |
| F-Level0 | Level 0 | FunctionLibrary/Level0.md | When changing level 0 |
| F-Level1 | Level 1 | FunctionLibrary/Level1.md | When changing level 1 |
| F-Level2 | Level 2 | FunctionLibrary/Level2.md | When changing level 2 |
| F-Level3 | Level 3. The start of the file is the original SIMPLE sentence about not making a second level 3. LEVEL 3 follows it | FunctionLibrary/Level3.md | When changing level 3 |
| F-Level4 | Level 4 | FunctionLibrary/Level4.md | When changing level 4 |
| F-Flow | Level order and input entry points | FunctionLibrary/Flow.md | When changing a level change or an input entry point |
| F-NotDone | What is explicitly not built yet | FunctionLibrary/NotDone.md | Before adding new content |
| F-Modeling | Modeling order: find references and ask, then the white mesh, then the prompt, then the model. Every time, tell the user which information is still missing. Render and edit models with the local Blender. A picture for the user must appear in the conversation. When the acceptance criteria are already written, do not stop at the question, and do not end before the work is finished | FunctionLibrary/Modeling.md | When building a model, writing a material prompt, sending work to Meshy, rendering or editing a model in Blender, or showing the user a picture |

## Resource entries

| Reference | Location | When to open |
| --- | --- | --- |
| Why a game designer builds their own harness | ResourceLibrary/WhyGameDesignersBuildTheirOwnHarness.md | When the theory in that video is needed |
| Glow, fireflies, and a pure night sky | ResourceLibrary/GlowFirefliesAndNightSky.md | When looking at glow, fireflies, or a pure night-sky preview for the level 1 grass |
| Fog | ResourceLibrary/Fog.md | When looking at a fog model or a ground-fog preview |
| Bed | ResourceLibrary/Bed.md | When looking at a bed-model preview |
| Table and a rigged character | ResourceLibrary/TableAndCharacters.md | When looking at a table, or a character model with rigged motion |
| Square blocks | ResourceLibrary/BlockObjects.md | When looking at square block objects |
| Anime and game characters | ResourceLibrary/AnimeAndGameCharacters.md | When looking at sources and previews of anime and game characters |
| A real spacesuit | ResourceLibrary/SpacesuitMaterials.md | When looking at what a real spacesuit looks like and what it is made of |
| Stronger AI search | ResourceLibrary/StrongerAISearch.md | When reading the search notes, or when changing `search.py` |
| Fishbowl astronaut | ResourceLibrary/FishbowlAstronaut.md | When looking at the shape and the water of an astronaut whose head is a sealed fishbowl |
