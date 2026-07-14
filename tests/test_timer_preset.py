"""Regression test for the dashboard timer Duration presets.

Bug: the Duration pills ("2 min" / "120 min") set local hours/minutes/seconds
and passed them as `value=` to the number_input widgets. Once those widget keys
exist in session_state, Streamlit ignores `value=`, so selecting a preset never
populated the inputs and the timer started with 0. Fixed by writing the input_*
session_state from the pill's on_change callback.

Run: python tests/test_timer_preset.py   (needs streamlit; no pytest required)
"""
import os
from streamlit.testing.v1 import AppTest

APP = os.path.join(os.path.dirname(__file__), "..", "pages", "dashboard.py")


def _inputs(at):
    return (at.number_input(key="input_hours").value,
            at.number_input(key="input_minutes").value,
            at.number_input(key="input_seconds").value)


def _start(at):
    next(b for b in at.button if b.label == "Start").click().run()


def test_preset_populates_inputs_and_timer():
    at = AppTest.from_file(APP, default_timeout=30).run()
    at.pills[0].set_value("120 min").run()
    assert _inputs(at) == (2, 0, 0), _inputs(at)
    _start(at)
    assert at.session_state["remaining"] == 7200, at.session_state["remaining"]
    assert at.session_state["timer_running"] is True


def test_manual_entry_still_works():
    at = AppTest.from_file(APP, default_timeout=30).run()
    at.number_input(key="input_minutes").set_value(5).run()
    _start(at)
    assert at.session_state["remaining"] == 300, at.session_state["remaining"]


if __name__ == "__main__":
    test_preset_populates_inputs_and_timer()
    test_manual_entry_still_works()
    print("OK: timer Duration presets populate inputs and start the timer")
