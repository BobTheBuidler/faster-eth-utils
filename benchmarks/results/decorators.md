#### [faster_eth_utils.decorators](https://github.com/BobTheBuidler/faster-eth-utils/blob/fix/validation-error-non-native-class/faster_eth_utils/decorators.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/fix/validation-error-non-native-class/benchmarks/test_decorators_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `replace_exceptions[mapped-exception]` | 1.1318727987513613e-05 | 1.4562480850569878e-05 | -28.66% | -22.27% | 0.78x | ❌ |
| `replace_exceptions[no-exception]` | 1.3822012085538857e-06 | 1.5756720173452397e-06 | -14.00% | -12.28% | 0.88x | ❌ |
| `replace_exceptions[unmapped-exception]` | 8.16074745515694e-06 | 9.486775457341696e-06 | -16.25% | -13.98% | 0.86x | ❌ |
| `return_arg_type[float-pos0]` | 2.2046446185414585e-06 | 2.2194592503400857e-06 | -0.67% | -0.67% | 0.99x | ❌ |
| `return_arg_type[int-pos0]` | 2.0241131344488964e-06 | 2.136852671312146e-06 | -5.57% | -5.28% | 0.95x | ❌ |
| `return_arg_type[int-pos1]` | 1.9564963918971273e-06 | 2.0630542814558298e-06 | -5.45% | -5.17% | 0.95x | ❌ |
| `return_arg_type[str-pos0]` | 2.5737758302138585e-06 | 2.63797552954301e-06 | -2.49% | -2.43% | 0.98x | ❌ |
| `return_arg_type[str-pos1]` | 2.5873438441479466e-06 | 2.65423876846928e-06 | -2.59% | -2.52% | 0.97x | ❌ |
