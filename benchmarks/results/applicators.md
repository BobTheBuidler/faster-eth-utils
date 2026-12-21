#### [faster_eth_utils.applicators](https://github.com/BobTheBuidler/faster-eth-utils/blob/renovate/cchecksum-0.x/faster_eth_utils/applicators.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/renovate/cchecksum-0.x/benchmarks/test_applicators_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `apply_formatter_at_index[at-index-0]` | 5.544986343141637e-06 | 6.047701729759767e-06 | -9.07% | -8.31% | 0.92x | ❌ |
| `apply_formatter_at_index[at-index-1]` | 5.704099713816141e-06 | 6.089018535570506e-06 | -6.75% | -6.32% | 0.94x | ❌ |
| `apply_formatter_at_index[at-index-2]` | 5.48872643876233e-06 | 6.120236774395633e-06 | -11.51% | -10.32% | 0.90x | ❌ |
| `apply_formatter_if[condition-false]` | 7.914814433401498e-07 | 7.707469122275141e-07 | 2.62% | 2.69% | 1.03x | ✅ |
| `apply_formatter_if[condition-true]` | 9.71409067467049e-07 | 1.1578441777667923e-06 | -19.19% | -16.10% | 0.84x | ❌ |
| `apply_formatter_to_array[empty]` | 3.1927693268956565e-06 | 3.7277508696569813e-06 | -16.76% | -14.35% | 0.86x | ❌ |
| `apply_formatter_to_array[multi-item]` | 4.277103600804374e-06 | 4.846390909447139e-06 | -13.31% | -11.75% | 0.88x | ❌ |
| `apply_formatter_to_array[single-item]` | 3.5858892645110385e-06 | 4.31923450189824e-06 | -20.45% | -16.98% | 0.83x | ❌ |
| `apply_formatters_to_dict[all-keys-present]` | 7.80070578273038e-06 | 3.9065712099844175e-06 | 49.92% | 99.68% | 2.00x | ✅ |
| `apply_formatters_to_dict[key-not-present]` | 7.5760838886895045e-06 | 3.5389098714416096e-06 | 53.29% | 114.08% | 2.14x | ✅ |
| `apply_formatters_to_sequence[1-item]` | 6.273324497415726e-06 | 4.024884101137593e-06 | 35.84% | 55.86% | 1.56x | ✅ |
| `apply_formatters_to_sequence[2-items]` | 6.946183777498593e-06 | 4.419041070152024e-06 | 36.38% | 57.19% | 1.57x | ✅ |
| `apply_formatters_to_sequence[3-items]` | 7.310923965363017e-06 | 4.785681594293607e-06 | 34.54% | 52.77% | 1.53x | ✅ |
| `apply_formatters_to_sequence[4-items]` | 7.926289344841269e-06 | 5.180447549603138e-06 | 34.64% | 53.00% | 1.53x | ✅ |
| `apply_key_map[empty]` | 1.1436569793170005e-05 | 6.657198424934576e-06 | 41.79% | 71.79% | 1.72x | ✅ |
| `apply_key_map[single-key]` | 1.3776608239421082e-05 | 7.884408100953526e-06 | 42.77% | 74.73% | 1.75x | ✅ |
| `apply_key_map[two-keys]` | 1.5021334362834164e-05 | 9.076541879689236e-06 | 39.58% | 65.50% | 1.65x | ✅ |
| `apply_key_map[unrelated-key]` | 1.4269441972195255e-05 | 8.474456836086518e-06 | 40.61% | 68.38% | 1.68x | ✅ |
| `apply_one_of_formatters[first-matches]` | 1.1534877921706422e-06 | 1.1938912247157888e-06 | -3.50% | -3.38% | 0.97x | ❌ |
| `apply_one_of_formatters[second-matches]` | 1.57421929839045e-06 | 1.4881370073593822e-06 | 5.47% | 5.78% | 1.06x | ✅ |
| `combine_argument_formatters[one-formatter]` | 0.0001933931666660745 | 0.000832314461085157 | -330.37% | -76.76% | 0.23x | ❌ |
| `combine_argument_formatters[three-formatters]` | 0.0003416767220566395 | 0.0009810527047614682 | -187.13% | -65.17% | 0.35x | ❌ |
| `combine_argument_formatters[two-formatters]` | 0.0002666781075305402 | 0.0008044120423633592 | -201.64% | -66.85% | 0.33x | ❌ |
