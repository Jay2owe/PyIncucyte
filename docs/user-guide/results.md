# Read a download result

After [downloading in Python](python.md), keep the returned `result`. A **DownloadResult** describes the transfer. Each `result.files` item describes a single written file. An empty collection means there is no file to select.

## Check the transfer

```python
print(result.summary())
print(result.ok, result.cancelled, result.errors)
print(result.started_at, result.finished_at, result.duration_seconds)
print(result.paths)
if result.files:
    first = result.files[0]
    print(first.path, first.complete)
    print(first.to_dict())
```

The timestamps describe the transfer, not the acquisition. Check cancellation and each file's completeness even if there are no errors. `result.to_dict()` gives a dictionary representation.

## Inspect wells and sites

- `result.plan` holds the export request. `result.file_count` and `result.bytes_total` count written files and bytes. `result.manifest_path` locates the record. `result.cache` refers to local cache state.
- Use `result.by_well()` to inspect grouping by well. `first.vessel_id` and `first.vessel_name` identify the plate. `well`, `row`, `col` and `site` locate the image.
- Check `first.frames`, `frame_count`, `frames_expected`, `missing_frames` and `blank_planes` for gaps. Use `scan_times`, `elapsed` and `interval_s` for timing.
- Inspect `layout`, `axes`, `channels`, `channel_names`, `image_types`, `pixel_size_um` and `bytes` for file layout and scale. `processed` and `processing` describe transformations.

## Select files and export

Each row gives the path, vessel_id, well, site, frames, bytes and complete flag. Filter by `files.loc[files["well"] == "A1"]` for one well.

```python
files = result.to_dataframe()
print(files.head())
complete = files.loc[files["complete"] == True, "path"]
print(complete.tolist())
result.to_csv("all-files.csv")
complete.to_csv("complete-files.csv", index=False)
```

Both exports describe files. The pixel values stay in the images. Run in a new output directory to protect earlier exports.
