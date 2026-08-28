from gyliber_labor.paths import (
    ACTIVE_DIRECTORY,
    COMPLETED_DIRECTORY,
    DATA_ROOT,
    PREPARED_DIRECTORY,
)


def test_data_directories():
    assert DATA_ROOT == ACTIVE_DIRECTORY.parent
    assert ACTIVE_DIRECTORY == DATA_ROOT / "active"
    assert PREPARED_DIRECTORY == DATA_ROOT / "prepared"
    assert COMPLETED_DIRECTORY == DATA_ROOT / "completed"