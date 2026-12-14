# PyIncucyte AI context

# PyIncucyte overview

PyIncucyte asks an Incucyte instrument what vessels and scans exist, previews selected wells, plans downloads, and writes ImageJ-compatible TIFFs with a manifest.

The agent control boundary is headless and JSON-based. Use `probe_device`, `list_vessels`, `find_vessels`, or `find_scans` to ground identity; use `plan_download` before writing; then use `download` or `watch_once`. `preview` and `protocol` are read-only inspection workflows.

The runner can use a saved login, or an explicit `host` in request parameters. It never asks for a password through JSON. Login remains an existing CLI or GUI operation. The runner request's top-level `root` is an optional disposable credential-store directory for tests or isolated profiles, not an image source.

Download and watch actions write only the requested output folder, its manifest/index, cache, and resume ledger.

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

## Save a file list after downloading

Install the table support once with `python -m pip install "PyIncucyte[tables]"`. Continue in the Python session where you downloaded the images with `result = incucyte.fetch(options)`.

```python
print(result.errors, result.cancelled)
files = result.to_dataframe()
print(files[["well", "site", "frames", "complete"]])
result.to_csv("downloaded_files.csv")
```

Each row describes a written file. Use `path` to open it and `vessel_id`, `well` and `site` to identify it. Check `complete` before counting frames. A failed download may have no files, so also read the error list. Use `result.to_dict()` for the full metadata.

## Topics

- `connect-and-discover` — Connect and identify a vessel: Check the instrument, list vessels, and resolve the exact plate before planning.
- `overview` — PyIncucyte overview: Inspect, preview, plan, and download live-cell images from an Incucyte instrument.
- `plan-and-download` — Plan and download images: Preview output count and bytes before writing a resumable download.
- `preview` — Preview wells and channels: Fetch bounded thumbnails to check a vessel, well selection, channel, or processing recipe.
- `protocol` — Read the acquisition protocol: Inspect the plate layout, channels, exposure/stare settings, cadence, and progress.
- `troubleshooting` — PyIncucyte troubleshooting: Recognise common login, host, scan, output, and selection problems.
- `watch-once` — Download new scans once: Run one resumable poll for a scheduler or repeated agent call without leaving a worker running.

## Public topics

- `connect-and-discover` — Connect and identify a vessel: Check the instrument, list vessels, and resolve the exact plate before planning.
- `overview` — PyIncucyte overview: Inspect, preview, plan, and download live-cell images from an Incucyte instrument.
- `plan-and-download` — Plan and download images: Preview output count and bytes before writing a resumable download.
- `preview` — Preview wells and channels: Fetch bounded thumbnails to check a vessel, well selection, channel, or processing recipe.
- `protocol` — Read the acquisition protocol: Inspect the plate layout, channels, exposure/stare settings, cadence, and progress.
- `troubleshooting` — PyIncucyte troubleshooting: Recognise common login, host, scan, output, and selection problems.
- `watch-once` — Download new scans once: Run one resumable poll for a scheduler or repeated agent call without leaving a worker running.

Read the structured `pyincucyte_context.json` artifact or use `from pyincucyte import context` for topic reads and search.
