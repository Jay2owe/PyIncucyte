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


def test_offline_tutorial(tmp_path, monkeypatch):
    from pathlib import Path
    guide = Path(__file__).resolve().parents[1] / "docs/user-guide/README.md"
    text = guide.read_text(encoding="utf8").split("## Practice with synthetic data", 1)[1]
    example = text.split("```python", 1)[1].split("```", 1)[0]
    monkeypatch.chdir(tmp_path)
    namespace = {}
    exec(example, namespace)
    assert not list(tmp_path.iterdir())
    frame = namespace["frame"]
    preview = namespace["preview"]
    assert frame.shape == (64, 64) and frame.dtype.name == "uint16"
    assert preview.min() == 0 and preview.max() == 255


def test_workflow_guide(tmp_path, monkeypatch):
    from pathlib import Path

    guide = Path(__file__).resolve().parents[1] / 'docs/user-guide/README.md'
    section = guide.read_text(encoding="utf8").split('## Plan and download selected wells', 1)[1]
    code = section.split("```python", 1)[1].split("```", 1)[0]
    monkeypatch.chdir(tmp_path)
    ns = {}

    from unittest.mock import MagicMock
    import pyincucyte

    connect = MagicMock()
    monkeypatch.setattr(pyincucyte.IncucyteClient, "from_saved", connect)
    client = connect.return_value.__enter__.return_value
    exec(code, ns)
    client.download.assert_not_called()
    exec(code.replace("    # ", "    "), ns)
    assert client.download.call_args.args[0] is client.plan.return_value
    client.download.return_value.to_csv.assert_called_once()
