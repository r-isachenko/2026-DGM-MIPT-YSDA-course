# Source coverage
The twelve seminars were reviewed through 22 theory and practice notebooks. Duplicate VAE material in seminars 3 and 4 is consolidated. The recap covers the seminar sequence, not every separate lecture or every code cell.
| Seminar | Recap slides |
| --- | --- |
| 1 | 3, 4, 5 |
| 2 | 6, 7, 8 |
| 3 | 9, 10, 11, 12, 53 |
| 4 | 11, 12, 13, 14, 52, 53 |
| 5 | 15, 16 |
| 6 | 17, 18, 19, 20, 53 |
| 7 | 10, 21, 22, 23, 24, 25, 27, 51, 52 |
| 8 | 26, 27, 28, 29, 30, 52, 53 |
| 9 | 31, 32, 33, 34, 54 |
| 10 | 35, 36, 37, 38, 39, 54 |
| 11 | 40, 41, 42, 43, 44, 45, 46, 51, 54 |
| 12 | 34, 47, 48, 49, 50, 51, 52, 54 |

## Scope and semantic checks
- Reviewed: objective signs, flow direction, score/noise scaling, Langevin factor of two, DDIM time indices, guidance conventions, source figure captions, training versus sampling, frozen versus trainable components.
- The selected MNIST comparison uses a 200-step schedule, as labeled in the saved output.
- Portraits are two saved seeds, not a measured truncation sweep. Gaussian KL, Langevin and solver plots are explicitly illustrative.
- Correct SDXL base and refiner attachments were selected by their original notebook names (xl.png and refiner.png).
- No lecture sources, PDFs, merged artifacts or other seminar artifacts are modified. No neighboring lecture Recap or Summary is affected.
- The README publication change exposes Seminar 13 only; other unpublished rows remain hidden.
- No new GPU experiment is run. Existing outputs are reused as teaching examples, not current model rankings.
