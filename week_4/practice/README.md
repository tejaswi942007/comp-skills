# Week 4 practice: hypothesis testing and the bootstrap

Redoing two examples from *Computational and Inferential Thinking* (Data 8 textbook) in pandas/numpy instead of the book's `datascience` library.

## Questions
1. **Permutation (A/B) test** (`notebooks/hypothesis_test.ipynb`): Do babies of mothers who smoked weigh less at birth than babies of non-smokers? (Data 8 Ch 12.1)
2. **Bootstrap confidence interval** (`notebooks/bootstrap.ipynb`): What is the average age of mothers in the population, with a 95% confidence interval? (Data 8 Ch 13.2)

## Data
`data/raw/baby.csv`: 1,174 mother-baby pairs from a large hospital system, from the Data 8 textbook repo
(https://github.com/data-8/textbook/blob/main/assets/data/baby.csv). Columns: Birth Weight (oz), Gestational Days, Maternal Age, Maternal Height (in), Maternal Pregnancy Weight (lb), Maternal Smoker (True/False).

The book treats it as a simple random sample, though the original sampling was done in stages. Raw data is never edited.

## Structure
```
data/raw/     original data (read only)
notebooks/    one notebook per question
figures/      saved plots, dated file names
```

## How to run
Open each notebook from the `notebooks/` folder in VS Code (Jupyter) and run all cells. Needs pandas, numpy, matplotlib.

## Results
| Analysis | Result | Book's answer |
|---|---|---|
| Observed difference in mean birth weight (smokers − non-smokers) | _fill in_ | ≈ −9.27 oz |
| Permutation test p-value | _fill in_ | ≈ 0 |
| 95% bootstrap CI for mean maternal age | _fill in_ | ≈ 26.9 to 27.6 years |

## Notes / limitations
- Smoking was not randomly assigned, so the test shows an association, not causation. Smokers in this sample were also younger on average (a possible confounder).
- Bootstrap results vary a little run to run; set a random seed if you want identical numbers.
