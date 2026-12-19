#### [faster_eth_utils.applicators](https://github.com/BobTheBuidler/faster-eth-utils/blob/BobTheBuidler-patch-6/faster_eth_utils/applicators.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/BobTheBuidler-patch-6/benchmarks/test_applicators_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `apply_formatter_at_index[at-index-0]` | 7.5814548444039715e-06 | 8.638019773379492e-06 | -13.94% | -12.23% | 0.88x | ❌ |
| `apply_formatter_at_index[at-index-1]` | 7.5846380327479005e-06 | 8.723058852122717e-06 | -15.01% | -13.05% | 0.87x | ❌ |
| `apply_formatter_at_index[at-index-2]` | 7.679220270996791e-06 | 8.729446114771427e-06 | -13.68% | -12.03% | 0.88x | ❌ |
| `apply_formatter_if[condition-false]` | 9.521854643073254e-07 | 9.784571664280956e-07 | -2.76% | -2.69% | 0.97x | ❌ |
| `apply_formatter_if[condition-true]` | 1.1712464543036578e-06 | 1.4432058828927123e-06 | -23.22% | -18.84% | 0.81x | ❌ |
| `apply_formatter_to_array[empty]` | 4.348190935630587e-06 | 5.132898803580891e-06 | -18.05% | -15.29% | 0.85x | ❌ |
| `apply_formatter_to_array[multi-item]` | 5.65281294278462e-06 | 6.7330079916008645e-06 | -19.11% | -16.04% | 0.84x | ❌ |
| `apply_formatter_to_array[single-item]` | 4.699218346687358e-06 | 5.911590723373903e-06 | -25.80% | -20.51% | 0.79x | ❌ |
| `apply_formatters_to_dict[all-keys-present]` | 1.0763031004144126e-05 | 4.937569517643831e-06 | 54.12% | 117.98% | 2.18x | ✅ |
| `apply_formatters_to_dict[key-not-present]` | 1.0345906884415588e-05 | 4.474729746980949e-06 | 56.75% | 131.21% | 2.31x | ✅ |
| `apply_formatters_to_sequence[1-item]` | 8.480658728391328e-06 | 5.658827803215521e-06 | 33.27% | 49.87% | 1.50x | ✅ |
| `apply_formatters_to_sequence[2-items]` | 9.12188374504995e-06 | 6.162086628066555e-06 | 32.45% | 48.03% | 1.48x | ✅ |
| `apply_formatters_to_sequence[3-items]` | 9.715343323874515e-06 | 6.586569332867179e-06 | 32.20% | 47.50% | 1.48x | ✅ |
| `apply_formatters_to_sequence[4-items]` | 1.0476344980357172e-05 | 7.268725228702938e-06 | 30.62% | 44.13% | 1.44x | ✅ |
| `apply_key_map[empty]` | 1.5779348252818567e-05 | 8.800432934837947e-06 | 44.23% | 79.30% | 1.79x | ✅ |
| `apply_key_map[single-key]` | 1.842865259219864e-05 | 1.0704742877288e-05 | 41.91% | 72.15% | 1.72x | ✅ |
| `apply_key_map[two-keys]` | 2.0324249719023414e-05 | 1.2149728709072207e-05 | 40.22% | 67.28% | 1.67x | ✅ |
| `apply_key_map[unrelated-key]` | 1.9681433220161388e-05 | 1.1243810775814966e-05 | 42.87% | 75.04% | 1.75x | ✅ |
| `apply_one_of_formatters[first-matches]` | 1.4571073122330133e-06 | 1.5723033999209416e-06 | -7.91% | -7.33% | 0.93x | ❌ |
| `apply_one_of_formatters[second-matches]` | 1.8959840210361123e-06 | 1.909361722403453e-06 | -0.71% | -0.70% | 0.99x | ❌ |
| `combine_argument_formatters[one-formatter]` | 0.0003556471724148823 | 0.0012589970506915894 | -254.00% | -71.75% | 0.28x | ❌ |
| `combine_argument_formatters[three-formatters]` | 0.0005671140316976862 | 0.0014873680666666663 | -162.27% | -61.87% | 0.38x | ❌ |
| `combine_argument_formatters[two-formatters]` | 0.0004636518556642905 | 0.0015181253575668912 | -227.43% | -69.46% | 0.31x | ❌ |
