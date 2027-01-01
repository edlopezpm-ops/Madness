<!-- (kommiBo) Source-reviewed engineering note; optional diagnostic. -->
# Print a reproducible station schedule

Use a station schedule when matching a visible transverse curve to its longitudinal
location. Both generators use `x = L * i / (stations - 1)` with inclusive endpoints.
The example reads the source literals and prints index, normalized position, and X
in millimeters without constructing curves.

| Model | Index range | Increment | Middle station |
| --- | --- | ---: | --- |
| Monohull | 0..12 | 1000 mm | index 6 at X=6000 |
| Catamaran | 0..14 | 1000 mm | index 7 at X=7000 |

Expected output starts at X=0 and ends at each model's `L`. The assertions check
both endpoints and strict increasing order. The section label is formatted with
two digits; index 6 becomes `Station_06` on the monohull and
`Port_Hull_Station_06` or `Starboard_Hull_Station_06` on the catamaran.

The current odd station counts include the exact midpoint. An even count would not;
do not label the nearest section as the midpoint without calculating its position.
Increasing `stations` changes the number of generated objects and requires review
of the baseline validator. This example is a sampling calculation, not evidence
that lofts, surfaces, or solids exist: both generators create open guide curves.

## Run the complete example

Run from the repository root with Python 3. The example reads local source only.

```shell
python docs/examples/station-schedule.py
```

[Complete example](../examples/station-schedule.py). The script is intended to be run as supplied.

## Locate the nearest station when the count changes

With 47 samples there are 46 intervals. Adding one sample puts the midpoint
between two stations. Use exact fractions to detect a tie before rounding
coordinates for display. Paste this into Python 3 from the repository root.
The original schedules print first.

```python
from fractions import Fraction
import runpy

# (kommiBo) Reuse both source lengths and vary only the number of samples.
literals = runpy.run_path("docs/examples/station-schedule.py")["literals"]
for source in ("HullSample.py", "CatHullSample.py"):
    length = literals(source)["L"]
    midpoint = Fraction(length, 2)
    for count in (47, 48):
        positions = [Fraction(length * i, count - 1) for i in range(count)]
        offsets = [abs(x - midpoint) for x in positions]
        distance = min(offsets)
        nearest = [i for i, offset in enumerate(offsets) if offset == distance]
        if count == 47:
            assert nearest == [23] and distance == 0
        else:
            assert nearest == [23, 24] and distance == Fraction(length, 94)
        print(source, count, nearest, round(float(distance), 3))
```

At 48 stations both central sections lie half a step from midships. The
absolute X offset is 127.660 mm on the monohull and 148.936 mm on each
catamaran hull. Choosing only the first minimum would hide the second,
equally close section. The sampling change leaves Y and Z out of the
calculation.

## Source anchors

- [`HullSample.py`: `stations`](../../HullSample.py#L73).
- [`CatHullSample.py`: `create_single_hull`](../../CatHullSample.py#L96).
