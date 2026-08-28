from gyliber_labor.accounting import Externalization


def test_externalization_count():
    externalization = Externalization(completed=7)

    assert externalization.count == 7