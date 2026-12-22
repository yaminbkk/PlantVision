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

### Phase 2 — Dataset (done 2026-12-22)
Sources (Kaggle, downloaded manually, not in Git):
- Banana: BananaLSD `shifatearman/bananalsd`, OriginalSet only (937 images). AugmentedSet kept aside in `datasets/raw/unused/` (not used: data leakage risk).
- Chili: `dhenyd/chili-plant-disease` (500 images, pre-split train/val/test 80/10/10). `whitefly` class dropped (pest, not a disease).

Local layout: `datasets/raw/banana/`, `datasets/raw/chili/{train,val,test}/` (folders renamed: `leaf curl` → `leaf_curl`, `leaf spot` → `leaf_spot`).

Owner wrote:
- `src/plantvision/count_image.py`: `count_images(folder)` prints images per class.
- `src/plantvision/build_dataset.py`: `split_files` (seeded shuffle, 80/10/10), `copy_files`, `build_banana` (sorted → seed 42 shuffle → cap 175 per class → split), `build_chili` (copy existing splits, prefix `chili_`, skip `whitefly`).

Result `datasets/plantvision/` (YOLO classify layout), 8 classes, 1,039 images: train 830, val 102, test 107.
Classes: banana_cordana, banana_healthy, banana_pestalotiopsis, banana_sigatoka, chili_healthy, chili_leaf_curl, chili_leaf_spot, chili_yellowish.

Concepts covered: pathlib, shutil, random seed and reproducibility, slicing, dict/set, nested loops, `continue`, data leakage, class imbalance, train/val/test. Bugs found: auto-imports shadowing names, missing `_` in folder name (stale folders must be deleted before rebuilding).

## Next Task — Phase 3: Train first model (on the desktop PC)
Environment on the PC (2026-12-22): done
- Python 3.13.16 in `.venv` (created with `uv venv --python 3.13`); pillow 13.0.0, numpy 2.5.5.
- PyTorch 2.14.1+cu130, torchvision 0.29.1+cu130, ultralytics 8.4.253; `torch.cuda.is_available()` = True on RTX 4070 Ti (driver CUDA 13.5).
- `requirements.txt` pins all of these; it includes `--extra-index-url https://download.pytorch.org/whl/cu130` for torch.
- Dataset on the PC: raw data in `datasets/raw/` (from the zip, moved from `datasets/banana` and `datasets/chili`), then `build_dataset.py` created `datasets/plantvision/` with train 830, val 102, test 107 (1,039 total) — matches the notebook.
- Training script `src/plantvision/train.py` (owner typed it; Claude wrote the first version with owner approval, then owner rewrote it): first run done, 2 epochs, RTX 4070 Ti. Val top1_acc 0.833 → 0.892, loss 1.464 → 0.5525. Weights in `runs/classify/runs/train/weights/best.pt` (gitignored).
- Next: commit the working state; then compare more epochs with confusion matrix and test set.

Training runs on the owner's desktop PC (NVIDIA GPU); the notebook has no GPU. Workflow: write code on notebook → commit → push; on PC: `git pull` → train. Always `git pull` before working on either machine.

PC setup checklist:
1. Install Python 3.13 (add to PATH) and Git; check `nvidia-smi` works.
2. `git clone https://github.com/yaminbkk/PlantVision.git`, create `.venv`, `pip install -r requirements.txt`.
3. Copy `plantvision_dataset.zip` (23 MB, on the notebook Desktop) to the PC and extract into `datasets/` → `datasets/plantvision/train|val|test`.
4. Install PyTorch with CUDA (version must match the PC's GPU driver) and `ultralytics`; verify `torch.cuda.is_available()` is True. Then add them to requirements.txt.
5. Owner writes the training script (YOLO classify, transfer learning) — short first run to confirm the pipeline works.

## Development Constraints
See CLAUDE.md "Who Writes What". Summary: owner writes core logic (image processing, dataset, model); Claude may write boilerplate (FastAPI, Next.js, config) with permission and line-by-line explanation. Small changes, run after each change, commit when working.

## Technical Decisions
- Start with image classification (YOLO classify), not detection: no bounding-box labelling needed.
- Use transfer learning with YOLO.
- Support banana and chili leaves.
- Input size 224×224 RGB, pixel values normalized to 0–1. Resizing to a square distorts aspect ratio; accepted for v1.
- Keep datasets, model weights and test images outside Git (.gitignore covers *.pt, runs/, datasets/, test.jpg).

## Open Issues
- `build_dataset.py` does not clear `datasets/plantvision` before rebuilding; stale folders remain if class names change (owner's follow-up: `shutil.rmtree`).
- Licenses of both Kaggle datasets not checked yet.
- AGENTS.md still has the old rule "never implement features"; it conflicts with the updated CLAUDE.md.
- `test.jpg` (386 KB) remains in Git history (commit 0c3f631); harmless, left as is.
- Style nits in `load_image.py`: two blank lines between functions (PEP 8), spaces after commas; consider renaming the file to `preprocess.py`.
- Test image background is white; dataset backgrounds may bias the model — check in Phase 2.
