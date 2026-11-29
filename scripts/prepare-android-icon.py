#!/usr/bin/env python3
from pathlib import Path
import re, sys
manifest = Path(sys.argv[1])
text = manifest.read_text(encoding="utf-8")
match = re.search(r"<application\b[^>]*>", text, flags=re.S)
if not match:
    raise SystemExit("AndroidManifest.xml has no application element")
tag = match.group(0)
for attr in ("icon", "roundIcon", "label"):
    tag = re.sub(r"\s+android:" + attr + r'="[^"]*"', "", tag)
tag = tag[:-1] + ' android:icon="@mipmap/ic_launcher" android:roundIcon="@mipmap/ic_launcher" android:label="ARDYIL Ultimate Learning 50 Offline">'
text = text[:match.start()] + tag + text[match.end():]
manifest.write_text(text, encoding="utf-8")
print("Launcher icon and ARDYIL 50 Offline app label configured.")
