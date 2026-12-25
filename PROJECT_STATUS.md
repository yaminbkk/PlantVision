# PlantVision — Project Status

## Objective
Build a plant disease detection web application for banana and chili leaves while learning software engineering and machine learning.

Target: working app in 2 months, by 2027-02-22 (plan set 2026-12-22).

## Roadmap (8 weeks)
| Week | Dates | Work | Status |
|---|---|---|---|
| 1 | 2026-12-22 – 12-28 | Phase 1: image fundamentals; start choosing diseases and dataset | Phase 1 done 2026-12-22 |
| 2 | 12-29 – 2027-01-04 | Phase 2: organize dataset, check class balance | Done 2026-12-22 |
| 3 | 01-05 – 01-11 | Phase 3: install PyTorch + ultralytics, train first model | Done 2026-12-22 |
| 4 | 01-12 – 01-18 | Improve model; learn accuracy and confusion matrix | Confusion matrix read 2026-12-22; model improvement not started |
| 5 | 01-19 – 01-25 | Phase 4: FastAPI endpoint (image in, prediction out) | Done; manual /docs test passed 2026-12-24 |
| 6 | 01-26 – 02-01 | Phase 5: Next.js upload and result pages | Upload and result page working 2026-12-24, with image preview and Thai disease names; app-like mobile UI done 2026-12-25 |
| 7 | 02-02 – 02-08 | Connect frontend to backend, fix bugs | Frontend calls /predict (2026-12-24) |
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

### Phase 3 — First model (done 2026-12-22, on the desktop PC)
Workflow: training runs on the desktop PC (RTX 4070 Ti); the notebook has no GPU. Always `git pull` before working on either machine.

