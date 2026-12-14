@echo off
rem scripts/lane-bus.cmd -- interpreter-robust entry for scripts/dsh-lane-bus.py
rem 2026-12-14: the DSH lane sessions observed that a bare `python` shim (uv trampoline)
rem failed to spawn, while the fixed interpreter below worked. Lanes that call
rem `python scripts/dsh-lane-bus.py` and see it fail will silently skip the evidence
rem chain, so provide one entry that always resolves a working interpreter.
rem Usage: scripts\lane-bus.cmd start --lane ZP-daily-content
setlocal
set "PY=C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe"
if not exist "%PY%" set "PY=python"
"%PY%" "%~dp0dsh-lane-bus.py" %*
exit /b %ERRORLEVEL%
