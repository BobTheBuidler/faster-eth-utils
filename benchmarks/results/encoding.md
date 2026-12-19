#### [faster_eth_utils.encoding](https://github.com/BobTheBuidler/faster-eth-utils/blob/BobTheBuidler-patch-6/faster_eth_utils/encoding.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/BobTheBuidler-patch-6/benchmarks/test_encoding_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `big_endian_to_int[32-ff-bytes]` | 2.2106667266749333e-06 | 1.9279971879808714e-06 | 12.79% | 14.66% | 1.15x | ✅ |
| `big_endian_to_int[empty-bytes]` | 1.6557958198400062e-06 | 1.346206419131201e-06 | 18.70% | 23.00% | 1.23x | ✅ |
| `big_endian_to_int[ff-byte]` | 1.7763854431493633e-06 | 1.5152786212855066e-06 | 14.70% | 17.23% | 1.17x | ✅ |
| `big_endian_to_int[one-byte]` | 1.782690704108708e-06 | 1.4886189999197025e-06 | 16.50% | 19.75% | 1.20x | ✅ |
| `big_endian_to_int[two-bytes]` | 1.7756807466401797e-06 | 1.4791753180619456e-06 | 16.70% | 20.05% | 1.20x | ✅ |
| `int_to_big_endian[255]` | 1.7005432172099003e-06 | 8.278115231359916e-07 | 51.32% | 105.43% | 2.05x | ✅ |
| `int_to_big_endian[256]` | 1.998176225438726e-06 | 8.340756010946606e-07 | 58.26% | 139.57% | 2.40x | ✅ |
| `int_to_big_endian[max]` | 2.1779215190500353e-06 | 1.0492023535816417e-06 | 51.83% | 107.58% | 2.08x | ✅ |
| `int_to_big_endian[one]` | 1.6967918322198997e-06 | 8.355781284304337e-07 | 50.76% | 103.07% | 2.03x | ✅ |
| `int_to_big_endian[zero]` | 1.8893579310476639e-06 | 8.40127329595881e-07 | 55.53% | 124.89% | 2.25x | ✅ |
