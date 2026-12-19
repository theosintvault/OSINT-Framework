import json
from pathlib import Path


def test_framework_catalog_is_valid_json():
    data = json.loads(Path("public/arf.json").read_text(encoding="utf-8"))
    assert isinstance(data, dict)
    assert data


def test_local_assets_exist():
    for path in ("public/css/arf.css", "public/js/arf.js", "public/js/d3.min.js"):
        assert Path(path).is_file()
