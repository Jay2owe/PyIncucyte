# autoscale() - Preview a well

<!-- function: autoscale -->

## Overview

Scale one fluorescence image for display.

## Quick example

```python
import pyincucyte as camera
from pyincucyte.preview import autoscale

frame = camera.demo_data()
preview = autoscale(frame, contrast="minmax")
print(preview.shape, preview.dtype)
```

## Syntax

```text
autoscale(array, contrast="auto", percentiles=(0.5, 99.5))
```

## Parameters

`array` supplies the image. For a colour image the first channel is used. `contrast="auto"` clips at the two `percentiles`. Use `"minmax"` for the frame range or `None` for bit-depth scaling.

## Returns

A NumPy array of unsigned 8-bit pixels. `preview.shape` gives rows and columns, `preview.dtype` is `uint8` and pixel values range from 0 to 255.

## Accessing results

```python
print(preview[16, 16])
print(preview.min(), preview.max())
print(frame[16, 16])
```

## Worked examples

Check how clipping changes dim features. The original 64 by 64 image retains its 16-bit values.

```python
clipped = autoscale(frame, percentiles=(1, 99))
print(clipped.min(), clipped.max())
```

## Visualisation

```python
from PIL import Image
Image.fromarray(preview).save("preview.png")
```

![Synthetic well with four bright spots](preview.png){ width="256" }

The image shows display intensities. Use the source array for measurements.

## Exporting results

```python
import numpy as np
np.save("original.npy", frame)
```

## Interpretation

Changing the display range changes contrast and can clip bright pixels.

## Common problems

An individually scaled image can hide a change in absolute intensity. Check the raw minimum and maximum.

## Related functions

[Plan a download](python.md) / [Read downloaded files](results.md)
