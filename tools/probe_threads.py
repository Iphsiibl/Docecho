import hashlib
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, "src")
import pymupdf  # noqa: E402

PATH = "samples/pdf/zh_wiki_python.pdf"
THREADS = int(sys.argv[1])
REPEAT = int(sys.argv[2]) if len(sys.argv) > 2 else 1


def extract(page):
    return page.get_text("dict")


def main():
    doc = pymupdf.open(PATH)
    pages = list(doc)
    hashes = []
    for _ in range(REPEAT):
        started = time.perf_counter()
        if THREADS == 1:
            results = [extract(p) for p in pages]
        else:
            with ThreadPoolExecutor(max_workers=THREADS) as pool:
                results = list(pool.map(extract, pages))
        elapsed = time.perf_counter() - started
        digest = hashlib.sha256(
            "".join(str(r["blocks"][0]["bbox"]) if r.get("blocks") else "" for r in results)
            .encode()).hexdigest()[:16]
        text_len = sum(len(str(r)) for r in results)
        hashes.append((digest, text_len))
        print(f"threads={THREADS} run={_}: {elapsed:.3f}s digest={digest} len={text_len}")
    doc.close()
    unique = set(hashes)
    print(f"一致性: {'一致' if len(unique) == 1 else '不一致! ' + str(hashes)}")


if __name__ == "__main__":
    main()
