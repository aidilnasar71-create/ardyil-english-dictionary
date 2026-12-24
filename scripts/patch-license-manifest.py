#!/usr/bin/env python3
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

if len(sys.argv) != 2:
    raise SystemExit("Usage: patch-license-manifest.py <AndroidManifest.xml>")

path = Path(sys.argv[1])
if not path.is_file():
    raise SystemExit("AndroidManifest.xml not found: " + str(path))

android = "{http://schemas.android.com/apk/res/android}"
ET.register_namespace("android", "http://schemas.android.com/apk/res/android")
tree = ET.parse(path)
root = tree.getroot()

permissions = {node.attrib.get(android + "name") for node in root.findall("uses-permission")}
if "android.permission.INTERNET" not in permissions:
    node = ET.Element("uses-permission")
    node.set(android + "name", "android.permission.INTERNET")
    root.insert(0, node)

application = root.find("application")
if application is None:
    raise SystemExit("AndroidManifest.xml has no application element.")
application.set(android + "allowBackup", "false")

tree.write(path, encoding="utf-8", xml_declaration=True)

verified = ET.parse(path).getroot()
verified_permissions = {node.attrib.get(android + "name") for node in verified.findall("uses-permission")}
verified_application = verified.find("application")
if "android.permission.INTERNET" not in verified_permissions:
    raise SystemExit("INTERNET permission was not written.")
if verified_application is None or verified_application.attrib.get(android + "allowBackup") != "false":
    raise SystemExit("Backup protection was not written.")

print("Verified INTERNET permission and disabled app backup for single-use app licensing.")
