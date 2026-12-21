#!/usr/bin/env python3
"""Stores every file in a folder with the standard compressors and prints the totals.
Usage: python3 standard-compressors.py FOLDER
Needs: pip install zstandard lz4 brotli   (gzip and zlib are built in)"""
import gzip, pathlib, sys, zlib
codecs = {"zlib 6": lambda b: zlib.compress(b, 6), "gzip 6": lambda b: gzip.compress(b, 6)}
try:
    import zstandard
    codecs["Zstandard 3"] = lambda b: zstandard.ZstdCompressor(level=3).compress(b)
    codecs["Zstandard 19"] = lambda b: zstandard.ZstdCompressor(level=19).compress(b)
except ImportError: print("zstandard not installed, skipped")
try:
    import lz4.frame
    codecs["LZ4"] = lambda b: lz4.frame.compress(b)
except ImportError: print("lz4 not installed, skipped")
try:
    import brotli
    codecs["Brotli 5"] = lambda b: brotli.compress(b, quality=5)
    codecs["Brotli 11"] = lambda b: brotli.compress(b, quality=11)
except ImportError: print("brotli not installed, skipped")
if len(sys.argv) != 2: sys.exit(__doc__)
files = sorted(p for p in pathlib.Path(sys.argv[1]).rglob("*") if p.is_file())
total = sum(p.stat().st_size for p in files)
if not total: sys.exit("no files found")
print(f"{len(files)} files, {total:,} bytes")
for name, fn in codecs.items():
    stored = sum(len(fn(p.read_bytes())) for p in files)
    print(f"{name:14} {stored:>14,} bytes  {100 * (1 - stored / total):6.2f}% reduction")
