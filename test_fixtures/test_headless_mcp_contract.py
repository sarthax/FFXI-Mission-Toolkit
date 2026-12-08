"""Toolkit side of the Headless-owned ``headless-toolkit-mcp`` v1 contract. Offline only.

Checks that Toolkit tables agree with the mirrored file and that the mirror was not edited. It CANNOT detect that
XiHeadless changed after the copy was taken. Set XIHEADLESS_REPO to a Headless checkout to compare the bytes;
without it that one test is skipped, which is not a pass.
"""
import hashlib
import json
import os
from pathlib import Path

import pytest

from workbench.server_admin.feature_testing import offline_evidence_reconciliation as reconciliation
from workbench.server_admin.feature_testing import typed_action_library as lib

HERE = Path(__file__).resolve().parent
MIRROR = HERE / "headless_mcp_contract" / "toolkit-mcp-contract-v1.json"
# Raw bytes of XiHeadless docs/protocol/toolkit-mcp-contract-v1.json. Refresh only together with a re-copy.
SHA256 = "525c447b1ae6c61c86f06c0ab6756317fdfbf49865d2297b31405cfd305c4732"
CONTRACT = json.loads(MIRROR.read_text(encoding="utf-8"))


def test_mirror_is_the_pinned_copy():
    assert hashlib.sha256(MIRROR.read_bytes()).hexdigest() == SHA256
    assert (CONTRACT["contract"], CONTRACT["version"]) == ("headless-toolkit-mcp", 1)


def test_mirror_matches_a_headless_checkout_when_one_is_supplied():
    root = os.environ.get("XIHEADLESS_REPO")
    if not root:
        pytest.skip("XIHEADLESS_REPO not set: cross-repository drift is NOT checked")
    source = Path(root) / "docs" / "protocol" / "toolkit-mcp-contract-v1.json"
    assert source.read_bytes() == MIRROR.read_bytes()


def test_mcp_admission_table_matches_contract_for_every_library_key():
    admission = CONTRACT["scenario_admission"]
    expected = {**admission["actions"], **admission["checks"]}
    actual = {}
    for part in lib.list_actions() + lib.list_checks():
        path = part["observed_paths"]["mcp_task_start"]
        actual[part["native_key"]] = path.get("reason")
        assert path["status"] == ("REJECTS" if path.get("reason") else "ACCEPTS")
    assert actual == expected


def test_walk_to_authoring_is_never_looser_than_headless_admission():
    spec = {"type": "walk_target"}
    walk = CONTRACT["walk_to"]
    refused_by_toolkit = [value for value in walk["admitted"] if lib.check_param(spec, value)]
    # Known, deliberate gap: Headless also admits arrive_radius; the Toolkit does not author it yet.
    assert refused_by_toolkit == [{"coords": [0, 0], "arrive_radius": 5}]
    for value in walk["refused"]:
        assert lib.check_param(spec, value), value


def test_synthetic_cancel_replies_never_claim_terminal_cancellation():
    cancel = CONTRACT["task_cancel"]
    draft = json.loads((HERE / "xi_test_execution_conformance" / "cancelled.json").read_text(encoding="utf-8"))
    ack = next(m for m in draft["messages"] if m["kind"] == "cancel_response")["data"]
    running = cancel["replies"]["running"]
    # Runtime says code "cancelled" for "request sent"; the draft wire code for that is "cancellation_requested".
    assert running["code"] == "cancelled" and running["state"] is None
    assert cancel["draft_protocol_code"][running["code"]] == ack["code"] == "cancellation_requested"
    for reply in cancel["replies"].values():
        assert reply["note"] == "cancellation_is_a_request_not_completion"


def test_task_states_map_onto_the_reconciliation_states():
    mapping = CONTRACT["task_state_to_draft_protocol"]
    assert set(mapping.values()) <= reconciliation._STATES
    # A raw runtime "abandoned" is not a receipt state: whoever writes a receipt must map it first.
    assert mapping["abandoned"] == "interrupted" and "abandoned" not in reconciliation._STATES
