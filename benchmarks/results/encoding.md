#### [faster_eth_utils.encoding](https://github.com/BobTheBuidler/faster-eth-utils/blob/renovate/cchecksum-0.x/faster_eth_utils/encoding.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/renovate/cchecksum-0.x/benchmarks/test_encoding_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `big_endian_to_int[32-ff-bytes]` | 1.910095960023036e-06 | 1.8414795485115855e-06 | 3.59% | 3.73% | 1.04x | ✅ |
| `big_endian_to_int[empty-bytes]` | 1.390808410932079e-06 | 1.301949411427607e-06 | 6.39% | 6.83% | 1.07x | ✅ |
| `big_endian_to_int[ff-byte]` | 1.5313593319334134e-06 | 1.4395744918240193e-06 | 5.99% | 6.38% | 1.06x | ✅ |
| `big_endian_to_int[one-byte]` | 1.53789498974284e-06 | 1.434845383141005e-06 | 6.70% | 7.18% | 1.07x | ✅ |
| `big_endian_to_int[two-bytes]` | 1.521024748466743e-06 | 1.4384170788758352e-06 | 5.43% | 5.74% | 1.06x | ✅ |
| `int_to_big_endian[255]` | 1.2196949836178903e-06 | 7.557514887877153e-07 | 38.04% | 61.39% | 1.61x | ✅ |
| `int_to_big_endian[256]` | 1.4292457725688955e-06 | 7.481348788937777e-07 | 47.66% | 91.04% | 1.91x | ✅ |
| `int_to_big_endian[max]` | 1.651943556105052e-06 | 9.270911447303059e-07 | 43.88% | 78.19% | 1.78x | ✅ |
| `int_to_big_endian[one]` | 1.2120847622763237e-06 | 7.470944934378699e-07 | 38.36% | 62.24% | 1.62x | ✅ |
| `int_to_big_endian[zero]` | 1.3503440872384474e-06 | 7.603514729563035e-07 | 43.69% | 77.59% | 1.78x | ✅ |
