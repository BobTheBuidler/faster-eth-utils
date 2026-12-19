#### [faster_eth_utils.numeric](https://github.com/BobTheBuidler/faster-eth-utils/blob/fix/validation-error-non-native-class/faster_eth_utils/numeric.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/fix/validation-error-non-native-class/benchmarks/test_numeric_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `clamp[above-upper]` | 4.47311339454127e-05 | 6.335976599109408e-05 | -41.65% | -29.40% | 0.71x | ❌ |
| `clamp[at-lower]` | 4.469592895416668e-05 | 6.405987906092585e-05 | -43.32% | -30.23% | 0.70x | ❌ |
| `clamp[at-upper]` | 4.483299905174847e-05 | 6.365134301256341e-05 | -41.97% | -29.56% | 0.70x | ❌ |
| `clamp[below-lower]` | 4.0110755311171586e-05 | 5.336746494331889e-05 | -33.05% | -24.84% | 0.75x | ❌ |
| `clamp[within-bounds]` | 4.474887217068556e-05 | 6.381009227717196e-05 | -42.60% | -29.87% | 0.70x | ❌ |
