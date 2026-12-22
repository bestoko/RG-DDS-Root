"""Rebuild one RG DDS partition image in a new local file. Never writes to USB."""
from pathlib import Path
import argparse
import hashlib
import json
import shutil

HERE = Path(__file__).resolve().parent


def unpack(key, folder, output):
    database = HERE.parent / "partitions.json"
    if not database.exists():
        database = folder / "partitions.json"
    meta = json.loads(database.read_text(encoding="utf-8"))[key]
    name = Path(meta["file"])
    if name.parts[0] == "release":
        files = [folder / name.name]
        if name.suffix == ".001":
            files = sorted(folder.glob(name.stem + ".[0-9][0-9][0-9]"))
            if not files or any(p.suffix != f".{i:03}" for i, p in enumerate(files,1)):
                raise ValueError("Missing or nonconsecutive split parts")
    else:
        files = [HERE.parent.parent / name]
        if not files[0].exists():
            files = [folder / name.name]
    if output.exists():
        raise FileExistsError(output)
    if not all(p.is_file() for p in files):
        raise FileNotFoundError(name)
    partial = output.with_name(output.name + ".partial")
    created = False
    try:
        with partial.open("xb") as out:
            created = True
            if ".zst" in name.suffixes:
                import zstandard
                with zstandard.ZstdDecompressor().stream_writer(out,closefd=False) as stream:
                    for p in files:
                        with p.open("rb") as src:
                            shutil.copyfileobj(src,stream,1048576)
            else:
                with files[0].open("rb") as src:
                    shutil.copyfileobj(src,out)
        with partial.open("rb") as src:
            if partial.stat().st_size != meta["size"] or hashlib.file_digest(src,"sha256").hexdigest() != meta["sha256"]:
                raise ValueError("Size or SHA-256 mismatch. Check all files.")
        if output.exists():
            raise FileExistsError(output)
        partial.rename(output)
        print("Verified",output,meta["sha256"])
    finally:
        if created:
            partial.unlink(missing_ok=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("partition")
    parser.add_argument("downloads",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    unpack(args.partition,args.downloads,args.output)
