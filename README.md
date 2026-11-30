# Autumn Corgi

An AI-generated portrait of a smiling corgi puppy in a mustard knitted sweater, surrounded by autumn leaves. The picture stands alone with one clear dog subject and no caption.

[![Cutest Dog Picture Showdown](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d.svg)](https://make.fun/competitions/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![Entry rank](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/cryoras/makefun-cutest-dog/rank.svg)](https://make.fun/competitions/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![Entry reward](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/cryoras/makefun-cutest-dog/reward.svg)](https://make.fun/competitions/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)

Run with Python 3.9 or newer; only the standard library is needed:

```sh
python3 main.py
```

The program copies `assets/cute-dog.png` to `/output/entry.png`, creating `/output` if needed. It needs permission to write there. The asset is resolved relative to `main.py`, so the command also works from another working directory when given the script's path.

Before reporting success it checks the PNG signature, IHDR dimensions, file size, chunk checksums and closing chunk, then confirms the output SHA-256 matches the bundled asset. A failed check exits with an error.

The unchanged image is **832 × 832 pixels**, **966,810 bytes**, with SHA-256:

```text
81a7dc6b17cc245142d0d777568999b0e07bf2880a1b89787fc67dbb974f3486
```

Built for the [Cutest Dog Picture Showdown on make.fun](https://make.fun/competitions/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d). Licensed under MIT; see `LICENSE`.
