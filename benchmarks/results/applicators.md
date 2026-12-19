#### [faster_eth_utils.applicators](https://github.com/BobTheBuidler/faster-eth-utils/blob/renovate/cchecksum-0.x/faster_eth_utils/applicators.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/renovate/cchecksum-0.x/benchmarks/test_applicators_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `apply_formatter_at_index[at-index-0]` | 6.674095161393979e-06 | 7.810785636983949e-06 | -17.03% | -14.55% | 0.85x | ❌ |
| `apply_formatter_at_index[at-index-1]` | 6.614226900168187e-06 | 7.6001227611591644e-06 | -14.91% | -12.97% | 0.87x | ❌ |
| `apply_formatter_at_index[at-index-2]` | 6.570936329070659e-06 | 7.47860804954966e-06 | -13.81% | -12.14% | 0.88x | ❌ |
| `apply_formatter_if[condition-false]` | 7.437999768520488e-07 | 8.032488270121652e-07 | -7.99% | -7.40% | 0.93x | ❌ |
| `apply_formatter_if[condition-true]` | 9.313399704281041e-07 | 1.2066442632185192e-06 | -29.56% | -22.82% | 0.77x | ❌ |
| `apply_formatter_to_array[empty]` | 3.669392119353023e-06 | 4.440723163846491e-06 | -21.02% | -17.37% | 0.83x | ❌ |
| `apply_formatter_to_array[multi-item]` | 4.789352571051835e-06 | 5.625433478113738e-06 | -17.46% | -14.86% | 0.85x | ❌ |
| `apply_formatter_to_array[single-item]` | 4.050944903966923e-06 | 4.817995027481935e-06 | -18.94% | -15.92% | 0.84x | ❌ |
| `apply_formatters_to_dict[all-keys-present]` | 8.631721442476074e-06 | 4.459781122339741e-06 | 48.33% | 93.55% | 1.94x | ✅ |
| `apply_formatters_to_dict[key-not-present]` | 8.297627097581637e-06 | 3.982789438446603e-06 | 52.00% | 108.34% | 2.08x | ✅ |
| `apply_formatters_to_sequence[1-item]` | 7.18271018778269e-06 | 4.874694557811844e-06 | 32.13% | 47.35% | 1.47x | ✅ |
| `apply_formatters_to_sequence[2-items]` | 7.742925276578468e-06 | 5.346191665449174e-06 | 30.95% | 44.83% | 1.45x | ✅ |
| `apply_formatters_to_sequence[3-items]` | 8.239203278878424e-06 | 5.801112946693851e-06 | 29.59% | 42.03% | 1.42x | ✅ |
| `apply_formatters_to_sequence[4-items]` | 8.736052995089229e-06 | 6.225744435665499e-06 | 28.74% | 40.32% | 1.40x | ✅ |
| `apply_key_map[empty]` | 1.379300974571685e-05 | 8.348609363616146e-06 | 39.47% | 65.21% | 1.65x | ✅ |
| `apply_key_map[single-key]` | 1.5761200848289528e-05 | 9.635600669149079e-06 | 38.87% | 63.57% | 1.64x | ✅ |
| `apply_key_map[two-keys]` | 1.7396302182888474e-05 | 1.0764014022192474e-05 | 38.12% | 61.62% | 1.62x | ✅ |
| `apply_key_map[unrelated-key]` | 1.6701729486701888e-05 | 1.0212047182929318e-05 | 38.86% | 63.55% | 1.64x | ✅ |
| `apply_one_of_formatters[first-matches]` | 1.1619690720620067e-06 | 1.2417277600748366e-06 | -6.86% | -6.42% | 0.94x | ❌ |
| `apply_one_of_formatters[second-matches]` | 1.5152299051962631e-06 | 1.5351341994073616e-06 | -1.31% | -1.30% | 0.99x | ❌ |
| `combine_argument_formatters[one-formatter]` | 0.00021557574999775397 | 0.0009415011417328118 | -336.74% | -77.10% | 0.23x | ❌ |
| `combine_argument_formatters[three-formatters]` | 0.00037952597808867344 | 0.0011058269415134808 | -191.37% | -65.68% | 0.34x | ❌ |
| `combine_argument_formatters[two-formatters]` | 0.00030430269509423087 | 0.0008883185154316987 | -191.92% | -65.74% | 0.34x | ❌ |
