import datetime
from pathlib import Path

import yaml

LOG = Path(__file__).resolve().parent.parent / "configs" / "licences.yaml"
IDS = {"travis_county_parcels", "austin_portal", "abs_census_datapacks", "brisbane_portal"}


def test_licence_log():
    entries = yaml.safe_load(LOG.read_text())
    assert {e["id"] for e in entries} == IDS
    assert len(entries) == len(IDS)
    for e in entries:
        assert e["status"] in {"open", "confirmed", "blocked"}, e["id"]
        if e["status"] == "confirmed":
            assert (e["confirmed_by"] or "").strip(), f"{e['id']}: confirmed needs confirmed_by"
        if e["status"] == "blocked":
            assert (e["notes"] or "").strip(), f"{e['id']}: blocked needs notes"
        # safe_load turns an ISO date into datetime.date; a bad or quoted value fails here
        assert isinstance(e["checked_on"], datetime.date), e["id"]
