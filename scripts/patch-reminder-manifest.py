#!/usr/bin/env python3
"""Add the opt-in daily reminder permission and Android receivers to the APK manifest."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

ANDROID = "http://schemas.android.com/apk/res/android"
ET.register_namespace("android", ANDROID)
A = f"{{{ANDROID}}}"

path = Path(sys.argv[1])
if not path.is_file():
    raise SystemExit(f"Android manifest not found: {path}")
tree = ET.parse(path)
root = tree.getroot()

permissions = {
    node.attrib.get(A + "name")
    for node in root.findall("uses-permission")
}
for permission in (
    "android.permission.POST_NOTIFICATIONS",
    "android.permission.RECEIVE_BOOT_COMPLETED",
):
    if permission not in permissions:
        ET.SubElement(root, "uses-permission", {A + "name": permission})

application = root.find("application")
if application is None:
    raise SystemExit("Android manifest has no application element.")

def receiver(name: str, action: str | None = None) -> None:
    element = next(
        (node for node in application.findall("receiver")
         if node.attrib.get(A + "name") == name),
        None,
    )
    if element is None:
        element = ET.SubElement(application, "receiver")
    element.set(A + "name", name)
    element.set(A + "enabled", "true")
    element.set(A + "exported", "false")
    if action:
        filters = [
            item for item in element.findall("intent-filter")
            if any(a.attrib.get(A + "name") == action for a in item.findall("action"))
        ]
        if not filters:
            intent_filter = ET.SubElement(element, "intent-filter")
            ET.SubElement(intent_filter, "action", {A + "name": action})

receiver(".MainActivity$ArdyilReminderReceiver")
receiver(".MainActivity$ArdyilReminderBootReceiver", "android.intent.action.BOOT_COMPLETED")

tree.write(path, encoding="utf-8", xml_declaration=True)
print("ARDYIL reminder manifest OK: notification permission, daily receiver, and reboot restore receiver.")
