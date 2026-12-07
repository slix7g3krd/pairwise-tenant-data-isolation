import pytest
import fullstack.tenant as mod

CASES = [
    ("tnt_tenant_filter", (1,)),
    ("tnt_composite_key", (1,)),
    ("tnt_export_scope", (1,)),
    ("tnt_session_revoke", (1,)),
    ("tnt_config_refresh", (1,)),
    ("tnt_default_deny", (1,)),
    ("load_tenant", (1,)),
    ("build_tenant", (1,)),
    ("render_tenant", (1,)),
    ("validate_tenant", (1,)),
    ("metrics_tenant", (1,)),
    ("audit_tenant", (1,)),
    ("fallback_tenant", (1,)),
    ("determinism_tenant", (1,)),
    ("replay_tenant", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
