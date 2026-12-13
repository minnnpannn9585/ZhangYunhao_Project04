# Glow, fireflies, and a pure night sky

The pictures are still in `_参考预览` at the project root. Unity does not import these pictures. No HDR, model, or texture pack was downloaded. The skybox was not changed.

Points of light are already on the four grass squares of level 1. The rule is in the function library, Level 1. A long exposure draws a flickering light as a dashed line or a streak. What was placed in the level is a small point of light. Each point keeps only a very short tail. It is not these long lines.

## Added this time

| File | What you see | License |
| --- | --- | --- |
| `62_萤火虫_草丛短光迹.jpg` | A few short yellow-green light trails in dark grass. The light is not high | CC BY 2.0, Bernd Thaller |
| `63_萤火虫_林地光迹.jpg` | Dense yellow light trails above a woodland floor | CC BY-SA 4.0, Erithacus |
| `64_萤火虫_近处绿光.jpg` | A close yellow-green glow. The body is almost invisible | CC0, Tero Keskival |
| `65_萤火虫_尾部一点绿.jpg` | A dark beetle with only a point of green light at the tail | CC BY-SA 4.0, Nativeplants garden |
| `66_荧光_朽木.jpg` | Green glow on rotten wood. It is not an insect | CC BY-SA 2.0, Bruce McAdam |
| `67_萤火虫_两点绿光.jpg` | Two very small green points on black | CC BY-SA 4.0, Nativeplants garden |
| `68_星空_kloppenheim02_puresky.png` | A pure night sky. Clear, stars spread evenly, the moon near the horizon, no trees and no ground | CC0, original by Greg Zaal, made into a pure sky by Jarod Guest. Poly Haven: Kloppenheim 02 (Pure Sky) |

The lupine-meadow picture was already here, `57_萤火虫_花田.jpg`. It was not saved again.

## Already here, not replaced this time

- `56_萤火虫_草地.jpg`: dusk at the edge of a field. Only a few points of light on the ground.
- `57_萤火虫_花田.jpg`: above grass and lupines, yellow dashed points of light.
- `04_星空_qwantani_night_puresky.png`: a pure night sky, a bright galaxy, a large moon halo. CC0, Poly Haven: Qwantani Night (Pure Sky).
- `60_星空_qwantani_moonrise_puresky.png`: a pure night sky, the moon on the horizon. CC0.
- `61_星空_qwantani_moon_noon_puresky.png`: a pure sky, but a daytime moon, not a night sky.
- `59_星空_satara只要星空.jpg`: a star field cropped from Satara Night (no lamps). Trees remain along the lower edge.
- `05_星空_satara_night_no_lamps.png` and `06_星空_moonless_golf.png`: they have ground. No moon. The sky is darker than the pure night skies above.

## A darker night sky

The pure-sky pictures all have moonlight. The darker ones have no moon. The lower half of the frame still has ground. They are still only previews. The skybox was not changed.

| File | What you see | License |
| --- | --- | --- |
| `59_星空_satara只要星空.jpg` | The darkest patch of star field. No moon, sparse stars, trees along the lower edge | CC0, Greg Zaal. The upper half of Poly Haven: Satara Night (no lamps) |
| `05_星空_satara_night_no_lamps.png` | The whole frame. No moon, no lamps, trees and ground in the lower half | CC0, Greg Zaal. Poly Haven: Satara Night (No Lamps) |
| `06_星空_moonless_golf.png` | No moon. The zenith is darker, and there are distant lights on the horizon | CC0, Greg Zaal. Poly Haven: Moonless Golf |
| `69_星空_rogland_clear_night.png` | No moon. The galaxy is very bright, the rest of the sky is darker, and the lower half is a rocky shore | CC0, Greg Zaal. Poly Haven: Rogland Clear Night |

## What can go into a Unity skybox

`70_星空_纯净无月暗星.png` is a 2048 by 1024 latitude-longitude picture. The upper half is sparse stars, with no moon, and the stars are not blown out to white. The lower half is the dark of the same night sky, with no trees and no ground. The source is Satara Night (no lamps), CC0, Greg Zaal. The ground and the bright band near the horizon were removed.

Level 1's skybox uses `Skybox/Level1Stars`. The latitude-longitude mapping matches Skybox/Panoramic's Latitude Longitude, and each star has its own faint flicker. The material is `Assets/Game/Materials/Level1Sky.mat`. The texture is `Assets/Game/Textures/Level1NightSky.png`. The picture covers from the zenith to 18 degrees below the horizon, and below that it stays black. The density is about one sixth of the first time it was spread across the sky. The preview original was updated to match. Other levels' skyboxes were not changed. Level 1's directional light is silver-white starlight, intensity 0.4.
