# Fishbowl astronaut

2026-11-23. Level 3's doorway is 2.4 metres tall, and a 3 metre collider cannot pass. The person and the collider are both brought down to 2.2 metres, so the top of the head is 0.2 metres under the lintel. The model file is still the 3 metre one. The scale in the five levels is 0.733333. The collider is 2.2 metres tall, its center is at 1.1 metres, and its radius is still 0.36 metres.

2026-11-23. Compared with `VID_20261121_152052.mp4`, the head is a bright orange smooth solid sphere, with the highlight on one side of the sphere. Formalin is changed to color (1, 0.55, 0.08), smoothness 0.82, opaque. The outer glass transparency is brought down from 0.15 to 0.06, so it does not wash the orange out to white. The clothes and the back were not changed.

2026-11-22. The old color texture was a black-and-white shatter, and the metal and roughness pictures were not in the project either, so the clothes looked untextured. Meshy retextured it at 2K, 10 credits, task `01a20394-4625-7324-a7f3-b4e4e9b6ad0f`. The color picture is connected to `FishbowlSuit` and `FishbowlBack`, metalness 0.08, smoothness 0.55 on the clothes and 0.72 on the back, so it does not turn into a black mass again. The head is still opaque amber formalin, and the outside is still glass. The rig file was not swapped.

2026-11-21. The clothes are changed to a near-mirror cold-white metal, metalness 0.9, smoothness 0.84. The black-and-white texture left by the weld is no longer used as color. The head is opaque amber formalin, with one layer of glass outside. The references are `_参考预览/100_宇航服_白布外壳.jpg` and yellowed specimen fluid. The clothes follow the mirror finish decided later. They do not follow the cloth in that photo, and no flag is added.

2026-11-21. Reverted to the version newly generated before the two rig edits, then welded by Meshy into one mesh and rigged again. Weld task `01a1fd01-7b36-71c2-afc2-7f4083402e7a`, 5 credits. Rig task `01a1fd04-af72-72d6-8a20-db8aec789e15`, 5 credits, with walk and run. Height 3 metres. The head uses the yellow formalin material. The file is still `Assets/Game/Models/Player/FishbowlAstronaut.fbx`.

2026-11-21. Jumping still lifted the cloth on the hips. That patch had been assigned to the arms. The hips now follow only the hip bone, and the thighs follow the legs. When an arm is raised or a leg is pulled in, the points on the hips do not move.

2026-11-21. While walking and jumping, the hands sank into the legs. The points on the hands were not bound to the leg bones. The wrist was only a few millimetres from the thigh. The forearms are opened outward, so the wrist is about 14 centimetres from the thigh. When only the legs move, the hands do not move.

2026-11-21. The front of the chest was copied onto the back, so both sides are the same chest. The original piece on the front is still there. The added back sheet has been removed. The file is still `Assets/Game/Models/Player/FishbowlAstronaut.fbx`.

2026-11-21. A version was rebuilt and is still placed on the Player in levels 0 through 4. The file is still `Assets/Game/Models/Player/FishbowlAstronaut.fbx`. The head, chest, hands, legs, and shoes keep the earlier fishbowl astronaut. The hollowed place on the back is filled in as a normal human back: the thoracic spine goes back, the waist comes forward, there is a spinal groove in the middle, there is no thin sheet, and no backpack is added. The glass and the yellow formalin are still separate spheres, following the head bone. Each leg is bound only to its own bone, and the whole boot follows the foot bone. In the bind pose the knees bend forward. After the knee bends, the cross-section of the foot is the same as before the bend. The collider is still 3 metres tall, radius 0.36 metres, center at 1.5 metres.

2026-11-20, evening. This version is already on the Player in levels 0 through 4. The old Geometry and Skeleton have been removed. The rig is in `Assets/Game/Models/Player/FishbowlAstronaut.fbx`. Unity reads it as a humanoid, and it keeps the original walk, run, and jump controller. The collider is 3 metres tall, with its center at 1.5 metres. The camera looks at a height of 1.9 metres, at a distance of 4.6 metres. The standing position was not changed. After entering the game the clothing texture was not connected, and the glass was solid, so the chest detail and the yellow head could not be seen. The color texture is now connected to a URP material, and the glass is transparent.

2026-11-20, evening. The file is at `_参考预览/模型/鱼缸宇航员黄液/model.glb`.

