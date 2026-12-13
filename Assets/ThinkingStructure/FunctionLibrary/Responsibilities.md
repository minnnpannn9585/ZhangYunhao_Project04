# Each job is written in one place

Directory entry: F-Responsibilities

The sentences below are the original development-document sentences. Do not rewrite them.

## DO NOT CREATE A SECOND

| job | only here |
| --- | --- |
| key functions, cursor, carry, blink, breath key | KeyBindingManager |
| breath audio, slowdown, black end | BreathBody |
| draw the 27 keys | KeyboardGridUI |
| Tab opens, Esc closes, arrows, Enter | KeyRemapMenuController |
| walk and jump from the motion result | ThirdPersonController |
| mouse look | ThirdPersonCamera |
| load a scene | DreamPortal.Load only |
| progress that survives a scene load | DreamMemory |
| narration sentences | Assets/Game/提示文本.cs |
| replace narration with model text | the return line in StorySession.Lines |
| bottom text box | DialogueUIController |
| Enter next line, last Enter or F closes | DialogueInput |
| lock movement while a screen is open | GameplayInputGate |
| surface-world and inner-world music | WorldMusic |
| level 1 star flow | Level1Flow |
