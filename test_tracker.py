from tracker import add_entry, delete_entry, format_minutes, total_by_subject

from tracker import add_entry, format_minutes, total_by_subject


def test_add_entry():
    entries = []
    add_entry(entries, "Python", 45, "циклы")
    assert len(entries) == 1
    assert entries[0]["subject"] == "Python"


def test_negative_minutes():
    with pytest.raises(ValueError):
        add_entry([], "Python", 0)


def test_totals():
    entries = []
    add_entry(entries, "Python", 30)
    add_entry(entries, "Python", 20)
    add_entry(entries, "Git", 15)
    assert total_by_subject(entries) == {"Python": 50, "Git": 15}


def test_format_minutes():
    assert format_minutes(45) == "45 мин"
    assert format_minutes(90) == "1 ч 30 мин"

def test_delete_entry():
    entries = []
    add_entry(entries, "Python", 30)
    add_entry(entries, "Git", 15)
    delete_entry(entries, 1)
    assert len(entries) == 1
    assert entries[0]["subject"] == "Git"


def test_delete_bad_number():
    with pytest.raises(ValueError):
        delete_entry([], 1)
        
