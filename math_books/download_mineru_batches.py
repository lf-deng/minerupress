from __future__ import annotations

import argparse
import io
import re
import shutil
import sys
import zipfile
from pathlib import Path

import requests


DEFAULT_BATCHES = [
    "d120a83c-2e08-4276-85dd-602824b0a076",
    "eb25caa5-8fad-4338-85ec-894f2c4d8641",
    "ebf9159e-c638-492d-b082-0ecedeaad939",
    "49083ed7-9d63-47d2-be53-723095dac1be",
]

BASE_URL = "https://mineru.net"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Download completed MinerU batch results and extract them into resources/mineru."
    )
    parser.add_argument(
        "--book-yml",
        default="book.yml",
        help="Path to book.yml containing the MinerU API token and volume_uid.",
    )
    parser.add_argument(
        "--batch-id",
        action="append",
        dest="batch_ids",
        help="Batch id to download. Repeat for multiple ids. Defaults to the 4 known shufen2 batches.",
    )
    return parser.parse_args()


def extract_token(book_text: str) -> str:
    match = re.search(r'token:\s*"([^"]+)"', book_text)
    if not match:
        raise RuntimeError("Could not find api.token in book.yml")
    return match.group(1).strip()


def extract_volume_uid(book_text: str) -> str:
    match = re.search(r"^volume_uid:\s*(\S+)\s*$", book_text, re.MULTILINE)
    if not match:
        raise RuntimeError("Could not find top-level volume_uid in book.yml")
    return match.group(1).strip()


def api_get(session: requests.Session, path: str) -> dict:
    response = session.get(f"{BASE_URL}{path}", timeout=60)
    response.raise_for_status()
    body = response.json()
    if body.get("code") != 0:
        msg = body.get("msg", body.get("message", str(body)))
        raise RuntimeError(f"MinerU API error: {msg}")
    return body


def safe_extract_zip(content: bytes, out_dir: Path) -> None:
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(io.BytesIO(content)) as zf:
        root = out_dir.resolve()
        for member in zf.infolist():
            target = (out_dir / member.filename).resolve()
            if not target.is_relative_to(root):
                raise RuntimeError(f"Unsafe ZIP member path: {member.filename}")
        zf.extractall(out_dir)


def main() -> int:
    args = parse_args()
    book_yml = Path(args.book_yml).resolve()
    book_text = book_yml.read_text(encoding="utf-8")
    token = extract_token(book_text)
    volume_uid = extract_volume_uid(book_text)
    batch_ids = args.batch_ids or DEFAULT_BATCHES

    project_dir = book_yml.parent
    mineru_root = project_dir / "resources" / "mineru"
    mineru_root.mkdir(parents=True, exist_ok=True)

    session = requests.Session()
    session.headers["Authorization"] = f"Bearer {token}"

    for index, batch_id in enumerate(batch_ids, start=1):
        print(f"[{index}/{len(batch_ids)}] query batch {batch_id}")
        body = api_get(session, f"/api/v4/extract-results/batch/{batch_id}")
        result = body["data"]["extract_result"][0]
        state = result.get("state", "")
        if state != "done":
            raise RuntimeError(f"Batch {batch_id} is not done yet: state={state}")

        zip_url = result.get("full_zip_url", "")
        if not zip_url:
            raise RuntimeError(f"Batch {batch_id} has no full_zip_url")

        out_dir = mineru_root / f"{volume_uid}_part{index}"
        print(f"    download -> {out_dir.name}")
        zip_response = session.get(zip_url, timeout=300)
        zip_response.raise_for_status()
        safe_extract_zip(zip_response.content, out_dir)
        print(f"    extracted -> {out_dir}")

    print(f"Done. Extracted {len(batch_ids)} batch result(s) into {mineru_root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
