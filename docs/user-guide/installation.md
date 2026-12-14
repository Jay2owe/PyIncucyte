# Installation

In a terminal, install PyIncucyte into the environment you use for Python.

```powershell
python -m pip install --upgrade PyIncucyte
python -m pip check
python -m pip show PyIncucyte
```

Restart an open notebook after upgrading. [Try the offline preview](practice.md) before configuring an instrument.

## Troubleshooting

- **Cannot import the package**. Check that the interpreter selected by your notebook uses the installation displayed by the last command.
- **Preview works but the download fails**. Confirm your configured source and access, then [review the plan](python.md) before retrying.
- **Missing files**. Check cancellation, errors and each file's completeness in the [result object](results.md).
