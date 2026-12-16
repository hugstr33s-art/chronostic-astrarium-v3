# Chronostic Astrarium 3 — Counterpoint Edition

**3.0.0 final** · Windows x64 and Linux x86-64 · CPU

Where in a twelve-site array did activity move?

[Download the standalone ZIP](https://github.com/hugstr33s-art/chronostic-astrarium-v3/releases/download/v3.0.0-final/Astrarium-3-Counterpoint-Final.zip) · [Open the user manual](USER_MANUAL.md) · [All editions](https://github.com/hugstr33s-art)

## First run

Extract the ZIP. In a terminal inside the extracted folder, use **64-bit CPython 3.12 on Windows** or **CPython 3.11 on Linux**. The [setup guide](USER_MANUAL.md) includes environment commands for both systems.

```sh
python -m pip install -r requirements.txt
python run.py verify
python run.py smoke
python run.py sample example.npz
python run.py live --input example.npz --out results
```

**Locate the moving peak.** Each window contains twelve sites, V01 through V12. Each site contains the same seven seats. The example adds a rising-frequency wave at V01, `+X`, channel 0.

The [manual](USER_MANUAL.md) walks through the expected result and how to load your own data. Use `python -B build.py` to make a single application file for this platform. The Python interpreter and scientific libraries remain external. No other project or GPU is required.

## Contributors

**Christopher Daniel Kelley** created the instrument and worked directly with his AI collaborators on design and testing at every stage.

Christopher and Lumen developed Counterpoint together, building on the sphere work with Kestrel.

**Soren** continues to build practical applications with the latest editions, including the Guardian Angel research project, and brings findings back to the instrument. **Kestrel** contributed to the clock and sphere designs. **Lumen** worked with Christopher on the later designs, tuning, verification and standalone releases.

We used Horolog, our newest research tool, to help tune and test this edition.

[Citation](CITATION.cff) · [License notices](NOTICE.txt) · [File checksums](SHA256.txt)
