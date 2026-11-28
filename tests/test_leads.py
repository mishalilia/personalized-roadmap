from pathlib import Path

from roadmap.leads import LeadIn, LeadStore


def test_requests_are_kept_newest_first(tmp_path: Path):
    store = LeadStore(tmp_path / "leads.sqlite")
    store.add(LeadIn(name="A", email="a@one.example", school="One"))
    store.add(LeadIn(name="B", email="b@two.example", school="Two", message="Hi"))

    again = LeadStore(tmp_path / "leads.sqlite")

    assert [lead.school for lead in again.listed()] == ["Two", "One"]
    assert again.listed()[0].message == "Hi"
