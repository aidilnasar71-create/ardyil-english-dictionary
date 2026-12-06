#!/usr/bin/env python3
"""Add an account-scoped browser smoke test for the ARDYIL 120.0 learning plan."""
from pathlib import Path
import sys

MARKER = "            if page_errors:"
TEST = r'''            # ARDYIL 120.0 browser smoke test: one session must persist and reward exactly once.
            activate_destination(page, "dashboard")
            card = page.locator("#ardyil120StudyPlanCard")
            if card.count() != 1 or not card.is_visible():
                raise AssertionError("The ARDYIL 120.0 Momentum card is missing from the learner dashboard.")
            before = page.evaluate("""() => {
                const accounts = JSON.parse(localStorage.getItem("ardyil_student_accounts_v1") || "{}");
                const student = accounts.qa_student || {};
                const saved = student.state || {};
                return {xp: Number(saved.xp) || 0, coins: Number(saved.coins) || 0};
            }""")
            page.locator("#ardyil120OpenProgram").click()
            page.locator("#ardyil120Start").click()
            page.locator("#ardyil120Continue").click()
            if "Introduce yourself" not in page.locator("#modalBody").inner_text():
                raise AssertionError("The first Momentum session did not open.")
            complete_button = page.locator("#ardyil120CompleteDay")
            if not complete_button.is_disabled():
                raise AssertionError("A Momentum session must not complete before its three tasks are checked.")
            for task_index in range(3):
                page.locator(f'[data-ardyil120-task="{task_index}"]').check()
            if complete_button.is_disabled():
                raise AssertionError("Completing all three Momentum tasks did not unlock the session reward.")
            complete_button.click()
            page.locator("#ardyil120Continue").wait_for(timeout=5000)
            overview_text = page.locator("#modalBody").inner_text()
            if "Hari 2" not in overview_text:
                raise AssertionError("Completing day one did not unlock the next sequential Momentum session.")
            if not page.locator('[data-ardyil120-day="2"]').is_enabled():
                raise AssertionError("Day two must unlock after day one is completed.")
            if page.locator('[data-ardyil120-day="3"]').is_enabled():
                raise AssertionError("Future Momentum sessions must remain locked until the previous session is completed.")
            stored_plan = page.evaluate("""() => {
                const accounts = JSON.parse(localStorage.getItem("ardyil_student_accounts_v1") || "{}");
                const saved = (accounts.qa_student || {}).state || {};
                return {
                    plan: saved.ardyil120Program || null,
                    xp: Number(saved.xp) || 0,
                    coins: Number(saved.coins) || 0
                };
            }""")
            plan = stored_plan.get("plan") or {}
            if plan.get("completedDays") != [1] or len(plan.get("completedLog", [])) != 1:
                raise AssertionError("Momentum progress was not saved to the active student account.")
            if stored_plan["xp"] != before["xp"] + 15 or stored_plan["coins"] != before["coins"] + 3:
                raise AssertionError("The first Momentum reward must add exactly 15 XP and three coins.")
            page.locator('[data-ardyil120-day="1"]').click()
            if page.locator('[data-ardyil120-task="0"]').is_enabled():
                raise AssertionError("A completed Momentum day must be read-only to prevent duplicate rewards.")
            if not page.locator("#ardyil120CompleteDay").is_disabled():
                raise AssertionError("A completed Momentum day must not award XP a second time.")
            page.locator("#modalClose").click()
            card_text = page.locator("#ardyil120StudyPlanCard").inner_text()
            if "1/30 SESI" not in card_text or "3% perjalanan selesai" not in card_text:
                raise AssertionError("The dashboard Momentum card did not refresh its persisted progress.")
            passed.append(
                "ARDYIL 120.0 Momentum: dashboard launch, 30-day sequential plan, three-step checklist, "
                "per-account save, locked future sessions, and one-time XP/coin reward"
            )

'''
def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: patch-120-ui-test.py <test-ardyil-ui.py>")
    path = Path(sys.argv[1])
    source = path.read_text(encoding="utf-8")
    if "ARDYIL 120.0 browser smoke test" not in source:
        if MARKER not in source:
            raise SystemExit("Browser test final assertion marker was not found.")
        source = source.replace(MARKER, TEST + MARKER, 1)
        path.write_text(source, encoding="utf-8")
    print("ARDYIL 120.0 browser smoke test is present.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
