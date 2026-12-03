# Week 3 Checkpoint

## Question(s)

1. Do fighters in heavier weight classes absorb more significant strikes per minute?
   Used `sig_str_absorbed`, which is a per-minute rate, not a career total. A total grows with how many fights someone has had and how long those fights lasted, so it would mostly reflect experience. A per-minute rate puts newer and veteran fighters on the same scale.

## Data source

TidyTuesday 2026-07-07, UFC Athletes and Fight Data (ufc_athletes.csv), from the {fightr} R package.
https://github.com/rfordatascience/tidytuesday/tree/main/data/2026/2026-07-07

## How to rerun

## Cleaning steps

1. Loaded `ufc_athletes.csv`: 3,145 rows, 43 columns. For Question 1, dropped fighters missing `weight_class` (73) or `sig_str_absorbed` (211): 3,145 → 2,861 rows. Most fighters missing a strike rate have a 0–0 record, so they likely never fought in the UFC and have no fight time to compute a rate from.

## Results

I summarized each division with the median rather than the mean because sig_str_absorbed is right-skewed (mean 3.88, median 3.46, max 52.5), and the median is not pulled up by a few fighters with very short fight times.

## Limitations
