# Experiment plan

1. **Pipeline sanity:** verify band alignment, cloud masks, index ranges, nodata handling and georeferencing on representative scenes.
2. **Baseline segmentation:** U-Net on source regions; hold out complete sites and dates.
3. **Few-shot adaptation:** compare prototype classifier and fine-tuning at 1/5/10/25/50 support tiles; five random support seeds minimum.
4. **Cross-region rotation:** train on two regions, adapt on support from third, test at disjoint target locations; rotate target.
5. **Ablation:** RGB vs multispectral vs indices vs combined; static vs temporal; imagery-only vs weather/soil-water context.
6. **Robustness:** season, crop/cover, cloud gaps, label tier, and calibration/error review.

Record config, code revision, data manifest, support tile IDs, seed, checkpoint and metrics for every run. Results are not supplied until actual data/model runs have completed.