2026-11-20. This version is at `_参考预览/模型/鱼缸宇航员三米/model.glb`. It was not placed in a level, and it has no rig. The file is a GLB. The feet are on the ground, and the top of the head is at 3 metres. The glass sphere is 0.401 metres in diameter. Inside the sphere is a slightly smaller sphere. The material is named Formalin, colorless and transparent. The clothing metalness texture is raised and the roughness is lowered, near a mirror. Base mesh `01a1f8e3-e20f-708f-af4c-0a559536c483`, 5 credits. Texture `01a1f8e9-41d3-7179-a0e6-03367fbd61a9`, 10 credits. The texture on the shoulder still has a small flag.

The previous file is still in `_参考预览/模型/鱼缸宇航员/`. That version is 1.85 metres tall. The head is about 0.18 of the height, larger than a real person's head. The clothes are matte white cloth. There is a sheet with no thickness on the back.

That thin sheet was left when the backpack was removed. The backpack and the back were on the same mesh. After the backpack was cut out, the opening was pulled to the same depth and filled with a flat triangle. From the side it is a thin sheet. The new mesh is not filled that way.

## Checked again on the evening of 2026-11-20

In the previous file the body mesh is cut off at the neck. The glass and the formalin are two other nearly transparent spheres. Many viewers do not draw transparent objects, so it looks as if there is no head. The United States flag is not a mesh. It is a shoulder patch Meshy painted while texturing, following the spacesuit habit. The back is too flat because the backpack was pressed to the same depth. It is not a person's back.

The shoes follow the Apollo A7L lunar overshoe. One recorded training boot is 7.5 inches high, 14 inches long, and 6.25 inches wide, at <https://www.rrauction.com/auctions/lot-detail/342431805818215-apollo-lunar-boot-overshoe/>. The construction notes are at <http://heroicrelics.org/info/suits/a7l-lunar-overboot.html>: a Chromel-R upper, a separate heel, a raised toe, and a sole with silicone ribs. Scaled from the 1706 millimetre height used before up to 3 metres: 0.335 metres high, 0.625 metres long, 0.279 metres wide. The sole is not pressed into a thin sheet again.

The fluid is changed to yellow, following what the user said this time. Preserving fluid in a specimen jar turns yellow to orange because fats leach out, see <https://www.nps.gov/subjects/museums/upload/11-03_508.pdf>. The yellow sphere uses a material that is itself opaque, so it is not read as a missing head again.

Check. A line that is not written in is not built yet.

1. The head must be visible in the model: a round glass fishbowl, not a helmet, and not an empty neck. The diameter is still 228/1706 of the height.
2. No United States flag, and no shoulder patch, stripe, or insignia.
3. The back is restored to a normal person's back: a spinal groove, shoulder blades, and a lumbar curve. It is not a flat board, and there is no backpack.
4. The shoes follow the A7L overshoe above: a heel, a raised toe, a ribbed sole, and a length about twice the height.
5. The bowl holds yellow formalin, not a colorless fluid. No face, fish, plant, gravel, or bubbles.
6. The height is still 3 metres, with the feet on the ground. Scale it after the file is saved.
7. The hands stay long and narrow. The clothes stay a near-mirror metal.

Shape prompt:

Adult figure in an A-pose. The head is present and clearly visible: one closed round glass fishbowl, not a helmet and not an empty neck, diameter one seventh and a half of the body height, on a short neck ring. The back is a normal human back with a curved spine, shoulder blades and a lumbar curve. It is not flat. No backpack, no plate and no sheet. The feet wear ankle-high lunar overshoes like the Apollo A7L boot: a separate heel, a raised toe, a ribbed sole, the boot about twice as long as it is tall. Hands are long and narrow. No flag, no patch, no insignia and no text. No face, no fish, no plant, no gravel and no bubbles.

Material prompt:

Near-mirror white metal spacesuit, high metalness and low roughness, with no flag, no patch, no stripe and no logo. The head is a visible glass sphere filled with yellow formalin, amber yellow like the fluid in an old specimen jar, not colorless and not blue. No face inside. The boots are gray metal lunar overshoes with a ribbed sole, a heel and a raised toe. The back is a rounded human torso, not a flat board.

Check result: 1 writes a visible round bowl, not a helmet and not an empty neck. 2 writes no flag, patch, stripe, or insignia. 3 writes the spine, shoulder blades, and lumbar curve, not a flat board, and no backpack. 4 writes the A7L overshoe's heel, toe, and ribbed sole, with the length about twice the height. 5 writes yellow formalin, and excludes a face and the other things inside a bowl. 6 the height in the file is scaled to 3 metres. 7 writes narrow hands and a near-mirror metal. All seven are written in, and only then is the model built.

