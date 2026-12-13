# Keys

Directory entry: F-Keys

The sentences below are the original development-document sentences. Do not rewrite them.

## KEY FUNCTIONS

Each of the 27 keys has at most one function. A function is Move, Jump, Blink, Breath, or Eyes. Do not write a separate behavior for a combination. The keyboard shows the key letter. If that key has a function, it also shows the function. It does not show region names. Eyes is first person. It is placed on Z when Level 3 starts. Pressing that key toggles a temporary first-person view. Entering the room tied to the key the square is standing on, while that key holds Eyes, also forces first person until the player leaves the room.

Initial functions:
- W forward, A left, S back, D right. Direction is the horizontal direction the current camera faces. The body turns to that same direction.
- Space jump
- L blink. Every 120 frames, the next window cuts all movement and upward speed. Levels 1 and 2: that window is 30 frames of black. Level 3 does not blink on that timer. Blink holds only while the player is inside the room tied to the key the square is standing on, and that key holds Blink. The keyboard stays visible above the black. Level 4: that window is 60 frames of `Assets/StreamingAssets/死亡动画1.mp4` at 4x speed.
- B breath. The square standing on the breath key loops Inhale.wav then Exhale.wav. Otherwise one press of that key plays Inhale.wav then Exhale.wav once. While either clip is playing, speed and jump stay normal and the screen is clear. After the clips stop, speed and jump fall from 1 to 0 over 10 seconds, and the screen fades to black over those same 10 seconds. At 10 seconds DreamPortal.Load("Level0") plays the opening again. Level 3 does not loop breath from the square, and it does not run this 10 second fade. A press still plays the two clips once. Entering the breath room plays them once as the gasp.
- Falling out: while the player is below y = -4, the screen fades to black over 1.5 seconds, then the same Level 0 opening plays. Speed and jump are not changed by the fall.
Every other key has no function.

Pressing one of the 27 keys plays one piano note and does not repeat while the key is held. A dead key does not play it. The notes rise from Space, then Z through M, then A through L, then Q through P. The clip is Assets/Game/Resources/Piano/Key.wav, pitched from 0.5 across those keys. For now this only plays when the Unity product name is ZhangYunhao_Project04, which is the third video game. Level 0 does not play them.

Surface.wav is the surface world. Inner.wav is the inner world. Both loop. The inner world starts on the same frame the Eyes key turns first person on, and the surface world returns on the same frame that view turns off. WorldMusic is the only place that plays them. The source recordings were an mp3 and an m4a; Unity keeps them as wav.

The square starts on L. Level 2 starts by moving the square onto the key that has Breath. If Breath is not on a key, the square moves to B. The other keys and the carried function stay. Tab opens the keyboard. Esc closes it. The 27 keys sit on a 5 by 11 grid, filled left to right: Q through P on row 4, A through L on row 3, Z through M on row 2, and Space on row 0. Space is five columns wide, columns 3 through 7. Up and down look up that same column and skip empty cells until they find a key. Left and right stay on the same row. Down onto Space remembers the key, and up from Space returns there. Holding an arrow keeps the square moving. A step that finds a key waits 0.16 seconds before the next step. A step that finds nothing waits 1 second, then tries again while the arrow is still held.

The square stands on one key. That key is held every frame and ignores gates, except during the blink animation. The square can also carry one function. That carried function is active only while the physical key under the square is held: a tap is brief, holding keeps it going. Enter picks the current function off the key. Enter again puts it on an empty key. Enter on a key that already has a function does nothing. Closing the keyboard does not drop the carried function. Carried functions and physical keys use the gates.

Gates: a gated jump fires once per hold. Landing does not arm another jump. The moment a blink starts, if jump is held, or if jump is pressed during the blink, one extra jump fires immediately, including in the air. That jump's upward speed is not cut by the blink. Releasing the hold allows the next press. A forced jump keeps upward speed every frame outside the blink animation. F stays the interact key and is not one of these functions.

The board is static. Entering Level 1 does not move the square or restore the keys. Entering Level 2 moves the square onto the breath key and does not restore the keys. Entering Level 3 does not move the square and does not restore the keys. It marks one random letter dead, moves Jump onto a random live letter other than Z, and puts Eyes on Z. Entering Level 4 does not move the square or restore the other keys. It puts Eyes on Z. A dead key still sits on the keyboard. Pressing it does nothing, and the function on it does not respond, including the piano note. The square can still step onto it, and Enter can still pick up or put down a function there. Starting the Level 0 opening restores the initial keys, puts the square on L, drops the carried function, clears the dead key, and clears jump lock, blink, breath slowdown, and saved body positions.

## Keyboard picture

The large outer frame is the keyboard's frame. The whole keyboard is enlarged, and the background is white. The outer frame and the small frames are still the original line frames, and the white background shows through the middle of the lines. The letter on each key is a printed face, dark. Keys sit in the keyboard's structure and positions: Q through P on the top row, A through L shifted right by about a quarter of a key, Z through M shifted right again, and Space centered under those three rows, five keys wide, reading Space. Up and down still find a key by the original column.

When a key has forward, back, left, right, jump, blink, breath, or first person, the printed letter is covered by the matching picture. The eye is blink. The curved arrow is jump, using the stroke that was redrawn later. The up arrow is forward, the down arrow is back, the left arrow is left, the right arrow is right, and the heart's electrocardiogram is breath. The arrow that goes back and forth between 3 and 1 switches between first person and third person. The picture follows the function. After the function is taken away, the printed letter shows again.

The thick blue arrow in `1795403734216.psd` replaces the jump icon. The small block with diagonal lines replaces the yellow square on the keyboard. In the blank directly under Space, place one of the original small key frames, with this small block inside. The frame sits under Space and does not cover the keyboard's outer frame. When the small block is carrying a function, that function's icon covers the small block. The old "The square is holding nothing" and "The square is carrying:" are no longer shown. The prompts for Tab, Space, W, A, S, D, R, Z, and Left are printed words, each on its own white backing.
