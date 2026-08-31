# GrasslandaTown, drawn from its own file

`scene-3.mbs` on **1.20d**, 960 by 544.

![GrasslandaTown](maps/GrasslandaTown.png)

## Placed from the file

- **17 of 17 actors**, each at the `x` and `y` its record states, at its own scale and angle.
- **5 layers**, drawn back to front by the `order` each one states; 2 of them draw a background picture.
- **13 of 13 regions**, outlined where their points put them.
- the colour behind everything, from the map's own backdrop.

## Not from the file

**Which picture each actor shows.** An actor instance names an actor type and nothing else, so every instance here is drawn as that type's sprite's declared default animation, frame 0. That is what the engine starts an actor on and not what the game ends up showing: 17 actors on this map are 5 different pictures.

| Actor type | Instances | All drawn as |
| --- | ---: | --- |
| `NPCs` | 7 | `TP_Pete` |
| `Scenery` | 7 | `Sewer` |
| `StaticBG` | 1 | `6` |
| `Backgrounds` | 1 | `Animation 0` |
| `Scenery3` | 1 | `bonfire` |

## Left out

Nothing. Every actor the file lists is in the picture.

