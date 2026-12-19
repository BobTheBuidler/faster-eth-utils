#### [faster_eth_utils.decorators](https://github.com/BobTheBuidler/faster-eth-utils/blob/renovate/cchecksum-0.x/faster_eth_utils/decorators.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/renovate/cchecksum-0.x/benchmarks/test_decorators_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `replace_exceptions[mapped-exception]` | 1.142304712023596e-05 | 1.457248521398112e-05 | -27.57% | -21.61% | 0.78x | ❌ |
| `replace_exceptions[no-exception]` | 1.374691771526575e-06 | 1.5679521902107215e-06 | -14.06% | -12.33% | 0.88x | ❌ |
| `replace_exceptions[unmapped-exception]` | 8.219742969379349e-06 | 9.536219843586628e-06 | -16.02% | -13.81% | 0.86x | ❌ |
| `return_arg_type[float-pos0]` | 2.066015436307607e-06 | 2.211601955003019e-06 | -7.05% | -6.58% | 0.93x | ❌ |
| `return_arg_type[int-pos0]` | 1.984216993855942e-06 | 2.122770700936267e-06 | -6.98% | -6.53% | 0.93x | ❌ |
| `return_arg_type[int-pos1]` | 1.8919210089380346e-06 | 2.013304934296324e-06 | -6.42% | -6.03% | 0.94x | ❌ |
| `return_arg_type[str-pos0]` | 2.5089393019306588e-06 | 2.5907668675344134e-06 | -3.26% | -3.16% | 0.97x | ❌ |
| `return_arg_type[str-pos1]` | 2.51162088889719e-06 | 2.597008677421769e-06 | -3.40% | -3.29% | 0.97x | ❌ |
