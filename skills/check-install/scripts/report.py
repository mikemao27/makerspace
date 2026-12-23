"""Print where this skill is running, to prove that bundled scripts work."""

import platform
import sys
from pathlib import Path

skill_dir = Path(__file__).resolve().parent.parent

print(f"Skill folder: {skill_dir}")
print(f"Python: {sys.version.split()[0]}")
print(f"System: {platform.system()} {platform.machine()}")
