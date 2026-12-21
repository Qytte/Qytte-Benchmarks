# Qytte Benchmarks

Measured results for **QSwift** and **QStream**, the two licensed data-reduction products from [Qytte](https://qytte.com).
Every figure is a complete stored result that was restored and checked byte-for-byte. Measured 2026-12-20 on Intel(R) Xeon(R) Processor @ 2.30GHz, 8 logical CPUs, Linux x86-64.

This repository contains **results and documentation only**. QSwift and QStream are proprietary, licensed software; request an evaluation at https://qytte.com/licensing.

## Highlights

- **76.0% smaller than Zstandard 3** on a large JSON table file (133.2 KB → 31.9 KB) with QSwift Turbo, nothing to train.
- **20.3% smaller than Zstandard 3** across the business data set with QSwift Turbo.
- **59.6% less to store** on cloud service events when QStream is added to QSwift Maximus, shared profile included.
- **53.5% less to store** on cloud service events when QStream is added to Zstandard 19; every one of the six supported standard compressors gets smaller.

## 1 · QSwift on its own

QSwift is a file compressor with three strengths: **Flash** (compared with LZ4), **Turbo** (compared with Zstandard 3) and **Maximus** (compared with Zstandard 19). It needs no training and no profile.

### By data type

**Business data** - JSON, tables, SQL and message files · 6 files, 9.27 MB

| QSwift mode | Compared with | Their size | QSwift size | Smaller by | Restores faster by |
|---|---|---|---|---|---|
| QSwift Flash | LZ4 | 1.86 MB | 1.82 MB | 2.0% | 1.1× |
| QSwift Turbo | Zstandard 3 | 1.05 MB | 834.7 KB | 20.3% | 1.5× |
| QSwift Maximus | Zstandard 19 | 707.5 KB | 662.3 KB | 6.4% | 1.1× |

**Game assets** - textures, meshes and models · 6 files, 3.35 MB

| QSwift mode | Compared with | Their size | QSwift size | Smaller by | Restores faster by |
|---|---|---|---|---|---|
| QSwift Flash | LZ4 | 1.43 MB | 1.29 MB | 10.1% | 2.2× |
| QSwift Turbo | Zstandard 3 | 853.0 KB | 705.5 KB | 17.3% | 1.1× |
| QSwift Maximus | Zstandard 19 | 629.5 KB | 532.1 KB | 15.5% | 1.3× |

**Financial records** - trade and rate files, CSV and JSON lines · 8 files, 11.24 MB

| QSwift mode | Compared with | Their size | QSwift size | Smaller by | Restores faster by |
|---|---|---|---|---|---|
| QSwift Flash | LZ4 | 3.16 MB | 2.65 MB | 16.3% | 4.3× |
| QSwift Turbo | Zstandard 3 | 1.82 MB | 1.54 MB | 15.4% | 1.3× |
| QSwift Maximus | Zstandard 19 | 1.25 MB | 1.21 MB | 3.0% | 1.1× |

**Medical images** - raw MR and X-ray data · 2 files, 18.44 MB

| QSwift mode | Compared with | Their size | QSwift size | Smaller by | Restores faster by |
|---|---|---|---|---|---|
| QSwift Flash | LZ4 | 13.83 MB | 13.68 MB | 1.1% | 2.0× |
| QSwift Turbo | Zstandard 3 | 9.63 MB | 8.12 MB | 15.7% | 1.9× |
| QSwift Maximus | Zstandard 19 | 8.24 MB | 7.39 MB | 10.3% | 2.0× |

**Programs** - WebAssembly and ARM64 programs · 4 files, 2.71 MB

| QSwift mode | Compared with | Their size | QSwift size | Smaller by | Restores faster by |
|---|---|---|---|---|---|
| QSwift Flash | LZ4 | 1.56 MB | 1.47 MB | 5.6% | 2.9× |
| QSwift Turbo | Zstandard 3 | 1.12 MB | 977.9 KB | 12.6% | 1.4× |
| QSwift Maximus | Zstandard 19 | 942.0 KB | 877.5 KB | 6.8% | 1.7× |

### Public test sets

**30 mixed web and application files** · 4.93 MB

| QSwift mode | Compared with | Their size | QSwift size | Smaller by | Restores faster by |
|---|---|---|---|---|---|
| QSwift Flash | LZ4 | 2.20 MB | 2.04 MB | 7.1% | 2.8× |
| QSwift Turbo | Zstandard 3 | 1.47 MB | 1.21 MB | 17.7% | 1.3× |
| QSwift Maximus | Zstandard 19 | 1.17 MB | 1.06 MB | 9.5% | 1.6× |

**Silesia corpus, 12 files** · 211.94 MB

| QSwift mode | Compared with | Their size | QSwift size | Smaller by | Restores faster by |
|---|---|---|---|---|---|
| QSwift Flash | LZ4 | 100.88 MB | 90.28 MB | 10.5% | 1.7× |
| QSwift Turbo | Zstandard 3 | 66.14 MB | 57.42 MB | 13.2% | 1.4× |
| QSwift Maximus | Zstandard 19 | 52.89 MB | 51.63 MB | 2.4% | 1.4× |

**ClickBench table, 100 MB in 16 MiB parts** · 100.00 MB

| QSwift mode | Compared with | Their size | QSwift size | Smaller by | Restores faster by |
|---|---|---|---|---|---|
| QSwift Turbo | Zstandard 3 | 10.86 MB | 9.29 MB | 14.4% | 1.5× |

### Largest single-file gains

| File | Data type | QSwift mode | Compared with | Their size | QSwift size | Smaller by |
|---|---|---|---|---|---|---|
| `tables.json` | Business data | QSwift Turbo | Zstandard 3 | 133.2 KB | 31.9 KB | 76.0% |
| `tables.json` | Business data | QSwift Maximus | Zstandard 19 | 64.5 KB | 23.1 KB | 64.2% |
| `sample.json` | Business data | QSwift Turbo | Zstandard 3 | 6.1 KB | 2.4 KB | 60.6% |
| `KhronosGroup-ldr-l-01-3.dds` | Game assets | QSwift Maximus | Zstandard 19 | 15.4 KB | 8.6 KB | 44.5% |
| `KhronosGroup-ldr-l-01-3.dds` | Game assets | QSwift Turbo | Zstandard 3 | 18.8 KB | 13.1 KB | 30.2% |
| `sample.csv` | Business data | QSwift Turbo | Zstandard 3 | 30.1 KB | 23.5 KB | 21.8% |
| `assimp-2CylinderEngine.glb` | Game assets | QSwift Turbo | Zstandard 3 | 578.1 KB | 462.3 KB | 20.0% |

## 2 · QSwift with QStream

QStream learns what the files of one data type have in common and keeps it in a small profile that is stored once. Each file is then stored without repeating that shared part, and still restores on its own.

| Batch | Files | QSwift mode | Normal output | Batch total with QStream | Saved |
|---|---|---|---|---|---|
| Advertising bid events | 100 | QSwift Maximus | 44.1 KB | 21.3 KB | 51.8% |
| Advertising bid events | 100 | QSwift Turbo | 44.4 KB | 24.4 KB | 45.0% |
| Advertising bid events | 100 | QSwift Flash | 60.0 KB | 40.6 KB | 32.3% |
| Cloud service events | 100 | QSwift Maximus | 135.6 KB | 54.8 KB | 59.6% |
| Cloud service events | 100 | QSwift Turbo | 143.1 KB | 67.8 KB | 52.6% |
| Cloud service events | 100 | QSwift Flash | 206.1 KB | 134.4 KB | 34.8% |
| Webhook messages | 100 | QSwift Maximus | 43.3 KB | 27.6 KB | 36.2% |
| Webhook messages | 100 | QSwift Turbo | 44.2 KB | 32.9 KB | 25.5% |
| Webhook messages | 100 | QSwift Flash | 60.3 KB | 48.8 KB | 19.1% |

## 3 · QStream on the compressor you already use

The same profiles on standard compressors. "Batch total" is every stored file plus the shared profile, counted once.

**Advertising bid events** - 100 files of about 1.8 KB, profile learned from 80 separate files

| Compressor | Normal output | With QStream | Profile (once) | Batch total | Saved |
|---|---|---|---|---|---|
| Zstandard 3 | 44.4 KB | 20.3 KB | 4.2 KB | 24.4 KB | 45.0% |
| Zstandard 19 | 44.1 KB | 18.1 KB | 4.2 KB | 22.3 KB | 49.5% |
| Brotli 5 | 39.7 KB | 27.2 KB | 4.2 KB | 31.4 KB | 21.0% |
| Brotli 11 | 37.5 KB | 27.1 KB | 4.2 KB | 31.2 KB | 16.7% |
| zlib 6 | 43.0 KB | 18.5 KB | 4.2 KB | 22.6 KB | 47.4% |
| gzip 6 | 44.2 KB | 31.0 KB | 4.2 KB | 35.2 KB | 20.4% |
| LZ4 | 61.6 KB | 38.1 KB | 4.2 KB | 42.2 KB | 31.4% |
| Snappy | 62.9 KB | 38.2 KB | 4.2 KB | 42.3 KB | 32.7% |

**Cloud service events** - 100 files of about 4.7 KB, profile learned from 80 separate files

| Compressor | Normal output | With QStream | Profile (once) | Batch total | Saved |
|---|---|---|---|---|---|
| Zstandard 3 | 143.1 KB | 69.4 KB | 6.6 KB | 76.0 KB | 46.9% |
| Zstandard 19 | 135.8 KB | 56.6 KB | 6.6 KB | 63.2 KB | 53.5% |
| Brotli 5 | 126.5 KB | 86.9 KB | 6.6 KB | 93.6 KB | 26.0% |
| Brotli 11 | 111.8 KB | 77.5 KB | 6.6 KB | 84.2 KB | 24.7% |
| zlib 6 | 137.0 KB | 69.8 KB | 6.6 KB | 76.4 KB | 44.2% |
| gzip 6 | 138.2 KB | 92.3 KB | 6.6 KB | 99.0 KB | 28.4% |
| LZ4 | 207.6 KB | 129.3 KB | 6.6 KB | 135.9 KB | 34.5% |
| Snappy | 203.6 KB | 128.3 KB | 6.6 KB | 134.9 KB | 33.7% |

**Webhook messages** - 100 files of about 2.2 KB, profile learned from 80 separate files

| Compressor | Normal output | With QStream | Profile (once) | Batch total | Saved |
|---|---|---|---|---|---|
| Zstandard 3 | 44.2 KB | 28.2 KB | 4.7 KB | 32.9 KB | 25.5% |
| Zstandard 19 | 43.3 KB | 24.3 KB | 4.7 KB | 29.0 KB | 33.2% |
| Brotli 5 | 40.1 KB | 32.5 KB | 4.7 KB | 37.2 KB | 7.3% |
| zlib 6 | 42.8 KB | 24.9 KB | 4.7 KB | 29.6 KB | 30.7% |
| gzip 6 | 44.0 KB | 34.8 KB | 4.7 KB | 39.5 KB | 10.1% |
| LZ4 | 61.8 KB | 45.6 KB | 4.7 KB | 50.3 KB | 18.6% |
| Snappy | 65.3 KB | 45.7 KB | 4.7 KB | 50.4 KB | 22.8% |

## Files

| Path | Contents |
|---|---|
| `results/qswift-by-data-type.csv` | QSwift against LZ4, Zstandard 3 and Zstandard 19 by data type |
| `results/qswift-test-sets.csv` | QSwift on the mixed-file set, the Silesia corpus and a ClickBench table |
| `results/qswift-largest-file-gains.csv` | Single files with the largest gains |
| `results/qstream-batches.csv` | QStream batch results for QSwift and the standard compressors |
| `json/results.json` | The same results in one JSON file |
| `METHODOLOGY.md` | How the results were measured and counted |
| `baselines/standard-compressors.py` | Measures the standard compressors on your own files |
| `templates/my-results-template.csv` | Column layout for recording your own results |
| `SHA256SUMS.txt` | Checksum of every file |

## Try it on your own data

Run `baselines/standard-compressors.py` on a folder of your own files to see what the standard compressors store today, then request an evaluation at https://qytte.com/licensing to measure QSwift and QStream on the same files.

---

© 2026 Qytte · All Rights Reserved · https://qytte.com