## Requirements this time

For the check. A line the prompt does not contain is not built yet.

1. The head is a round fishbowl, sized like a real person's head. The adult median in DINBelg 2005: height 1706 millimetres, head height 228 millimetres, so head height is 228/1706 of body height, about seven and a half heads tall. At a height of three metres, the bowl's diameter uses 3 × 228/1706 = 0.401 metres. The table is at <https://www.dinbelg.be/DINBelg%202005%20anthropometry%20table.PDF>.
2. The figure is 3 metres tall. Meshy shrinks the mesh to its own size. After the file is saved, scale it to 3 metres, with the feet on the ground.
3. The hands and feet are long and narrow. The rest keeps adult proportions. Medians from the same table: hand length 189 millimetres, hand width 83 millimetres, foot length 249 millimetres, foot width 95 millimetres. Long and narrow means one quarter longer than the median and one quarter narrower. At three metres the hand is 0.416 metres long and 0.110 metres wide, and the foot is 0.547 metres long and 0.125 metres wide. The arms, legs, and torso are not stretched.
4. The clothes gain a near-mirror metallic sheen. This is not the matte white cloth of the previous version. Metalness is high, roughness is very low, near a mirror, not a perfect mirror.
5. No backpack on the back, and not that thin sheet.
6. The liquid in the bowl is formalin. Fresh 10% neutral buffered formalin is a colorless transparent liquid, see <https://labchem-wako.fujifilm.com/us/product/detail/W01W0106-0166.html> and <https://microscopy.arizona.edu/learn/formaldehyde-fixatives>. Yellowing is fat leaching out of the specimen, not the solution itself, see <https://www.nps.gov/subjects/museums/upload/11-03_508.pdf>. There is no specimen in the bowl, so it is not made yellow.
7. Meshy's texture cannot make the liquid inside the bowl. After the mesh is finished, place a slightly smaller sphere inside the glass sphere and fill it with a colorless transparent formalin material.
8. The bowl must not contain a face, fish, water plants, gravel, bubbles, or the other fishbowl items mentioned before. No gold film, no flag, no stripe.

The pose is still an A-pose, left for a later rig. It is not placed in a level.

## Prompt

Shape:

An adult figure in an A-pose with realistic proportions, except the hands and feet. The head is one closed round glass fishbowl, diameter one seventh and a half of the body height, like a real adult head, sealed on a short neck ring. Hands and feet are one quarter longer and one quarter narrower than an average adult, with long thin fingers and toes. Arms, legs and torso keep ordinary adult proportions. White spacesuit. The back is smooth: no backpack, no fin, no plate, no thin sheet. No face, no body inside the bowl, no fish, no plant, no gravel, no bubbles, no flag, no text.

Material:

White spacesuit with a near-mirror metallic sheen, high metalness and very low roughness, polished metal, not matte cloth. The neck ring is the same metal. The head is clear colorless glass, metalness zero, completely full of colorless clear formalin like fresh 10 percent neutral buffered formalin: transparent, no yellow, no blue, no cloud, no air, no waterline. No face, no fish, no plant, no gravel, no bubbles, no gold visor, no flag, no stripe, no backpack and no sheet on the back.

Check: 1 writes a round bowl at seven and a half heads. 2 the height in the file is scaled to 3 metres, and the prompt writes adult proportions. 3 writes hands and feet one quarter longer and one quarter narrower, and the limbs and torso are not stretched. 4 writes near-mirror, not matte cloth. 5 writes a smooth back, with no backpack and no thin sheet. 6 writes colorless transparent fresh formalin. 7 the inner sphere is not in the prompt. It is added after the mesh comes out. 8 writes no face, fish, plant, gravel, bubbles, gold film, flag, or stripe. All eight are accounted for, and only then is the model built.

# Fishbowl astronaut (the previous version's record)

2026-11-20. The file is in `_参考预览/模型/鱼缸宇航员/`. It was not placed in any level, and it still has no rig.

The height is 1.85 metres. The feet of `model.glb` are on the ground, and the top of the head is at 1.85 metres. `model.fbx` is still the mesh Meshy exported, 2 metres tall, centered on the origin. When it is placed in a scene, the FBX is multiplied by 0.925, and the feet are lifted to the ground.

The pose is an A-pose, left for a later rig. There is no backpack. The head is a sphere, seated on the neck ring. The bowl has no face, fish, water plants, gravel, or bubbles. The control box on the chest is still there. It is a part of this suit.

