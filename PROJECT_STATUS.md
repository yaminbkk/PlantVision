# PlantVision — Project Status

## Objective
Build a plant disease detection web application for banana and chili leaves while learning software engineering and machine learning.

Target: working app in 2 months, by 2027-02-22 (plan set 2026-12-22).

## Roadmap (8 weeks)
| Week | Dates | Work | Status |
|---|---|---|---|
| 1 | 2026-12-22 – 12-28 | Phase 1: image fundamentals; start choosing diseases and dataset | Phase 1 done 2026-12-22 |
| 2 | 12-29 – 2027-01-04 | Phase 2: organize dataset, check class balance | |
| 3 | 01-05 – 01-11 | Phase 3: install PyTorch + ultralytics, train first model | |
| 4 | 01-12 – 01-18 | Improve model; learn accuracy and confusion matrix | |
| 5 | 01-19 – 01-25 | Phase 4: FastAPI endpoint (image in, prediction out) | |
| 6 | 01-26 – 02-01 | Phase 5: Next.js upload and result pages | |
| 7 | 02-02 – 02-08 | Connect frontend to backend, fix bugs | |
| 8 | 02-09 – 02-22 | Buffer, README, demo | |

## Completed
### Phase 0 — Setup
- [x] Git repository and GitHub remote (origin: yaminbkk/Plantvision, branch main)
- [x] Python virtual environment (`.venv`, Python 3.13.17)
- [x] Pillow 13.0.0 and NumPy 2.5.5 installed
- [x] Project layout: `src/plantvision/`, `tests/`, `docs/`
- [x] CLAUDE.md and PROJECT_STATUS.md

### Phase 1 — Image fundamentals (done 2026-12-22)
Owner wrote `src/plantvision/load_image.py`, a preprocessing pipeline:
`load_image` → `prepare_image` → `to_array` → `normalize`
- [x] `load_image(filepath)`: open with Pillow, print size and mode, return image
- [x] `prepare_image(img, size=(224, 224))`: convert to RGB, resize, return image
- [x] `to_array(img)`: convert to NumPy array, print shape, dtype and first pixel
- [x] `normalize(arr)`: cast to float32 and divide by 255, values in 0–1

Concepts covered: f-strings, default parameters, `return` vs implicit `None`, Pillow `(width, height)` vs NumPy `(height, width, channels)`, RGBA vs RGB, dtype (`uint8`, `float32`), vectorization, reading tracebacks, silent bugs (wrong number with no error).

Debugging done by the owner: missing `return` causing `IndexError` downstream; typo 244 vs 224; unused auto-import `from json import load`; test image committed by mistake, then untracked and added to `.gitignore`.

## Next Task — Phase 2: Dataset
1. Decide which banana and chili leaf diseases to detect (keep the class list small for v1, include a "healthy" class).
2. Find an existing labelled dataset (Kaggle or Roboflow) instead of collecting photos.
3. Look at the data: number of images per class, image sizes, modes, backgrounds.

## Development Constraints
See CLAUDE.md "Who Writes What". Summary: owner writes core logic (image processing, dataset, model); Claude may write boilerplate (FastAPI, Next.js, config) with permission and line-by-line explanation. Small changes, run after each change, commit when working.

## Technical Decisions
- Start with image classification (YOLO classify), not detection: no bounding-box labelling needed.
- Use transfer learning with YOLO.
- Support banana and chili leaves.
- Input size 224×224 RGB, pixel values normalized to 0–1. Resizing to a square distorts aspect ratio; accepted for v1.
- Keep datasets, model weights and test images outside Git (.gitignore covers *.pt, runs/, datasets/, test.jpg).

## Open Issues
- Dataset and disease categories not chosen yet.
- PyTorch and ultralytics not installed yet (needed in week 3).
- No requirements.txt yet, so the environment is not reproducible from the repo.
- AGENTS.md still has the old rule "never implement features"; it conflicts with the updated CLAUDE.md.
- `test.jpg` (386 KB) remains in Git history (commit 0c3f631); harmless, left as is.
- Style nits in `load_image.py`: two blank lines between functions (PEP 8), spaces after commas; consider renaming the file to `preprocess.py`.
- Test image background is white; dataset backgrounds may bias the model — check in Phase 2.
