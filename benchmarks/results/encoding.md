#### [faster_eth_utils.encoding](https://github.com/BobTheBuidler/faster-eth-utils/blob/renovate/cchecksum-0.x/faster_eth_utils/encoding.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/renovate/cchecksum-0.x/benchmarks/test_encoding_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `big_endian_to_int[32-ff-bytes]` | 1.5632415002416597e-06 | 1.3959752769188268e-06 | 10.70% | 11.98% | 1.12x | ✅ |
| `big_endian_to_int[empty-bytes]` | 1.1952817459002706e-06 | 1.0400257145102815e-06 | 12.99% | 14.93% | 1.15x | ✅ |
| `big_endian_to_int[ff-byte]` | 1.2655597347938273e-06 | 1.1308834309674246e-06 | 10.64% | 11.91% | 1.12x | ✅ |
| `big_endian_to_int[one-byte]` | 1.2652865573130933e-06 | 1.1286295330683634e-06 | 10.80% | 12.11% | 1.12x | ✅ |
| `big_endian_to_int[two-bytes]` | 1.2928016776985358e-06 | 1.1335469011986424e-06 | 12.32% | 14.05% | 1.14x | ✅ |
| `int_to_big_endian[255]` | 1.257830581194485e-06 | 6.552391980236257e-07 | 47.91% | 91.97% | 1.92x | ✅ |
| `int_to_big_endian[256]` | 1.4344648200628433e-06 | 6.227152234394096e-07 | 56.59% | 130.36% | 2.30x | ✅ |
| `int_to_big_endian[max]` | 1.5269485466212496e-06 | 7.737848200407109e-07 | 49.32% | 97.34% | 1.97x | ✅ |
| `int_to_big_endian[one]` | 1.2384169601227236e-06 | 6.505178780911971e-07 | 47.47% | 90.37% | 1.90x | ✅ |
| `int_to_big_endian[zero]` | 1.3617924732820835e-06 | 6.629065346534492e-07 | 51.32% | 105.43% | 2.05x | ✅ |
