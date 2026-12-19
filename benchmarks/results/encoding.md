#### [faster_eth_utils.encoding](https://github.com/BobTheBuidler/faster-eth-utils/blob/fix/validation-error-non-native-class/faster_eth_utils/encoding.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/fix/validation-error-non-native-class/benchmarks/test_encoding_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `big_endian_to_int[32-ff-bytes]` | 1.963329369652098e-06 | 1.9407363192854662e-06 | 1.15% | 1.16% | 1.01x | ✅ |
| `big_endian_to_int[empty-bytes]` | 1.4138122663755917e-06 | 1.3352410032333096e-06 | 5.56% | 5.88% | 1.06x | ✅ |
| `big_endian_to_int[ff-byte]` | 1.5793364863255208e-06 | 1.4653028260490788e-06 | 7.22% | 7.78% | 1.08x | ✅ |
| `big_endian_to_int[one-byte]` | 1.5733050648994444e-06 | 1.467227965677182e-06 | 6.74% | 7.23% | 1.07x | ✅ |
| `big_endian_to_int[two-bytes]` | 1.5589103659243366e-06 | 1.4626712228773358e-06 | 6.17% | 6.58% | 1.07x | ✅ |
| `int_to_big_endian[255]` | 1.2262290981210286e-06 | 7.846399911832433e-07 | 36.01% | 56.28% | 1.56x | ✅ |
| `int_to_big_endian[256]` | 1.4624835291449539e-06 | 7.796982651192954e-07 | 46.69% | 87.57% | 1.88x | ✅ |
| `int_to_big_endian[max]` | 1.6644817691544282e-06 | 9.544456454251474e-07 | 42.66% | 74.39% | 1.74x | ✅ |
| `int_to_big_endian[one]` | 1.2164802980644436e-06 | 7.690739881634289e-07 | 36.78% | 58.17% | 1.58x | ✅ |
| `int_to_big_endian[zero]` | 1.330366971791721e-06 | 7.78209133547743e-07 | 41.50% | 70.95% | 1.71x | ✅ |
