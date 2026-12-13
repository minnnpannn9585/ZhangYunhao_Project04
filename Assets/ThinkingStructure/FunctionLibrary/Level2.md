# Level 2

Directory entry: F-Level2

The sentences below are the original development-document sentences. Do not rewrite them.

## LEVEL 2

Do not generate Level 2. The eight cubes are children of the Level2 object in the Level2 scene. Level2 is at (64, 8, -14). Each cube is 8 by 8 by 8 and has its own material. They start flush, as one 2 by 2 by 2 cube. Do not rename them. Their saved positions are the homes they return to.

CubeStay is the cube the player starts on. It is the upper layer's far-right corner: local (4, 4, 4). Right is +X. Far, away from the camera, is +Z. The player is saved at (68, 16.02, -10). Code does not move the player to the start. Level 2 does not restore a saved body position, so the scene pose stays the start.

The Floor and PlaceholderPortal in this scene are inactive. Falling off uses the y = -4 return. While the cubes move onto the ring, and for 3 seconds after they start rotating, ThirdPersonCamera is off. Main Camera stays at its saved pose (64, 56, -26), pitched down 75 degrees, looking at the ring. Code does not move that camera. After those 3 seconds, ThirdPersonCamera turns on and follows the player. The body stays visible. Jump height is 1.5 metres.

For 2 seconds before the split, the eight cubes stay in the big cube and rotate together around the vertical axis through Level2, 12 degrees per second. The center does not move. Then, over 2.5 seconds, they ease onto the ring while that same yaw continues, so they do not stop or reverse. The four upper cubes move straight out along the angle they already have. The four lower cubes slide, still at their lower height, 45 degrees ahead into the gap, and only then rise. That order keeps the boxes from passing through each other. No per-frame push. The ring is centered on Level2, at CubeStay's height. Radius is 16 metres. Slots stay 45 degrees apart. The ring keeps rotating around the vertical axis, 12 degrees per second. Every cube on the ring, including the one under the player, also spins around its own vertical axis at 45 degrees per second. A cube that goes home flies back to its slot in the big cube. That slot keeps rotating around the original center, so the cube joins the spin instead of stopping. When all eight are home, the big cube is whole, back at its original place, and still rotating. These numbers are temporary.

Homes, local to Level2. The three upper cubes that are not CubeStay turn yellow.
- CubeStay (4, 4, 4). Ivory (0.86, 0.78, 0.66). Upper. On the ring until the other seven are home, then it returns. Not yellow.
- CubeLeftRightA (-4, 4, 4). Cyan (0.28, 0.70, 0.78). Upper. Yellow.
- CubeLeftRightB (4, 4, -4). Coral (0.86, 0.42, 0.40). Upper. Yellow.
- CubeUpDownA (-4, 4, -4). Violet (0.58, 0.46, 0.78). Upper. Yellow.
- CubeUpDownB (4, -4, 4). Green (0.40, 0.68, 0.46). Lower.
- CubeDiagonalA (-4, -4, 4). Blue (0.32, 0.46, 0.78). Lower.
- CubeDiagonalB (4, -4, -4). Terracotta (0.78, 0.46, 0.28). Lower.
- CubeRandom (-4, -4, -4). Rose (0.78, 0.40, 0.58). Lower.

When Level 2 starts, the square stands on the breath key, so breath keeps playing. The held-in-air jump is the forced jump that already exists. The square standing on the jump key keeps upward speed. Do not add another verb. Blink is the blink that already exists.

Lines live in Assets/Game/提示文本.cs. Enter shows the next line. Enter on the last line, or F, closes the box. While a box is open, Enter and F belong to that box, including when the keyboard is open.
1. After the split: Level2Open.
2. A red Tab. Tab opens the existing keyboard and hides the prompt, then Level2Teach.
3. Standing on one of the other seven cubes and pressing R shows that cube's Level2Piece line. Those seven lines are placeholders. When the line closes, that cube returns to its home over 1.2 seconds. Any cube, any order. R on CubeStay does nothing until the big cube is whole.
4. When the other seven are home, CubeStay returns to its slot. Then the other three upper cubes turn yellow, color (0.93, 0.76, 0.12). The line is "Press R".
5. Standing on CubeStay and pressing R loads Level 3. Touching a yellow cube loads Level 4. If both are true, the touch loads Level 4.

The player is carried by the cube they are standing on. If a cube returns and leaves the body inside another cube, the player is placed on top of CubeStay.

## Lego

The shape of these eight blocks is a large cube-shaped Lego brick. Each one is a single solid cube. All four sides have no holes. The top has a 4 by 4 grid of studs. The bottom is one cavity, with a 3 by 3 grid of round tubes inside. When stacked, the lower brick's studs reach into the upper brick's cavity, and the two side faces sit flush. The colors stay the original eight. The collider and the position stay the same, still 8 metres on a side. No rig, no minifigure, no logo letters.

The white mesh is `_参考预览/模型/乐高白模/LegoWhite.fbx`. The prompt:

One single solid cube-shaped plastic building brick. Width, depth and height of the body are equal. All four side walls are solid, with no windows and no holes. The top face has a 4 by 4 grid of round studs. The bottom is one rectangular cavity, not open sides, with a 3 by 3 grid of hollow round tubes inside. Another brick's studs plug into that cavity. No logo, no letters, no stickers, no minifigure. One brick, not a pile.

Check: 1 one brick. 2 the body is a cube. 3 four solid sides. 4 a 4 by 4 grid of studs on top. 5 one cavity on the bottom, with a 3 by 3 grid of tubes. 6 the studs can reach into the cavity above. 7 no logo, letters, or minifigure. 8 not a pile. All eight are written in. Meshy task `01a203aa-76f7-7092-9d3d-75ff9380fbab`, 5 credits, opened holes in the sides again, and was not used. The level uses this white mesh. The colors stay the original eight.

The sky is `Level2Sky`, dawn. The zenith leans blue, and the horizon is pale orange. The directional light color is (1, 0.78, 0.58), intensity 0.9, elevation 12 degrees, yaw 75 degrees. Ambient light is the three layers of zenith, horizon, and ground. Code does not change the light or the sky.
