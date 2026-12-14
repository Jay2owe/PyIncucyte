# Start without an instrument

In the source folder, run the following in PowerShell.

```powershell
python demo/run_demo.py
```

 A simulated device supplies a tiny acquisition to the real public client; the demo exports and verifies every pixel. Run the following to inspect it in the real viewer. The simulated transport is explicit; real device credentials, settings and outputs are not used.

```powershell
python demo/run_demo.py --show
```