Environment:
- Python 3.13.16 in `.venv` (`uv venv --python 3.13`; the PC's system Python is 3.14).
- PyTorch 2.14.1+cu130, torchvision 0.29.1+cu130, ultralytics 8.4.253; `torch.cuda.is_available()` = True (driver CUDA 13.5).
- `requirements.txt` pins all packages and has `--extra-index-url https://download.pytorch.org/whl/cu130` for torch.

Dataset on the PC: `plantvision_dataset.zip` holds the raw data (`banana/`, `chili/`), not the built dataset. Extract into `datasets/raw/`, then run `.venv/bin/python src/plantvision/build_dataset.py` → `datasets/plantvision/` with train 830, val 102, test 107 (matches the notebook).

Scripts:
- `src/plantvision/train.py`: `YOLO("yolo11n-cls.pt")` (transfer learning), `data=datasets/plantvision`, `imgsz=224`, `device=0`, `epochs=5`. Bugs fixed by the owner: path typo `platvision`, `projects` → `project`.
- `src/plantvision/evaluate.py`: `model.val(split="test")` on the best weights, prints top1/top5.

Results:
- 2-epoch run: val top1 0.892 (`runs/classify/runs/train/`).
- 5-epoch run (`runs/classify/runs/train-2/`): val top1 0.765, 0.892, 0.892, **0.902**, 0.873; val loss lowest at epoch 3 (0.341), then rising (early overfitting). `best.pt` = epoch 4 (verified top1 0.90196).
- **Test set (107 images): top1 0.925** (99/107). top5 = 1.0 (not informative with 8 classes).
- Confusion matrix (`runs/classify/val/confusion_matrix.svg`; columns = true class, rows = predicted): no banana↔chili confusion. Errors: banana_sigatoka → cordana 3; banana_pestalotiopsis → cordana 1, sigatoka 1; chili_healthy → leaf_curl 2; chili_yellowish → leaf_curl 1. Chili has only 10 test images per class, so 1 error = 10%.

Concepts covered: epoch, train vs val loss, overfitting signs, choosing a checkpoint, why test set is separate from model selection, reading a confusion matrix, warnings vs errors (triton `_POSIX_C_SOURCE` and PIL metadata warnings are harmless).

### Phase 4 — FastAPI endpoint (code done 2026-12-22, on the desktop PC)
`src/plantvision/api.py` (commits 1b2bbc4, 73c524b, b1186f9, 4a192fe):
- Loads `models/best.pt` once at startup (relative path: run uvicorn from the project root).
- `GET /health` → `{"status": "ok"}`.
- `POST /predict` (multipart `file`): Pillow opens the bytes and converts to RGB, `model.predict(imgsz=224)`, returns `class`, `confidence` and `probabilities` for all 8 classes.
- Non-image upload → HTTP 400 "File is not a valid image" (`UnidentifiedImageError`).
- CORS allows `http://localhost:3000` (Next.js dev server), methods GET and POST.
- Dependencies pinned: fastapi 0.168.4, uvicorn 0.58.0, python-multipart 0.0.37.

Run: `uvicorn src.plantvision.api:app --reload`, then test at `http://127.0.0.1:8000/docs`.

### Notebook-only setup (2026-12-24)
- The desktop PC is no longer used; PC steps in Phase 3 are history.
- `.venv` has CPU builds: torch 2.14.1+cpu, torchvision 0.29.1+cpu, ultralytics 8.4.253.
- `train.py` picks GPU or CPU automatically. CPU training, 5 epochs: about 105 s, best val top1 0.912 (epoch 3).
- **Baseline for `models/best.pt` on the test set (2026-12-25): top1 0.935** (100/107), top5 1.0. One image more than the PC model (0.925), not a meaningful difference. `evaluate.py` now loads `models/best.pt` with `device="cpu"`.
- `models/best.pt` is a copy of `runs/classify/runs/train/weights/best.pt` (not in Git).
- Manual `/docs` test: a pestalotiopsis test image predicted correctly; `README.md` upload returned HTTP 400.
- PowerShell blocks `npm.ps1`: use `npm.cmd run dev`.

### Phase 5 — Mobile UI (2026-12-25)
Written by Claude at the owner's request; the owner still has to review and explain it back.
- `frontend/app/page.tsx`: photo, analyze and result states; camera via `<input capture="environment">`.
- `ResultPanel.tsx` (result, top 3 scores, warning below 60%), `diseases.ts` (Thai names), `icons.tsx` (SVG), `page.module.css`, colors in `globals.css`.
- `next.config.ts` forwards `/api/*` to FastAPI on port 8000, so the page no longer needs CORS.
- `manifest.ts` and icons for "Add to Home Screen".
- 20-epoch training: val top1 0.922 vs 0.912 for 5 epochs (one image), overfitting after about epoch 10; kept the 5-epoch model.
- Phone test: `npm.cmd run build`, then `npm.cmd run start`, open `http://<notebook Wi-Fi IP>:3000`. Not yet tried on a real phone.

### Dataset v2 and second model (2026-12-25)
Problem: online banana photos were predicted as chili. Cause: all banana training images were close-ups, while most chili images showed whole plants.
- `download_datasets.py` → `datasets/raw/extra/`; `build_v2.py` → `datasets/plantvision_v2/` (train 1,370, val 220, test 232). `datasets/plantvision/` is unchanged.
- `build_v2.py` drops near-duplicate images across splits. 13 of the 107 original test images had a copy in train/val, so the old 0.935 was somewhat too high.
- `compare_models.py SPLIT MODEL...` scores each image source separately.
- Trained 20 epochs (`runs/classify/runs/train-3`). Test, old → new model: original 100 → 102 of 107; Ethiopia whole banana leaves 0 → 69 of 72; Tanzania 16 → 18 of 18; COLD chili 23 → 31 of 35.
- `models/best.pt` is the new model; the old one is `models/best_v1.pt` (neither is in Git).
- No new images yet for cordana, pestalotiopsis, leaf curl or yellowish; whole-leaf banana photos exist only for healthy and sigatoka.

## Next Task
Waiting for Wi-Fi (about 9 GB, all CC BY 4.0): Mendeley `hzttvh774g` (cordana, sigatoka, healthy), Mendeley `wzc6r6w5w5` (leaf curl, healthy), Zenodo 23322122 (yellow; only 5 infected plants, split by plant). No new source found for pestalotiopsis.
Test on a real phone with photos taken outside the dataset.
Recommended (Week 4): improve the model — try `yolo11s-cls.pt` or more epochs with early stopping; choose the model by val top1, then compare its test top1 against the 0.935 baseline; look at misclassified images (`val_batch*_pred.jpg`).
Run API and `npm.cmd run dev` together.

## Development Constraints
See CLAUDE.md "Who Writes What". Since 2026-12-22 (owner approval) Claude may write any file, with line-by-line explanation; the owner may still choose to write a file and then gets hints first. Small changes, owner runs after each change, commit when working.

## Technical Decisions
- Start with image classification (YOLO classify), not detection: no bounding-box labelling needed.
- Use transfer learning with YOLO.
- Support banana and chili leaves.
- Input size 224×224 RGB, pixel values normalized to 0–1. Resizing to a square distorts aspect ratio; accepted for v1.
- Keep datasets, model weights and test images outside Git (.gitignore covers *.pt, runs/, datasets/, test.jpg).

## Open Issues
- EXIF rotation of phone photos needs no code in `api.py`: Ultralytics applies it to PIL inputs (tested 2026-12-25, identical result for upright and EXIF-rotated copies). Recheck if ultralytics is changed.
- GitHub Pages cannot run the `/api` forwarding or FastAPI; deployment needs a separate backend host.
- `requirements.txt` still pins the CUDA (cu130) torch builds; installing it on the notebook would fetch the wrong build.
- `build_dataset.py` does not clear `datasets/plantvision` before rebuilding; stale folders remain if class names change (owner's follow-up: `shutil.rmtree`).
- Licenses of both Kaggle datasets not checked yet.
- AGENTS.md still has the old rule "never implement features"; it conflicts with CLAUDE.md (Claude may now write any file).
- `test.jpg` (386 KB) remains in Git history (commit 0c3f631); harmless, left as is.
- Style nits in `load_image.py`: two blank lines between functions (PEP 8), spaces after commas; consider renaming the file to `preprocess.py`.
- Test image background is white; dataset backgrounds may bias the model — not checked yet.
- `runs/` paths are nested (`runs/classify/runs/train-2`) because `train.py` sets `project="runs"`; harmless, could drop `project=` later.
- Test set is small (107 images; 10 per chili class): accuracy differences of 1–3 images are not meaningful.
