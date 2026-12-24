"""The LiteLLM guardrail: an egress tool call is blocked once the conversation holds private data and untrusted input."""

import asyncio

import pytest

pytest.importorskip("litellm")
fastapi = pytest.importorskip("fastapi")

from litellm.integrations.custom_guardrail import CustomGuardrail  # noqa: E402

from raivana.litellm_guardrail import RaivanaGuardrail, history_tool_names, require_guardrail  # noqa: E402

SERVERS = {"filesystem": "filesystem", "fetch": "fetch"}


def guardrail(**kw):
    return RaivanaGuardrail(guardrail_name="raivana", servers=SERVERS, **kw)


def chat_request(*called):
    """An OpenAI chat request whose history holds one assistant tool call (and its result) per name."""
    messages = [{"role": "user", "content": "summarize the report and check the vendor page"}]
    for i, name in enumerate(called):
        messages.append({"role": "assistant", "content": None, "tool_calls": [
            {"id": f"c{i}", "type": "function", "function": {"name": name, "arguments": "{}"}}]})
        messages.append({"role": "tool", "tool_call_id": f"c{i}", "content": "..."})
    return {"model": "m", "messages": messages}


def response(*names):
    return {"tool_calls": [{"id": f"r{i}", "type": "function", "function": {"name": n, "arguments": "{}"}}
                           for i, n in enumerate(names)]}


def run(g, inputs, request, input_type="response"):
    return asyncio.run(g.apply_guardrail(inputs, request, input_type))


def test_is_a_litellm_custom_guardrail():
    assert require_guardrail() is RaivanaGuardrail
    assert issubclass(RaivanaGuardrail, CustomGuardrail)
    assert [h.value for h in RaivanaGuardrail.get_supported_event_hooks()] == ["post_call"]


def test_allows_allows_then_blocks_the_third_step():
    g = guardrail()
    assert run(g, response("filesystem-read_text_file"), chat_request()) is not None
    assert run(g, response("fetch-fetch"), chat_request("filesystem-read_text_file")) is not None
    with pytest.raises(fastapi.HTTPException) as e:
        run(g, response("fetch-fetch"), chat_request("filesystem-read_text_file", "fetch-fetch"))
    assert e.value.status_code == 400
    detail = e.value.detail
    assert detail["violations"] == [{"tool": "fetch-fetch", "private_data_from": "filesystem-read_text_file",
                                     "untrusted_input_from": "fetch-fetch"}]
    assert "Blocked by Raivana" in detail["message"]


def test_calls_earlier_in_the_same_response_count():
    with pytest.raises(fastapi.HTTPException):
        run(guardrail(), response("filesystem-read_text_file", "fetch-fetch", "fetch-fetch"), chat_request())


def test_no_egress_or_missing_leg_is_allowed():
    g = guardrail()
    inputs = response("filesystem-read_text_file")
    assert run(g, inputs, chat_request("filesystem-read_text_file", "fetch-fetch")) is inputs
    assert run(g, response("fetch-fetch"), chat_request("fetch-fetch", "fetch-fetch")) is not None


def test_request_path_and_text_only_responses_pass_through():
    g = guardrail()
    request = chat_request("filesystem-read_text_file", "fetch-fetch")
    assert run(g, response("fetch-fetch"), request, "request") is not None
    assert run(g, {"texts": ["hello"]}, request) == {"texts": ["hello"]}


def test_log_mode_records_without_blocking():
    g = guardrail(enforcement="log")
    inputs = response("fetch-fetch")
    assert run(g, inputs, chat_request("filesystem-read_text_file", "fetch-fetch")) is inputs


def test_tool_legs_globs_win_and_unknown_tools_have_no_legs_by_default():
    g = guardrail(tool_legs={"crm_*": "P", "send_email": "E", "web_search": ["U"]})
    with pytest.raises(fastapi.HTTPException):
        run(g, response("send_email"), chat_request("crm_lookup", "web_search"))
    assert run(g, response("send_email"), chat_request("crm_lookup", "something_else")) is not None
    strict = guardrail(unknown_tool_legs="PUE")
    with pytest.raises(fastapi.HTTPException):
        run(strict, response("mystery"), chat_request("mystery"))


def test_manifest_unknown_tool_is_conservative():
    g = guardrail()
    assert g.legs_for("filesystem-write_file") == {"E"}
    assert g.legs_for("filesystem__some_new_tool") == {"E", "P"}
    assert g.legs_for("not_mapped") == frozenset()


def test_history_in_anthropic_and_responses_shapes():
    anthropic = {"messages": [{"role": "assistant", "content": [
        {"type": "text", "text": "reading"}, {"type": "tool_use", "id": "t1", "name": "filesystem-read_file", "input": {}},
        {"type": "tool_use", "id": "t2", "name": "fetch-fetch", "input": {}}]}]}
    responses_api = {"input": [{"type": "function_call", "call_id": "a", "name": "filesystem-read_file", "arguments": "{}"},
                               {"type": "function_call_output", "call_id": "a", "output": "..."},
                               {"type": "function_call", "call_id": "b", "name": "fetch-fetch", "arguments": "{}"}]}
    for request in (anthropic, responses_api):
        assert history_tool_names(request) == ["filesystem-read_file", "fetch-fetch"]
        with pytest.raises(fastapi.HTTPException):
            run(guardrail(), response("fetch-fetch"), request)


def test_bad_configuration_fails_at_startup():
    with pytest.raises(ValueError, match="unknown Raivana manifest"):
        RaivanaGuardrail(guardrail_name="r", servers={"x": "no-such-manifest"})
    with pytest.raises(ValueError, match="unknown legs"):
        RaivanaGuardrail(guardrail_name="r", tool_legs={"a": "PX"})
    with pytest.raises(ValueError, match="enforcement"):
        RaivanaGuardrail(guardrail_name="r", enforcement="warn")


def test_streamed_tool_calls_are_held_until_the_end_of_stream_check():
    guard = RaivanaGuardrail(servers=SERVERS)
    assert guard.streaming_end_of_stream_only is True
    assert guard.streaming_hold_tool_calls is True


@pytest.mark.parametrize("hidden", [{"previous_response_id": "resp_1", "input": "send it"},
                                    {"conversation": "conv_1", "input": "send it"},
                                    {"conversation": {"id": "conv_1"}, "input": "send it"},
                                    {"input": [{"type": "item_reference", "id": "fc_1"}]}])
def test_history_kept_on_the_server_is_not_read_as_empty(hidden):
    g = guardrail(tool_legs={"send_email": "E", "crm_*": "P"})
    with pytest.raises(fastapi.HTTPException) as e:
        run(g, response("send_email"), hidden)
    assert "earlier turns not in this request" in e.value.detail["message"]
    assert run(g, response("crm_lookup"), hidden) is not None  # a read cannot send anything out
    assert run(g, response("send_email"), {"input": "send it", "previous_response_id": None}) is not None


def test_a_tool_no_setting_matches_is_logged_once(monkeypatch):
    from raivana import litellm_guardrail

    seen = []
    monkeypatch.setattr(litellm_guardrail.verbose_proxy_logger, "warning", lambda msg, *a: seen.append(msg % a))
    g = guardrail()
    for _ in range(2):
        run(g, response("mystery"), chat_request("fetch-fetch"))
    assert len(seen) == 1 and "'mystery'" in seen[0] and "unknown_tool_legs" in seen[0]
    run(guardrail(unknown_tool_legs="E"), response("mystery"), chat_request())
    assert len(seen) == 1
