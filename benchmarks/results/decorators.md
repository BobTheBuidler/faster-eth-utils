#### [faster_eth_utils.decorators](https://github.com/BobTheBuidler/faster-eth-utils/blob/renovate/cchecksum-0.x/faster_eth_utils/decorators.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/renovate/cchecksum-0.x/benchmarks/test_decorators_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `replace_exceptions[mapped-exception]` | 8.941508365496962e-06 | 1.2416717124927254e-05 | -38.87% | -27.99% | 0.72x | ❌ |
| `replace_exceptions[no-exception]` | 1.2697430846699142e-06 | 1.2846716782057557e-06 | -1.18% | -1.16% | 0.99x | ❌ |
| `replace_exceptions[unmapped-exception]` | 6.452396640932425e-06 | 8.150713693824804e-06 | -26.32% | -20.84% | 0.79x | ❌ |
| `return_arg_type[float-pos0]` | 1.9038124430990152e-06 | 1.8148529988124998e-06 | 4.67% | 4.90% | 1.05x | ✅ |
| `return_arg_type[int-pos0]` | 1.818611550290865e-06 | 1.7602122669067879e-06 | 3.21% | 3.32% | 1.03x | ✅ |
| `return_arg_type[int-pos1]` | 1.7282748586180557e-06 | 1.7945149561981508e-06 | -3.83% | -3.69% | 0.96x | ❌ |
| `return_arg_type[str-pos0]` | 2.162667849422325e-06 | 2.116761620760417e-06 | 2.12% | 2.17% | 1.02x | ✅ |
| `return_arg_type[str-pos1]` | 2.1507367351226097e-06 | 2.1392010338774656e-06 | 0.54% | 0.54% | 1.01x | ✅ |
