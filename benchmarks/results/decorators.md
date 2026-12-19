#### [faster_eth_utils.decorators](https://github.com/BobTheBuidler/faster-eth-utils/blob/BobTheBuidler-patch-6/faster_eth_utils/decorators.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/BobTheBuidler-patch-6/benchmarks/test_decorators_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `replace_exceptions[mapped-exception]` | 1.2612283274049116e-05 | 1.6666736466191694e-05 | -32.15% | -24.33% | 0.76x | ❌ |
| `replace_exceptions[no-exception]` | 1.5592332464607958e-06 | 1.7405985703317644e-06 | -11.63% | -10.42% | 0.90x | ❌ |
| `replace_exceptions[unmapped-exception]` | 9.004101555276603e-06 | 1.0844083911749256e-05 | -20.43% | -16.97% | 0.83x | ❌ |
| `return_arg_type[float-pos0]` | 2.5952873732402387e-06 | 2.5248874890653516e-06 | 2.71% | 2.79% | 1.03x | ✅ |
| `return_arg_type[int-pos0]` | 2.374730062370454e-06 | 2.4145871441745575e-06 | -1.68% | -1.65% | 0.98x | ❌ |
| `return_arg_type[int-pos1]` | 2.3074862018497898e-06 | 2.422177148609398e-06 | -4.97% | -4.74% | 0.95x | ❌ |
| `return_arg_type[str-pos0]` | 3.005851118220444e-06 | 3.0568807571265635e-06 | -1.70% | -1.67% | 0.98x | ❌ |
| `return_arg_type[str-pos1]` | 2.9146682914861856e-06 | 3.1845167818561508e-06 | -9.26% | -8.47% | 0.92x | ❌ |
