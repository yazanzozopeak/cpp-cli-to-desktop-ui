"""Structured argv adapter for an explicitly trusted local executable."""
from __future__ import annotations
import subprocess
from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class Result:
    code: int
    stdout: str
    stderr: str

def run_tool(executable: Path, text: str, repeat: str, *, timeout: float=5.0) -> Result:
    if not text or len(text.encode('utf-8')) > 4096 or '\x00' in text:
        return Result(2, '', 'Text must be 1–4096 UTF-8 bytes without NUL.')
    if repeat not in {'1','2','3','4','5'}:
        return Result(2, '', 'Repeat must be an integer from 1 to 5.')
    try:
        cmd = [str(executable.resolve(strict=True)), '--text', text, '--repeat', repeat]
        p = subprocess.run(cmd, shell=False, capture_output=True, encoding='utf-8', errors='replace', timeout=timeout, check=False)
        return Result(p.returncode,p.stdout,p.stderr)
    except subprocess.TimeoutExpired:
        return Result(124,'','Tool timed out.')
    except OSError:
        return Result(127,'','Tool executable unavailable.')

