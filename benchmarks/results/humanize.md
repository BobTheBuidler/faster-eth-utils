#### [faster_eth_utils.humanize](https://github.com/BobTheBuidler/faster-eth-utils/blob/BobTheBuidler-patch-6/faster_eth_utils/humanize.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/BobTheBuidler-patch-6/benchmarks/test_humanize_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `humanize_bytes[32-bytes]` | 3.3445828173582763e-06 | 2.208502013277424e-06 | 33.97% | 51.44% | 1.51x | ✅ |
| `humanize_bytes[empty]` | 1.122715028354805e-06 | 7.811550758816206e-07 | 30.42% | 43.72% | 1.44x | ✅ |
| `humanize_bytes[long]` | 3.379072058883978e-06 | 2.5189119130671465e-06 | 25.46% | 34.15% | 1.34x | ✅ |
| `humanize_bytes[short]` | 1.5343057065045877e-06 | 1.1166121263032875e-06 | 27.22% | 37.41% | 1.37x | ✅ |
| `humanize_hash[32-bytes]` | 3.5609545223984387e-06 | 2.2417748458167003e-06 | 37.05% | 58.85% | 1.59x | ✅ |
| `humanize_hash[empty]` | 1.3672866527054515e-06 | 8.030896582966033e-07 | 41.26% | 70.25% | 1.70x | ✅ |
| `humanize_hash[long]` | 3.6474468864348176e-06 | 2.3582602521195407e-06 | 35.34% | 54.67% | 1.55x | ✅ |
| `humanize_hash[short]` | 1.8487166154625967e-06 | 1.0960813528917098e-06 | 40.71% | 68.67% | 1.69x | ✅ |
| `humanize_hexstr[empty]` | 1.5508591248120903e-06 | 5.786695848820486e-07 | 62.69% | 168.00% | 2.68x | ✅ |
| `humanize_hexstr[short-0x]` | 3.921331096706015e-06 | 2.230597068191496e-06 | 43.12% | 75.80% | 1.76x | ✅ |
| `humanize_hexstr[short-no-0x]` | 3.2122320283477693e-06 | 1.8189111189716014e-06 | 43.38% | 76.60% | 1.77x | ✅ |
| `humanize_hexstr[very-long-0x]` | 3.85214536128559e-06 | 2.242326355192168e-06 | 41.79% | 71.79% | 1.72x | ✅ |
| `humanize_hexstr[very-long-no-0x]` | 3.1974056453121004e-06 | 1.8123440319035944e-06 | 43.32% | 76.42% | 1.76x | ✅ |
| `humanize_integer_sequence[consecutive]` | 2.9682757189853042e-05 | 2.4520306148064598e-05 | 17.39% | 21.05% | 1.21x | ✅ |
| `humanize_integer_sequence[disjoint]` | 3.557783777184994e-05 | 2.9883752147225272e-05 | 16.00% | 19.05% | 1.19x | ✅ |
| `humanize_integer_sequence[empty]` | 9.138139386647681e-07 | 5.836016328864407e-07 | 36.14% | 56.58% | 1.57x | ✅ |
| `humanize_integer_sequence[mixed]` | 4.418648319088406e-05 | 3.803175611616405e-05 | 13.93% | 16.18% | 1.16x | ✅ |
| `humanize_integer_sequence[single]` | 2.5905338188311133e-05 | 2.0215110670943515e-05 | 21.97% | 28.15% | 1.28x | ✅ |
| `humanize_integer_sequence[two-consecutive-ranges]` | 3.8980847078639237e-05 | 3.331499055088819e-05 | 14.53% | 17.01% | 1.17x | ✅ |
| `humanize_ipfs_uri[valid-cidv0]` | 5.7574911338469236e-05 | 5.739645403129136e-05 | 0.31% | 0.31% | 1.00x | ✅ |
| `humanize_seconds[fifty-nine-seconds]` | 1.956556036580542e-05 | 1.4134792054247968e-05 | 27.76% | 38.42% | 1.38x | ✅ |
| `humanize_seconds[negative]` | 2.4145503818522112e-05 | 1.3043929016453229e-05 | 45.98% | 85.11% | 1.85x | ✅ |
| `humanize_seconds[one-hour-one-minute-one-second]` | 2.8449933597772442e-05 | 1.496323018048575e-05 | 47.41% | 90.13% | 1.90x | ✅ |
| `humanize_seconds[one-hour]` | 1.8621724498970796e-05 | 1.3240012086774683e-05 | 28.90% | 40.65% | 1.41x | ✅ |
| `humanize_seconds[one-minute]` | 1.87296471594599e-05 | 1.3511606190971595e-05 | 27.86% | 38.62% | 1.39x | ✅ |
| `humanize_seconds[one-second]` | 2.067924244962555e-05 | 1.4236962596222655e-05 | 31.15% | 45.25% | 1.45x | ✅ |
| `humanize_seconds[zero]` | 8.476686031530412e-07 | 6.630177904810312e-07 | 21.78% | 27.85% | 1.28x | ✅ |
| `humanize_wei[ether]` | 0.00443830078636438 | 0.004449230520365044 | -0.25% | -0.25% | 1.00x | ❌ |
| `humanize_wei[gwei]` | 0.004426796542601308 | 0.0044319215654214875 | -0.12% | -0.12% | 1.00x | ❌ |
| `humanize_wei[wei]` | 0.004414852348213673 | 0.004437948569507079 | -0.52% | -0.52% | 0.99x | ❌ |
| `humanize_wei[zero]` | 4.669452278391933e-06 | 2.9071726993870823e-06 | 37.74% | 60.62% | 1.61x | ✅ |
| `is_ipfs_uri[empty]` | 1.5816421513476774e-05 | 1.6432575709866286e-05 | -3.90% | -3.75% | 0.96x | ❌ |
| `is_ipfs_uri[invalid-cid]` | 2.7866026769242703e-05 | 2.830262421540248e-05 | -1.57% | -1.54% | 0.98x | ❌ |
| `is_ipfs_uri[not-ipfs]` | 2.5823430171020952e-05 | 2.631670410267987e-05 | -1.91% | -1.87% | 0.98x | ❌ |
| `is_ipfs_uri[valid-cidv0]` | 2.866976388164104e-05 | 2.8304016999474476e-05 | 1.28% | 1.29% | 1.01x | ✅ |
