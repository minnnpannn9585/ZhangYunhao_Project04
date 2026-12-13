# Why a game designer builds their own harness

Source: Qianshui, Bilibili, "[Agent] Why does a game designer need to build their own harness?", short link https://b23.tv/34Gwf9L . The transcript is at https://indienova.com/u/1000water/blogread/38843 .

This is a reference. It is not a feature of this project. Do not use a sentence from here to change the function library unless the user explicitly asks for that sentence to be written in. The behavior-net formula in the video notes is Qianshui's own design frame. It is not a rule of this game.

## The problem to solve

Each time the model is called, it is like walking the maze again from the entrance. A harness is the layer around the model. It does not decide for the model. It changes two things. Memory lets the next start begin from somewhere closer. Judgment criteria make the choice at a fork more accurate.

A general product is loaded with the average of most people. One's own game is not in that average, so this layer has to be built by hand, and the builder has to know how it remembers, how it retrieves knowledge, how it thinks, and how it uses tools.

## Memory

When one reply ends, that stretch of life is cut off. Stuffing the whole chat back in only lets it live in pieces. When the window fills, old content is pushed out.

Useful memory is not a store. A store is a well. The water sits there. Memory has to be like a river: the experience of the last walk flows to the starting point of the next one. When it is used, only the present dipper is taken.

Qianshui's method: one checkpoint every five turns, recording the decision, the options that were rejected, and the things set aside. The checkpoints are then strung into a narrative chain that tells "how we got here". The raw record stays attached to the chain, for looking back. Retrieval uses literal match and semantic match together.

## From knowledge to atoms

A knowledge base only answers "this thing exists in the world". Being able to do it means knowing which way to turn once you are at the fork. Three roads that do not work: storing it is not the same as being able to use it; knowing it is not the same as being able to do it; what was loaded in is most people's judgment.

His conversion has three steps.

1. Gather knowledge into a method. A method splits into three parts: the game skeleton, which asks what effect this mechanic produces; the fictional person, which asks how the player will experience it; and the design philosophy, which asks whether this matches what we believe. A method has to be able to derive a practice, derive a stopping point, and show a corner it does not cover yet. The example he uses is attribution guidance: treat failure as a signal, and a loss hurts self-respect more than a gap does, so remove the loss first.
2. Gather the method into a skill that can be used at once, without deriving it from zero every time.
3. Split the skill into atoms. Design has no fixed process that fits every game. One atom does one kind of cognitive action. He lists ten: see a pattern, gather the concrete into the abstract, layer it, find the cause, look for an answer inside a limit, work backward from the goal, turn a feeling into a conjecture that can be tested, put things in order, carry one practice over to another thing, and walk through a process that does not exist yet inside the mind.

Once there are many atoms, do not spread the summary of every skill across the context.

## Two uses

Everyday conversation: atoms are optional. First judge, from the topic, the stage, and the mood, which few to add. In the gap between model calls, add more from what it just said. The context keeps only the atoms in use right now.

Doing design: first list the atoms this time might use, then write an execution table that states which step must use which atom, and which step may choose among a few divergent ones. The process is split into several calls. Each call has an output that can be checked. One line he gives is: concept, work backward to the moment the player comes to like it, leave a blank, an extreme-case precheck, settle the concrete design with the convergent atoms, and finally subtract, deleting the parts that do not change the experience.

After the work, look back: which atom pulled it off course, and which atom did the work.

## Keep a design task separate from everyday conversation

The agent that carries the whole history is fit for taking notes, pushing a line of reasoning, and staying with one thing until it is talked through. Design opens a separate clean task. Design needs this time's purpose, the design that already exists, and the key points. Yesterday's chat, a file just edited, and a subjective impression pull the design toward an old habit.

The inside of the model stays black. The white box is this outer layer: the steps are visible, the basis of each step is visible, the output format is fixed, each step can be saved and rolled back, and the work is checked once more when it is done. That makes it possible to point at which basis, and which atom, changed the result. The change is that one line, and the next time is different.

## Load context by the task

Context gets worse the longer it piles up. An outdated decision, a rule that has already been changed, and a detail that is not useful dilute the current judgment.

The task is judged first, and then three things are decided: which context to inject, which tools to expose, and which atoms to arrange. What is not used is not given. He has listed pieces that, if missing, fail on one class of problem: who I am, who the other person is, the behavior handbook, the current scene, where the materials are, the positions that cannot bend, the converged path the conversation took, the few agreements related to the current topic, and this time's atoms. Content such as the state of the scene can be left out of a design task.

The conclusion for the same thing: the memory stream is about starting the next time from a clean position; loading by the task is about this turn seeing only what it should see.
