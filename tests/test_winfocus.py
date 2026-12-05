import pytest
import desktop.winfocus as mod

CASES = [
    ("wfs_system_focus", (1,)),
    ("wfs_window_identity", (1,)),
    ("wfs_dock_persist", (1,)),
    ("wfs_blur_pause", (1,)),
    ("wfs_switch_order", (1,)),
    ("wfs_focus_event", (1,)),
    ("load_winfocus", (1,)),
    ("build_winfocus", (1,)),
    ("render_winfocus", (1,)),
    ("validate_winfocus", (1,)),
    ("metrics_winfocus", (1,)),
    ("audit_winfocus", (1,)),
    ("fallback_winfocus", (1,)),
    ("determinism_winfocus", (1,)),
    ("replay_winfocus", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
