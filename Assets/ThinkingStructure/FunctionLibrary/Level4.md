# Level 4

Directory entry: F-Level4

The sentences below are the original development-document sentences. Do not rewrite them.

## LEVEL 4

Level 4 is objects saved under the Level4 object at (112, 0, -14), plus the existing PlaceholderPortal. Code does not build the path, the blocks, or the yellow cube. These sizes are the ones that can be finished.

The outer path, along +Z: StartPad, a 1.4 metre gap, LandPad, four ShiftStep blocks that slide 1.6 metres left and right over 2.4 seconds, BlinkLedge at height 2.8, BlinkTop 2.4 metres above that, FlyPad 6 metres above BlinkTop. One jump clears the first gap and cannot reach BlinkTop. Blink while holding jump near the top of the first jump starts a second jump. Standing the inner cube on the key that has Jump makes the outer body fly onto FlyPad. PlaceholderPortal waits on FlyPad, inactive, target Level0.

The inner world is a closed red room, three times the previous size. 27 red blocks start on a 5 by 11 grid, cell 6 metres, origin local (-30, 6, 40). Top row Q to P, then A to L, then Z to M, then an empty row, then Space covering five cells from column 3. The room shells and the blocks are the saved objects, at three times their previous scale. Every second they each move one cell, destinations do not overlap. If no such move exists they wait one second. Holding a move key that the cube is not standing on shifts every block one cell the opposite way, immediately, and keeps doing that until a block is against the edge. The key under the cube keeps moving the outer body and does not shift the grid or raise a hazard. When a block moves, InnerCube stays on that block, on the same cell of it.

InnerCube is the cursor. Arrows move it one cell, including while the outer world is on screen. The step is the nearest 90 degrees of the way the current camera faces. The move is a teleport and has no animation. A block on that cell receives it. An empty cell drops it, which loads Level 0. It cannot jump. Enter rebinds only while its collider touches the current key's block. A pressed key raises one of Hazard_0 through Hazard_3 on that block. Touching a hazard loads Level 0. Letters are printed on the letter blocks. The Space block has no mark.

The key that has Eyes switches the view. It starts on Z. Pressing that key switches even when the square is standing on it. The level starts in the inner view. That view is ThirdPersonCamera following InnerCube. The outer view is the same ThirdPersonCamera following the player. Changing target resets the camera behind the new target, looking the way that target faces. Surface music is Assets/Game/Resources/Music/Surface.wav. Inner music is Inner.wav. Both loop. Inner breath plays ReverseExhale.wav then ReverseInhale.wav. Blink keeps the level 4 video. If it starts while the outer view is showing, it plays when the view returns.

Outer text is scrambled until the puzzle is solved. The opening line is hdsjdhjkshdjklh. The keyboard hides its yellow square. Solving means the outer body is standing on FlyPad and InnerCube is touching Key_R. The line is then Thanks, the portal turns on, and walking into it loads Level 0 with the subtitle Victory.

## Steps and the two worlds

The four moving steps no longer slide back and forth. Each time the player climbs onto one higher step, the four blocks shift sideways together by 1.6 metres, alternating left and right, then stop. A person standing on them moves with them.

The inner world is no longer packed into the head, and the camera is no longer shrunk. The whole room is moved 4000 metres along the level's local +X, off the path the player walks. The main camera's far clip is 1000 metres, so the surface world cannot see this room. When the view switches to the inner world, the camera still follows the yellow square at the original 3.2 metre distance and 1.5 metre height.

The room's floor and walls are amber formalin, half transparent. The room has slow amber smoke. The keyboard blocks are changed to a lighter amber glass, with blue printed letters on top. The yellow square is changed to a deeper amber. Specimens are still checked first and then made. This turn does not place them.

The surface world is built from sheets of paper. StartPad, LandPad, the four steps, BlinkLedge, BlinkTop, and FlyPad are changed to pale paper 0.02 metres thick. The top-face height does not change. The character model does not move. The inner world stays formalin and clear boxes. The paper texture has not arrived yet.

Level 4's two music tracks are not played for now. The blink death animation is not played for now. Surface-world sentences break into scrambled English letters. Until the puzzle is solved, the keyboard is blank: no letters, no icons, and no yellow dot. After it is solved, the sentence is Thanks, and the words on returning to level 0 are Victory.

What you see at the start is what is saved in the scene. The 0.02 metre thickness and the pale color of the nine sheets are written on the objects. The inner world is `Level4/InnerWorld`, local position (4000, 12, 52). Formalin, amber glass, the small block, the blue printed letters on the key tops, and the smoke are scene objects. Startup no longer changes position, thickness, parent, or material.

The printed Letter and InnerView start turned off. The four Hazard objects also start turned off, and appear only when the matching key is pressed. Floor and the portal already start off. At the start the keys are arranged in the documented 5 by 11.

The sentences on the six sheets are a printed face, white backing, dark letters. One sheet is enlarged as far as it can go, keeping its proportions. Where it does not cover, the same sheet repeats. StartPad is "Umm... Hey, look here". LandPad is "Umm, I get it". The four small steps, in order, are "This is pretty easy, right?", "Haha, I actually don't know...", "I actually have a few other things...", and "Let's go!". BlinkLedge, BlinkTop, and FlyPad have no words this turn. They stay pale paper.

The inner world no longer moves one cell every second. The first time the player stands on a new sheet, the 27 keys shift one cell together, first to the right, and the next time to the left. At other times the keys do not move. The sheet the player is already standing on at the start does not count as a new arrival. Holding a move key to push the keys still follows the original rule.

The sky is `Level4Sky`, dusk. The zenith is purple, and the horizon is orange-red. The directional light color is (1, 0.50, 0.24), intensity 0.8, elevation 11 degrees, yaw -120 degrees. Ambient light is the three layers of zenith, horizon, and ground. Code does not change the light or the sky.
