#### [faster_eth_utils.applicators](https://github.com/BobTheBuidler/faster-eth-utils/blob/fix/validation-error-non-native-class/faster_eth_utils/applicators.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/fix/validation-error-non-native-class/benchmarks/test_applicators_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `apply_formatter_at_index[at-index-0]` | 6.743921799954843e-06 | 7.804466108961109e-06 | -15.73% | -13.59% | 0.86x | ❌ |
| `apply_formatter_at_index[at-index-1]` | 6.729096648121413e-06 | 7.72777590533466e-06 | -14.84% | -12.92% | 0.87x | ❌ |
| `apply_formatter_at_index[at-index-2]` | 6.73606580065042e-06 | 7.674340701148056e-06 | -13.93% | -12.23% | 0.88x | ❌ |
| `apply_formatter_if[condition-false]` | 7.600947740230923e-07 | 8.213292681638788e-07 | -8.06% | -7.46% | 0.93x | ❌ |
| `apply_formatter_if[condition-true]` | 9.19861732371874e-07 | 1.2328782472775946e-06 | -34.03% | -25.39% | 0.75x | ❌ |
| `apply_formatter_to_array[empty]` | 3.747690673018873e-06 | 4.487092953778207e-06 | -19.73% | -16.48% | 0.84x | ❌ |
| `apply_formatter_to_array[multi-item]` | 4.90405144271439e-06 | 5.7806490045377715e-06 | -17.87% | -15.16% | 0.85x | ❌ |
| `apply_formatter_to_array[single-item]` | 4.14788247715739e-06 | 4.955769530077281e-06 | -19.48% | -16.30% | 0.84x | ❌ |
| `apply_formatters_to_dict[all-keys-present]` | 8.855351112482664e-06 | 4.3690169614145735e-06 | 50.66% | 102.69% | 2.03x | ✅ |
| `apply_formatters_to_dict[key-not-present]` | 8.516137911087817e-06 | 3.928602988082134e-06 | 53.87% | 116.77% | 2.17x | ✅ |
| `apply_formatters_to_sequence[1-item]` | 7.359863194994818e-06 | 5.0712094731560936e-06 | 31.10% | 45.13% | 1.45x | ✅ |
| `apply_formatters_to_sequence[2-items]` | 7.946746378744434e-06 | 5.477104227107725e-06 | 31.08% | 45.09% | 1.45x | ✅ |
| `apply_formatters_to_sequence[3-items]` | 8.467844501976801e-06 | 5.944534735946694e-06 | 29.80% | 42.45% | 1.42x | ✅ |
| `apply_formatters_to_sequence[4-items]` | 8.925245058567231e-06 | 6.313687797868616e-06 | 29.26% | 41.36% | 1.41x | ✅ |
| `apply_key_map[empty]` | 1.4178571933111784e-05 | 8.498876215665553e-06 | 40.06% | 66.83% | 1.67x | ✅ |
| `apply_key_map[single-key]` | 1.6674795510943533e-05 | 9.803647638305014e-06 | 41.21% | 70.09% | 1.70x | ✅ |
| `apply_key_map[two-keys]` | 1.7796273308764892e-05 | 1.1135284618368254e-05 | 37.43% | 59.82% | 1.60x | ✅ |
| `apply_key_map[unrelated-key]` | 1.7096553152372797e-05 | 1.0404906731906876e-05 | 39.14% | 64.31% | 1.64x | ✅ |
| `apply_one_of_formatters[first-matches]` | 1.1899837496494e-06 | 1.2690139904131907e-06 | -6.64% | -6.23% | 0.94x | ❌ |
| `apply_one_of_formatters[second-matches]` | 1.5756258586608955e-06 | 1.5569258813392954e-06 | 1.19% | 1.20% | 1.01x | ✅ |
| `combine_argument_formatters[one-formatter]` | 0.00022264443749797636 | 0.0009642040606058799 | -333.07% | -76.91% | 0.23x | ❌ |
| `combine_argument_formatters[three-formatters]` | 0.0003845511702563989 | 0.0011578504150478932 | -201.09% | -66.79% | 0.33x | ❌ |
| `combine_argument_formatters[two-formatters]` | 0.0003029743340241621 | 0.0009126023026024167 | -201.21% | -66.80% | 0.33x | ❌ |
