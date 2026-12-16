# Chronostic Astrarium 3 — Counterpoint Edition
## User manual · 3.0.0 final

Where in a twelve-site array did activity move? The included exercise changes a known input so you can check your interpretation before trying a recording of your own.

### 1 · Set up once

Extract the entire [release ZIP](https://github.com/hugstr33s-art/chronostic-astrarium-v3/releases/download/v3.0.0-final/Astrarium-3-Counterpoint-Final.zip) into a writable folder. Open a terminal there. Use a fresh virtual environment for the two scientific libraries. No GPU, account, server or other edition is needed. You can run offline once the libraries are installed.

**Windows x64 · CPython 3.12 · Command Prompt**

```bat
py -3.12 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
```

In PowerShell, use `.\.venv\Scripts\Activate.ps1` in place of the activation line. If activation is unavailable, use `.\.venv\Scripts\python.exe` in place of `python` throughout.

**Linux x86-64 · CPython 3.11 · tested on Debian 12**

```sh
python3.11 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
```

If your environment already has the pinned versions in `requirements.txt`, use that interpreter directly. The runtime needs a temporary directory that permits native library loading.

### 2 · Run a controlled comparison

```sh
python run.py verify
python run.py smoke
python run.py sample example.npz
python run.py live --input example.npz --out results
```

`verify` checks the selected runtime against the embedded SHA-256 digest. `smoke` exercises the instrument. `sample` writes two Home windows and two live ones. `live` reads those windows in order. The sample and output names must be unused. A successful run writes `complete.json` after the numbered windows.

### 3 · Read the example

**Locate the moving peak.** Each window contains twelve sites, V01 through V12. Each site contains the same seven seats. The example adds a rising-frequency wave at V01, `+X`, channel 0.

Open `outer_shell.seat_activity.values`. The rows follow site order and each row follows seat order. On Windows the maximum moved from V04, `-X` at 1.945 to V01, `+X` at 7.057. Follow the corresponding site in `vertices` and compare `outer_shell.relationships_vs_home` with `outer_shell.relationships_vs_prev`. The second comparison needs a preceding live frame. A large response can occur away from the changed input.

As a control, relocate the change to one other site and record both the site and seat where the maximum occurs.

### 4 · Substitute a recording

Each window is a consecutive block of samples. Choose a representative reference period as Home. Keep the sampling interval, units, channel order and block length constant. Keep evaluation windows out of Home. Use the seat order **Core, +X, -X, +Y, -Y, +Z, -Z**. Sites run from V01 to V12. 

The two arrays are named `home` and `live`. Each has shape `(windows, 12, 7, samples, channels)`. The number of windows can differ. Start with at least two Home and two live windows, 128 or more samples per window and at least two channels. Use finite real numbers. Investigate missing samples and constant channels before running. Preserve a copy of the original recording.

Use this Python example to inspect the input and substitute your own arrays. Save it as `prepare.py` alongside the sample.

```python
import numpy as np

with np.load("example.npz", allow_pickle=False) as src:
    home = src["home"].copy()
    live = src["live"].copy()

# Substitute your own arrays here, preserving axis order.
print("Home", home.shape, "Live", live.shape)
assert home.shape[1:] == live.shape[1:]
assert np.isfinite(home).all() and np.isfinite(live).all()
with open("trial.npz", "xb") as out:
    np.savez(out, home=home, live=live)
```

```sh
python prepare.py
python run.py live --input trial.npz --out trial-results
```

Keep the input and the exact command. Compare one known alteration with a repeat of the same recording. A peak locates the strongest response. It cannot establish the physical cause. Preserve exact zeros, ties and unavailable values separately. A zero is a measured result. A null indicates an unavailable reading. Some summary fields use the instrument’s original display precision. Keep all available numerical outputs for analysis.

### 5 · Make a one-file application

```sh
python -B build.py
```

This packages the compiled runtime for the current platform. The output is `Astrarium-3-Counterpoint-windows.pyz` or `Astrarium-3-Counterpoint-linux.pyz`. Copy just that file to a matching Python environment with the same libraries. Run `python Astrarium-3-Counterpoint-linux.pyz smoke` on Linux or `python Astrarium-3-Counterpoint-windows.pyz smoke` on Windows. All the other commands work with that filename in place of `run.py`. This is a packaging step. It does not recompile the math from source.

### Troubleshooting and reporting

| Symptom | What to check |
|---|---|
| Python or architecture rejected | Run `python -c "import platform,sys; print(sys.version,platform.machine())"`. Check the interpreter against step 1. |
| Runtime missing or digest mismatch | Extract the complete ZIP again. Keep `runtime` beside `run.py`. For a full file inventory see `SHA256.txt`. |
| Import or library error | Check `python -m pip show numpy scipy` and run the pinned installation with the same interpreter. |
| Incomplete results | Preserve the failed folder. Retry with a fresh output name, the same Home and the entire preceding stream. |
| Unexpected change | Inspect raw units and alignment, compare neighbors and reverse the controlled change. Record both confirming and conflicting readings. |

When reporting a problem, give the edition, Python and library versions, command, window and a small synthetic reproduction. Keep private recordings and identifiers out of public issue reports. The instrument supports exploratory research. Validate conclusions against independent measurements.

[Release overview](README.md) · [Citation](CITATION.cff) · [Notices](NOTICE.txt)
