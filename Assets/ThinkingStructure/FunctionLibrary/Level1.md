# Level 1

Directory entry: F-Level1

The sentences below are the original development-document sentences. Do not rewrite them.

## LEVEL 1

Do not generate Level 1 in code. The model is objects placed in the Level1 scene: Field, FieldSolid, OddGrass, Exit, and Player.
- The Level1 object is at (40, 0, -14). The grass is four identical squares, Field and Field_1 through Field_3. Each square is 72 metres on a side, three times the previous 24 metre square, so the block is 144 metres across. Their tops are horizontal. FieldSolid and FieldSolid_1 through FieldSolid_3 are the invisible flat ground under those squares. The four squares start as one 2 by 2 block. The far square is placed across when the player is within 32 metres of an outer edge. The block stays two squares wide. OddGrass and Exit stay at the geometric centre of that block. OddGrass is red, color (0.85, 0.10, 0.08). Falling off the edge uses the y = -4 return.
- Sky is the scene skybox. Do not paint it yellow or tint the ambient pink. Do not replace the skybox or the ambient from code. Level1Flow writes only _StarFlow. Forward is +Z. Each metre the player travels on Z turns the stars 0.1 degrees of longitude. Standing still holds them. Walking back turns them back. Level 1's saved skybox is Level1Sky, shader Skybox/Level1Stars, latitude longitude, exposure 1.5, tint (.5, .5, .5, .5). The picture's stars cover the sky from the zenith to 18 degrees below the horizon. The rest stays black. No moon, no ground, no trees. Each star flickers on its own between 0.84 and 1 of its brightness. The base speed is 0.65, and each star's rate is from 0.65 to 1.35 of that. A star and its one-pixel halo share one 3 by 3 texel cell, so they flicker together. The black sky does not flicker. The Directional Light is the starlight, color (0.86, 0.90, 0.98), intensity 0.4, shadow strength 0.35. Code does not move it. The old daylight intensity 1.2 stays off. Other scenes keep their own sky and light.
- Player is saved in the Level1 scene at (11.8, 22, -32.6), in the air. Code does not move the player to the start. Gravity drops them from that pose. Landing is CharacterController.isGrounded, held for a moment. During the fall, Level 1 Main Camera stays at its saved pose (11.8, 12, -68.6), looking down onto the field. The buried platform stays out of that view. It does not follow and does not take mouse look. Do not move that camera from code. After that landing, ThirdPersonCamera follows. Keyboard, blink, breath, and movement input stay off until that landing. Level 1 does not restore a saved body position, so the scene pose stays the start.
- Breath suffocation is paused until that landing.
- Lines use the bottom box. Enter shows the next line. Enter on the last line, or F, closes the box. A new row in the list below is a separate box.
- Red Tab is a bottom prompt. Pressing Tab opens the existing keyboard and hides the prompt. Closing the keyboard continues.
- Red W, A, S, D, and space appear after "Move around a bit". After "Tsk", all five turn blue. After the player has been moving for 5 seconds, hide them and show "Find the exit. Do not go in." Standing still does not count.
- Within 2.5 metres of the exit at (5, -1.2, 2): "Stop", a yellow platform rises until its top is at y = 1.2, "Do not go in", then a blue R. The platform is 3 by 3, thickness 0.4. The player must jump onto the top. Touching the side does not count.
- Landing on the platform says "Damn" and DreamPortal.Load("Level4").
- The first blue R counts once and DreamPortal.Load("Level0"). Later blue R presses DreamPortal.Load("Level2"). The count stays in DreamMemory and is not cleared by the opening reset.

Lines, in order, with gameplay between the groups:
1. ……
2. Bandage it quickly
3. Better now / I have been waiting for you a long time / …… / Move around a bit
4. Tsk
5. Find the exit. Do not go in.
6. Stop
7. Do not go in
8. Damn, only if the player lands on the platform

The firefly picture contributes only its points. Flowers and grass from that picture stay out. The sky is Level1Sky. The daylight is off. Each of Field, Field_1, Field_2, and Field_3 has one saved child named Fireflies. Code does not create it. The child's local scale stays (1, 1, 1). Do not cancel the square's scale with an inverse local scale. That cancels scale for a mesh. On a particle system it leaves a non-uniform scale, and the points do not stay in the layer. Scaling Mode is Shape, so the square's scale (72, 0.4, 72) spreads the box and does not change the point size. The box scale is (1, 1.25, 1), which is 72 by 0.5 by 72 metres. Local position y is 1.375, so the layer is centred 0.35 metres above the grass top, from 0.10 to 0.60 metres. Culling is Always Simulate. Noise strength is 0.12. Each square holds 400 points, emitted at 100 per second, lifetime 4 seconds, speed 0.08 metres per second. Size is 0.12 to 0.22 metres. Colour is (4, 3.4, 0.8) to (2, 4, 0.7), and the alpha stays 1. An alpha that starts at 0 and falls to 0.2 disappears on lit grass. Each point keeps a trail for 0.06 of its life. The long streaks in the picture are the exposure, not extra lines. Material is Assets/Game/Materials/Firefly.mat, additive, no collider. Before calling the points visible, render the saved Level 1 camera and look at that picture. If the points are not obvious on the grass, the change is not done.
