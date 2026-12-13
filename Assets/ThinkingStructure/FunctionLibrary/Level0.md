# Level 0

Directory entry: F-Level0

The sentences below are the original development-document sentences. Do not rewrite them.

## LEVEL 0

Level 0 is first person and does not use move, jump, blink, breath, the keyboard, or F narration.
Player-facing text is Chinese only. A separate English version comes after the Chinese game is finished. Do not add English lines now.

Do not generate Level 0. The hut named Level0 in the Level0 scene is the opening room. It is at (16, 0, -14). Code plays the opening on that hut. Do not build a second room and do not turn the hut off.
The levels sit in one row so they can be seen together: Level0 at x = 16, Level1 at x = 40, Level2 at x = 64, Level3 at x = 88, Level4 at x = 112. All use z = -14.
Opening, until the real model arrives, uses that hut and its RoomFill light. The light starts off and turns on after the switch click.
1. Lights off. Camera looks at the ground.
2. After 1 second, play a switch click. The camera lifts, turns toward the bed, then moves to the bed.
3. Show `Mm... so sleepy. It's time to sleep.` in DialogueUIController.
4. Enter closes that box. Then the bottom of the screen shows a red R.
5. After R, the camera lowers toward the bed, the screen goes black, then DreamPortal.Load("Level1").

WallSouth, WallNorth, WallEast, and WallWest use Level0Wallpaper. Floor and Ceiling do not. The picture is the saved stripe photo, Assets/Game/Textures/Level0Wallpaper.jpg. On a wall face 8.8 metres wide and 4 metres tall the material scale is 2.933, 1, so the stripes keep the photo's shape. The ceiling-lamp photo's reflection is removed in `_参考预览/吸顶灯_无倒影.jpg`. The white mesh is Assets/Game/Models/CeilingLamp/CeilingLamp.obj. It is 0.42 metres across and 0.054 metres deep, lit face down, ceiling side at y = 0. The photo has no measured size, so that size is the saved one. That white OBJ is not in the scene. Meshy already made the lamp, the bed, the embroidered pillow, and the long pillow. Each task cost 15. The FBX files are Assets/Game/Models/Level0/Bed/model.fbx task `01a1f324-7dbd-7611-8384-f036d2d3a864`, Pillow/model.fbx task `01a1f324-99bf-7470-ad4d-5c7fe0389ad0`, HugPillow/model.fbx task `01a1f324-9b93-746a-a846-e9127cce93cd`, and CeilingLamp/model.fbx task `01a1f324-9d3c-74a8-ac9d-2dedf6836d14`. The four meshes are on disk. Do not send those four again. The bed and the lamp are on the hut. HugPillow and Pillow are not. The bed mesh in the scene is the beech bed, Assets/Game/Models/Level0/BeechBed/model.fbx, retexture task `01a1f724-5ab6-778e-a568-01785550d2b5`. It replaces the earlier purple bed. BedModel is a sibling of the Bed cube, not its child, because the cube scale is 2, 0.7, 1.2. That cube stays that size and keeps the name Bed. Its renderer is off. Its position is the visual bed's center, so the opening camera still finds Bed. The beech bed is 2 metres long toward the north wall. Its local bounds are x 0.200 to 2.200, y 0 to 1.115, z 5.920 to 7.920, so the head is just inside the north wall at z = 8. TeakTable is the retextured Kenney long table, Assets/Game/Models/Level0/TeakTable/model.fbx. It stands on the floor east of the bed, turned so its long side runs east to west. Its local bounds are x 2.550 to 4.440, y 0 to 0.734, z 6.418 to 7.422. HugPillow and Pillow are not in the scene. Their FBX files stay. Do not send those tasks again. Ceiling uses Level0Ceiling, white. Floor still does not. CeilingLampModel is the Meshy lamp, 0.42 metres across, top on the ceiling bottom at y = 4, center x = 4, z = 4. The face with the rim and the center button points down. The flat black back stays against the ceiling. RoomFill is that lamp's child at local zero. The name stays RoomFill. The saved intensity stays 0.45. Opening still sets that light to 0, then to 2.4. A new material for one of these meshes is white, so the texture is not tinted.

## English

A later requirement: Chinese the player sees in the levels is changed to English. Narration, prompts, key-function names, and the victory words use English. The original sentence that says "Chinese only" stays, and is not rewritten.
