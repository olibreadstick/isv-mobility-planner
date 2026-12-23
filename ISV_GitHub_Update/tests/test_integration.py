"""Offline regressions for the service, interpreter and verifier."""
import json
from dataclasses import replace
from http.client import HTTPConnection
from pathlib import Path
from threading import Thread
from http.server import ThreadingHTTPServer

import pytest

from hmplan.casestudy import run1
from hmplan.io import instance_from_dict, instance_to_dict
from hmplan.llm.pipeline import interpret, llm_only_pipeline
from hmplan.memory import context_digest
from hmplan.mission import Mission, Stop
from hmplan.runner import tm_for
from hmplan.verify import verify
from service.server import Handler


@pytest.fixture(scope="module")
def api():
    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        def call(path, body=None, expected=200):
            conn = HTTPConnection(*server.server_address, timeout=45)
            try:
                conn.request("GET" if body is None else "POST", path,
                             None if body is None else json.dumps(body))
                resp = conn.getresponse()
                result = json.loads(resp.read(), parse_constant=pytest.fail)
                assert resp.status == expected, result
                return result
            finally:
                conn.close()
        try:
            yield call
        finally:
            server.shutdown()
            thread.join()


@pytest.fixture
def request_data():
    return json.loads((Path(__file__).parents[1] / "examples/montreal_run2_request.json").read_text())


def test_service(api, request_data):
    assert api("/health") == {"status": "ok"}
    api("/plan", {}, 400)
    api("/unknown", {}, 404)
    floored = api("/floor", request_data)
    assert floored["instance"]["leg_overrides"] == request_data["instance"]["leg_overrides"]
    result = api("/plan", floored)
    assert result["verified"] and not result["timed_out"]
    mission = result["mission"]
    assert mission["starts"]["p1_dentist"] == 1035
    checked = api("/verify", dict(floored, mission=mission))
    assert checked["verified"] and checked["report"]["phi"] == result["report"]["phi"]
    mission["stops"][1]["loc"] = "unknown"
    bad = api("/verify", dict(floored, mission=mission))
    assert not bad["verified"] and bad["report"]["actual"][1] == [None, None]


def test_context_and_json():
    inst = replace(run1(), dwell=3, day_end_hard=1500)
    assert instance_to_dict(instance_from_dict(instance_to_dict(inst))) == instance_to_dict(inst)
    for change in (dict(dwell=2), dict(activities=[replace(inst.activities[0], grace=9), *inst.activities[1:]]),
                   dict(persons=[replace(inst.persons[0], can_drive=False), *inst.persons[1:]]),
                   dict(locations={**inst.locations, inst.home:replace(inst.locations[inst.home], lat=49)})):
        assert context_digest(inst) != context_digest(replace(inst, **change))


class Fake:
    model = "fixture"

    def __init__(self, data):
        self.data = data

    def complete_json(self, prompt):
        return self.data, {}


@pytest.mark.parametrize("events", [None, [None, 2], [{"priority":0}], "bad"])
def test_malformed_labels(events):
    inst = run1()
    labels, _, meta = interpret(inst, Fake({"events":events}))
    assert len(meta["invalid_entries"]) == len(inst.activities)
    assert all(l.protected and not l.reschedulable for l in labels.values())


def test_false_string_is_not_true():
    inst = run1()
    a = inst.activities[0]
    event = dict(event_id=a.id, category=a.category, priority=2, protected=False, reschedulable="false")
    labels, _, meta = interpret(inst, Fake({"events":[event]}))
    assert a.id in meta["invalid_entries"] and not labels[a.id].reschedulable


def test_unknown_passenger_and_duplicate():
    inst = run1()
    bad = Fake({"stops":[{"location":inst.home,"pick":["invented","Parent1","Parent1"]}]})
    result = llm_only_pipeline(inst, bad, tm_for(inst))
    assert result["true_report"].codes().count("PASSENGER") == 2


def test_charge_limit():
    inst = run1().with_vehicle(max_charges=0)
    mission = Mission([Stop(inst.home, 420, 420), Stop(inst.chargers[0].loc, 500, 510, charge_min=10)])
    assert "CHARGE_LIMIT" in verify(inst, mission, tm_for(inst)).codes()


@pytest.mark.parametrize("provider,key,response", [
    ("openai", "OPENAI_API_KEY", {"choices":[{"message":{"content":"{}"}}]}),
    ("gemini", "GEMINI_API_KEY", {"candidates":[{"content":{"parts":[{"text":"{}"}]}}]}),
    ("anthropic", "ANTHROPIC_API_KEY", {"content":[{"type":"text","text":"{}"}]}),
])
def test_provider_response_shapes(monkeypatch, provider, key, response):
    from hmplan.llm import providers
    monkeypatch.setenv(key, "fixture")
    monkeypatch.setattr(providers, "_post", lambda *args: response)
    data, meta = providers.make_provider(provider+":fake").complete_json("test")
    assert data == {} and meta["provider"] == provider


def test_visible_legs_include_intermediate_stops():
    from hmplan.views import user_view, vehicle_view
    from hmplan.heuristics import plan
    inst = run1()
    tm = tm_for(inst)
    mission = plan(inst, tm, "rules")
    report = verify(inst, mission, tm)
    full = vehicle_view(inst, mission, report)
    for person in inst.persons:
        legs = user_view(inst, mission, report, tm, person.id)
        assert [(leg["from"], leg["to"]) for leg in legs] == [
            (a["location"], b["location"]) for a,b in zip(full,full[1:])
            if person.id in a["aboard_after"] and a["location"] != b["location"]]
