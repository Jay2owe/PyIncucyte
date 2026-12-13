"""Examples of the public tabular export contract."""
import pandas as pd


def test_result_export(tmp_path):
    from pyincucyte.models import DownloadResult, OutputFile
    result = DownloadResult(files=[OutputFile(tmp_path / "well.tif", 1, "A1", 1, 1)])
    assert result.to_dataframe().well.tolist() == ["A1"]
    assert DownloadResult().to_dataframe().empty
    path = tmp_path / "results.csv"
    result.to_csv(path)
    frame = result.to_dataframe()
    saved = pd.read_csv(path, dtype=str, keep_default_na=False)
    assert list(saved.columns) == list(frame.columns)
    assert saved.values.tolist() == frame.fillna("").astype(str).values.tolist()
    assert result.to_dataframe() is not frame
