# PyIncucyte user guide

## Plan and download selected wells

This uses your saved instrument connection. Replace 38 with your vessel number and choose a new output directory. The plan selects the first 72 hours and two channels for 24 wells. Check the file count and estimated space. Uncomment the last two lines to download one stack per well and save the file list. Use result.to_dataframe() to inspect the list in Python.

```python
import pyincucyte as inc

with inc.IncucyteClient.from_saved() as client:
    plan = client.plan(
        vessel=38, output="./run-01", wells="A1-D6",
        channels="phase,green", layout="time_channel_stack",
        start_from="first", end_at="+72h",
    )
    print(plan.summary())
    # result = client.download(plan)
    # result.to_csv("wells.csv")
```

## Practice with synthetic data

Preview a well in a Python script or a notebook code cell. This example runs offline and leaves your files unchanged.

```python
import pyincucyte as inc
from pyincucyte.preview import autoscale

frame = inc.demo_data()
preview = autoscale(frame, contrast="minmax")
print(frame.shape, frame.dtype)
print(preview.min(), preview.max())
```

This synthetic green-channel well contains four bright spots. The 64 by 64 image holds 16-bit intensities. The preview scales these to 0 through 255 for display. Measure the original image and use the preview only for inspection. No microscope, login or download is needed.

## Start without an instrument

From a source checkout, run `python demo/run_demo.py`. A simulated device supplies a tiny acquisition to the real public client; the demo exports and verifies every pixel. Use `python demo/run_demo.py --show` to inspect it in the real viewer. The simulated transport is explicit; real device credentials, settings and outputs are not used.

## Download a real acquisition

```python
from pyincucyte import IncucyteClient

with IncucyteClient.from_saved() as instrument:
    vessels = instrument.vessels()
    result = instrument.fetch(vessel=vessels[0].id, output="./export")
    print(result.summary())
```

Sign in to the instrument in the desktop application first. Select a vessel, wells, channels and time window; Preview images shows representative data, while Preview download shows the intended export. Download writes the selected data; Sync continues to collect new scans.

Calibration, background subtraction and unmixing use the chosen processing recipe. Changing the desktop theme changes controls, not scientific pixels. Keep the output manifest beside its TIFFs so downstream tools can recover channels, timepoints and provenance.

## Reproduce and resume

The desktop can copy equivalent Python and command-line recipes. Saved presets retain choices, and the download state ledger supports resume. Presets, credentials and desktop settings use atomic replacement so a failed save preserves the previous file.

Use `python -m pyincucyte --help` for command discovery and `pyincucyte.context` for the machine-readable action guide. Live instrument availability and network latency are separate from simulated-device benchmarks.

## Save a file list after downloading

Install the table support once with `python -m pip install "PyIncucyte[tables]"`. Continue in the Python session where you downloaded the images with `result = incucyte.fetch(options)`.

```python
print(result.errors, result.cancelled)
files = result.to_dataframe()
print(files[["well", "site", "frames", "complete"]])
result.to_csv("downloaded_files.csv")
```

Each row describes a written file. Use `path` to open it and `vessel_id`, `well` and `site` to identify it. Check `complete` before counting frames. A failed download may have no files, so also read the error list. Use `result.to_dict()` for the full metadata.
