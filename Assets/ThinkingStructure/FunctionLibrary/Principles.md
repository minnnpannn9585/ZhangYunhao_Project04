# Principles

Directory entry: F-Principles, F-Simple

The sentences below are the original development-document sentences. Do not rewrite them.

# ARCH

READ THIS FILE BEFORE ANY EDIT.
EVERY SENTENCE BELOW OUTRANKS HABIT, CONVENIENCE, AND SHORTER SUMMARIES.
IF ANYTHING IS UNCLEAR, STOP AND ASK THE USER BEFORE WRITING IT.
DO THIS EVERY TIME. DO NOT GUESS.
Unclear includes: this file disagreeing with the code, a missing number, a step the design does not describe, two readings of the same request, or a result the user may not be able to see.
Ask before choosing. Do not spend a generation or place a mesh to settle the doubt.
SCENE GEOMETRY IS SAVED IN THE SCENE. DO NOT BUILD ROOMS, WALLS, FLOORS, CEILINGS, OR PROPS WITH CODE.

## EXCEPTION

- DO NOT add try-catch.
- DO NOT add null checks for objects the scene must contain: Player, KeyBindingManager, DialogueUIController, KeyRemapMenuController.
- A missing required object throws. That means the scene is wrong.
- A rejected game rule returns false. Example: cursor cannot step onto an obstacle.
- DO NOT invent puzzles, sentences, debuff numbers, or brain links that are not in the design doc.

## AFTER A WRONG CHANGE

After each wrong change, review the correction for the hole in the reasoning, not only the broken result. Add the missing check to this file. The same line of thinking must fail that check the next time.

## RECORD

After each finished task, write the lesson into this file. A repeated task follows that record and does not rediscover it in chat.

## SIMPLE

Every task uses the simplest method that spends the fewest tokens.
Use the simplest effect that still reads clearly.
If a Unity object already does the job, do not write code for it.
A camera stays at the pose saved in the scene. The ground is a cube primitive and uses that cube's collider. The player is a Rigidbody. Horizontal speed is written directly, and releasing movement clears it. Jump writes upward speed while grounded. Gravity is the rigidbody gravity, set to (0, -15, 0). Landing is the GroundCheck trigger at the feet. Moved platforms are kinematic rigidbodies. The scene skybox and lighting stay as saved.
Code states the game rule only.
After each change, delete any code that repeats a Unity component.
Do not generate Level 0, Level 1, Level 2, Level 3, or Level 4. The hut, the field, the eight cubes, the maze, and the level 4 path and blocks are objects saved in their scenes. Do not call CreatePrimitive for them. Do not instantiate their meshes from code.

## Do not stop before the work is finished

The user's words: do not stop before the task is finished. Check whether the thought chain has gone wrong, and fix it.

The missing check: when the acceptance criteria are already written in the same sentence, do not treat "if it is unclear, ask" as the end of this turn. Ask only when the missing fact would change the result and this sentence does not state it. A model that is not in the project yet, or a picture that has not appeared in the conversation yet, is not finished. Do not stop and wait for the user to say "continue" again.

"Walk through the process again" was once read as stopping at the question in modeling step 1. The acceptance criteria in that same message are the answer. That reading must not pass the next time.

A picture in the conversation must be written as `![caption](_参考预览/file.png)`, a workspace-relative path, using forward slashes. An absolute path with backslashes does not display as a picture. That writing must not pass the next time.

A static singleton assigned only in Awake is empty after a script reload, and Update then follows a null reference. The singleton attaches again in OnEnable, so it can still be found after a reload. Assigning it only in Awake must not pass the next time.

Level 4 once thinned the platforms at startup, moved the inner world away, swapped materials, and then generated the lettering and the smoke in code. The scene still held thick blocks, keys stacked on the same point, and a red room, so the scene and the game were not the same set. Write position, scale, parent, material, and the switches used at the start into the scene first. Changing those again at startup must not pass the next time.
