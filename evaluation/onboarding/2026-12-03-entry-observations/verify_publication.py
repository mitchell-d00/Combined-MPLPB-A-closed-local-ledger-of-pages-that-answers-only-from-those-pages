"""Verify the published observation bytes without running an experiment."""
from pathlib import Path
import hashlib
import json
import zipfile


def verify(root):
    root = Path(root).resolve()
    manifest = json.loads((root / "PUBLICATION.json").read_text())
    images = json.loads((root / "images.json").read_text())
    paths = set()
    retained_jpgs = set()
    archives = 0
    for item in manifest["files"]:
        name = item["path"]
        path = (root / name).resolve()
        path.relative_to(root)
        assert name not in paths, f"Duplicate path: {name}"
        paths.add(name)
        data = path.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        assert len(data) == item["bytes"], name
        assert digest == item["sha256"], name
        if path.suffix.lower() == ".jpg":
            retained_jpgs.add(digest)
        if path.suffix.lower() == ".zip":
            with zipfile.ZipFile(path) as archive:
                assert archive.testzip() is None, name
                assert all(not Path(n).is_absolute() and ".." not in Path(n).parts
                           for n in archive.namelist()), name
            archives += 1
    indexed = set()
    for image in images:
        assert image["path"] in paths, image["id"]
        assert image["sha256"] not in indexed, image["id"]
        assert hashlib.sha256((root / image["path"]).read_bytes()).hexdigest() == image["sha256"]
        indexed.add(image["sha256"])
    assert indexed == retained_jpgs, "Image index does not cover every unique retained JPG"
    assert len(images) == manifest["original_image_count"] == 41
    assert archives == 5
    return {"retained_files": len(paths), "unique_original_images": len(indexed),
            "zip_crc_checks": archives, "scope": "byte integrity only"}


if __name__ == "__main__":
    print(json.dumps(verify(Path(__file__).parent), sort_keys=True))
