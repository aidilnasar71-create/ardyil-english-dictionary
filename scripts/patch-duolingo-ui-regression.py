#!/usr/bin/env python3
"""Update ARDYIL's browser regression checks for the new five-tab navigation."""
from pathlib import Path
import sys

OLD = '''                if page.locator(".bottomnav").count() != 0:
                    raise AssertionError("The bottom navigation must be removed from the screen.")
'''
NEW = '''                bottom_nav = page.locator("#ardyilBottomNav")
                if bottom_nav.count() != 1 or not bottom_nav.is_visible():
                    raise AssertionError(f"The five-tab bottom navigation must be visible at {width}x{height}.")
                tabs = bottom_nav.locator(".navbtn")
                if tabs.count() != 5:
                    raise AssertionError("The primary navigation must contain exactly five tabs.")
                for tab_index in range(tabs.count()):
                    tab_box = tabs.nth(tab_index).bounding_box()
                    if not tab_box or tab_box["width"] < 42 or tab_box["height"] < 48:
                        raise AssertionError(f"Bottom navigation tab {tab_index + 1} has an insufficient touch target.")
'''
INTERACTION_MARKER = '            # Secondary destinations must remain reachable from the drawer.'
INTERACTION = '''            # The five main destinations must navigate to their corresponding ARDYIL pages.
            for destination in ("map", "belajar", "leaderboard", "jelajah", "profil"):
                tab = page.locator(f'#ardyilBottomNav .navbtn[data-page="{destination}"]')
                tab.click()
                page.wait_for_function(
                    "(name) => document.getElementById('page-' + name).classList.contains('active')",
                    arg=destination,
                )
                if "active" not in (tab.get_attribute("class") or ""):
                    raise AssertionError(f"Bottom navigation did not mark {destination} as active.")
            if page.locator("#ardyilLeaderboardWeek").count() != 1 or page.locator("#ardyilLeaderboardList").count() != 1:
                raise AssertionError("The weekly leaderboard is missing its period or ranking list.")
            passed.append("five-tab navigation, five destination routes, and weekly local leaderboard render")

''' + INTERACTION_MARKER

def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: patch-duolingo-ui-regression.py <test-ardyil-ui.py>")
    path = Path(sys.argv[1])
    source = path.read_text(encoding="utf-8")
    if "The five-tab bottom navigation must be visible" not in source:
        if OLD not in source:
            raise SystemExit("Old navigation assertion was not found in the browser test.")
        source = source.replace(OLD, NEW, 1)
    if "five-tab navigation, five destination routes" not in source:
        if INTERACTION_MARKER not in source:
            raise SystemExit("Drawer regression insertion point was not found.")
        source = source.replace(INTERACTION_MARKER, INTERACTION, 1)

    helper_old = '''    page.locator("#menuToggle").click()
    page.locator("#navDrawerBackdrop.open").wait_for()
    destination = page.locator(f'.drawer-link[data-page="{name}"]')'''
    helper_new = '''    page.locator("#menuToggle").click()
    page.locator("#navDrawerBackdrop.open").wait_for()
    search_input = page.locator("#drawerSearchInput")
    if search_input.input_value():
        page.locator("#drawerSearchClear").click()
    destination = page.locator(f'.drawer-link[data-page="{name}"]')'''
    if "search_input = page.locator(\"#drawerSearchInput\")" not in source:
        if helper_old not in source:
            raise SystemExit("Destination helper insertion point was not found.")
        source = source.replace(helper_old, helper_new, 1)

    quick_access_old = '''            quick_access = page.locator("#ardyilQuickAccess [data-go]")
            if quick_access.count() != 7:
                raise AssertionError("Global quick navigation must expose seven direct destinations.")
            page.locator('#ardyilQuickAccess [data-go="studio"]').click()
            page.wait_for_function("document.getElementById('page-studio').classList.contains('active')")
            page.locator('#ardyilQuickAccess [data-go="game"]').click()
            page.wait_for_function("document.getElementById('page-game').classList.contains('active')")
            if page.locator('#ardyilQuickAccess [data-go="game"]').get_attribute("aria-current") != "page":
                raise AssertionError("Quick navigation did not reflect the active destination.")
'''
    quick_access_new = '''            if page.locator("#ardyilQuickAccess").is_visible():
                raise AssertionError("The legacy seven-item quick strip must stay hidden under five-tab navigation.")
            activate_destination(page, "studio")
            activate_destination(page, "game")
'''
    if "The legacy seven-item quick strip must stay hidden" not in source:
        if quick_access_old not in source:
            raise SystemExit("Legacy quick-navigation regression block was not found.")
        source = source.replace(quick_access_old, quick_access_new, 1)

    path.write_text(source, encoding="utf-8")
    print("ARDYIL browser regression test adapted for five-tab navigation and leaderboard.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
