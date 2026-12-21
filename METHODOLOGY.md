# How these results were measured

- **Machine:** Intel(R) Xeon(R) Processor @ 2.30GHz, 8 logical CPUs, Linux x86-64. Measured 2026-12-20.
- **Exact restore:** every stored result was restored and compared byte-for-byte with the original before it was counted.
- **Sizes:** each figure is the complete stored output, including every header. Totals are sums of bytes, not averages of percentages.
- **Comparisons:** QSwift Flash is compared with LZ4, Turbo with Zstandard 3 and Maximus with Zstandard 19, each on identical files in the same sitting. "Smaller by" is `1 - QSwift bytes / their bytes`.
- **Restore speed:** in-memory restore of the same files, single thread, shown as a ratio where QSwift is faster.
- **Test sets:** a 30-file set of mixed web and application files, the public Silesia corpus (12 files), and the first 100 MB of the public ClickBench `hits` table in 16 MiB parts. Data-type sets are public sample files grouped by kind.
- **QStream batches:** 100 generated sample files per data type. The profile was learned from 80 separate files that are not among the 100 measured. "Batch total" is the 100 stored files plus the shared profile counted once. "Saved" compares that total with the same compressor's normal output for the same 100 files.
- **Scope:** QStream figures compare each compressor with and without a QStream profile. They are not a comparison with a compressor's own trained dictionary. Results depend on the data; measure your own files before planning capacity.

---

© 2026 Qytte · All Rights Reserved · https://qytte.com
