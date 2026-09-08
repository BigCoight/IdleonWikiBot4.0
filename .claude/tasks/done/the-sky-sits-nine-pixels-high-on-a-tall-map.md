# The sky sits nine pixels high on a tall map

`core/tools/scenes/map_picture.py:_slid` copies `StaticBG`'s own arithmetic
straight out of the bundle::

    550 < getSceneHeight() && setY(round(screenY + _YinitialBG
                                         - screenY/(getSceneHeight()-540)*135))

The **horizontal** half of the same handler is confirmed to a tenth of a pixel
on three towns. The **vertical** half is not, and the two towns that could test
it are each out by the same amount.

| town | height | camera y | picture row found | the formula says | out by |
| --- | ---: | ---: | ---: | ---: | ---: |
| `wLavaaTown` | 1024 | 376 | 114 | 105 | **+9** |
| `uAquaaTown` | 1024 | 452 | 150 | 141 | **+9** |
| `zDesertaTown` | 544 | -32 | 240 | 240 | 0 |

`zDesertaTown` is 544 tall, under the handler's own 550 threshold, so its sky
does not slide at all and it agrees exactly. It is the only town whose sky
search fits well **and** it is the one that cannot test the vertical term.

**The 9 is additive, not a wrong divisor.** Solving for the divisor that would
explain each gives 452 for one town and 445 for the other; adding 9 explains
both to a tenth of a pixel. So it is a constant, and none of these is it:

- **the attachment.** All three `attachImageToActor` calls in the behaviour
  pass `(0, 0)`.
- **`_YinitialBG` being the file's `y` rather than the moved one.**
  `wLavaaTown` does not move its `StaticBG` at all and is out by the same 9;
  using the file's `y` on `uAquaaTown` makes it 24 out instead of 9.
- **the window's title bar.** A different title height shifts every town,
  including `zDesertaTown`, which is exact.
- **the camera.** It comes from the terrain and the actors land on it to within
  half a pixel in y.

**Not fudged in.** A constant that makes two pictures look right, with no
account of where it comes from, is the kind of plausible wrong value decision 22
exists to stop. The handler's own arithmetic is what ships and this is written
down instead.

**What would settle it:** a screenshot of one tall town taken at the top of the
map and another at the bottom. Two cameras on one map separate an additive
constant from a wrong divisor outright, which one camera per town cannot.