The shell follows what the user said: white cloth, rough, metalness 0. Metal is used only on the brushed gray-silver aluminum neck ring, the small hard pieces on the shoulders, and the wrist and pipe connectors. The fishbowl is glass, metalness 0, with no gold-film sunshade. Texture task `01a1f8d7-8b1c-7662-b221-762df46ad7d3`, 10 credits. The clothing metalness texture is almost black, with only scattered small gray patches. The sphere in the preview is pale blue. It is not yet water and glass that can be seen through. Meshy's texture cannot make real refraction.

An earlier texture, `01a1f8d5-8152-748a-a422-bd6fcd1e0dc4`, painted the sphere as a white helmet and also added a flag and stripes. It was not kept. The base mesh comes from `01a1f8cd-75e0-71ec-b464-8aa7a8bd5e1c`, 5 credits. The original result had a helmet and a backpack. It was changed locally into a sphere, and the backpack was removed. The white mesh is at `_参考预览/模型/鱼缸宇航员底模/白模.glb`.

Prompt:

The spacesuit shell is matte white beta cloth: woven fiberglass with a soft Teflon coating, a visible textile weave, rough, metalness 0. The cloth has no metallic shine. Do not make the suit metal. No flag, no patch, no stripe, no logo, no red mark. Brushed gray-silver aluminum, not a polished mirror and not gold, only on the neck ring, the small hard shoulder pieces, the wrist connectors, and the small pipe fittings. The round head is clear glass, metalness 0, not a white helmet and not a visor. No gold sunshield. The bowl is sealed and completely full of clear water, with no air and no waterline. The glass has a refractive rim. The water is pale blue-green toward the bottom, with soft caustic streaks. No face and no body inside.

## Shape

The spacesuit is of the Apollo A7L kind: a white outer suit, a life-support backpack on the back, soft joints in sections at the shoulders, elbows, wrists, hips, and knees, separate gloves, and a metal neck ring. A real helmet is a clear polycarbonate sphere locked onto that neck ring, and the inside is empty. The Smithsonian notes are at <https://airandspace.si.edu/amp-stories/spacesuit/index.html>. The suit overview is at <https://en.wikipedia.org/wiki/Apollo/Skylab_spacesuit>.

The head wanted this time is not that empty sphere. The head is a sealed fishbowl, locked onto the same neck ring. The bowl has to be sealed shut. Two common shapes are a round fishbowl, or a short upright cylinder with a lid on top.

## Water

Water's index of refraction is about 1.33. Ordinary glass is about 1.52. Light has to pass through air, glass, and water. Things inside the bowl look closer, and they bend. The notes are at <https://aquascaping.am/science/physics/optics/>.

If the bowl leaves no air, there is no water surface, only the lid. If a stretch of air is left at the top, the water climbs a small ring up the glass, and the edge has a bright line. That ring is the meniscus. The notes are at <https://blenderartists.org/t/glass-of-water-and-meniscus/323560>.

The bottom of the bowl has bright caustic streaks. Water leans slightly blue-green with depth. It is not an opaque blue gel. In a game this is usually a moving bright-streak texture on the bottom of the bowl, plus glass that twists what is behind it a little, rather than tracing real rays. The method is at <https://keobkeig.dev/tutorials/realistic-water-tutorial>.

## Material

What is visible on the outside of an Apollo A7L is white cloth, called beta cloth. It is fiberglass cloth coated with Teflon. It is white, woven, and soft, and it has no metallic feel. Aluminum film is sandwiched inside the cloth for insulation. It cannot be seen from the outside.

Metal appears only on small parts. The ring at the neck is an aluminum neck ring. The wrist and pipe connectors are metal too. They look like brushed gray silver, not a polished mirror. The backpack shell is hard, and its surface is still white.

A real helmet is a clear polycarbonate sphere. The curved surface reflects. A sunshade with a very thin gold film can also sit outside the sphere, and that piece is the gold metallic reflection. This time the head is changed to a sealed fishbowl, and the gold film is not on this head. The fishbowl uses glass, with metalness 0.

When modeling, the body uses white cloth: rough, metalness 0. The neck ring and the connectors use brushed metal. The fishbowl uses glass. Do not make the whole suit out of metal. "Requirements this time" above changed this line: the clothes need a near-mirror metallic sheen. This section stays only as the cloth record of the previous version.

The photographs are a later extravehicular suit. The shell is white cloth in the same way, and metal is only on the connectors and the visor. The pictures are 100, 101, and 102 in `_参考预览`. The source is NASA, public domain.
