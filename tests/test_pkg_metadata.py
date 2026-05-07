import pytest

import auld.magic


def test_pkg_has_author():
    assert bool(auld.magic.__author__)
    assert isinstance(auld.magic.__author__, str)


def test_pkg_has_version():
    assert bool(auld.magic.__version__)
    assert isinstance(auld.magic.__version__, str)


def test_pkg_version_info_is_tuple():
    # Assert that it's a tuple
    assert isinstance(auld.magic.__version_info__, tuple)
    # Assert that it's not empty
    assert len(auld.magic.__version_info__) > 0
    # Assert that it's a tuple of ints
    assert all(isinstance(i, int) for i in auld.magic.__version_info__)


def test_pkg_version_info_matches_version():
    # Assert that the version string can be reconstructed from the version info
    version_info_str = ".".join(str(i) for i in auld.magic.__version_info__)
    assert version_info_str == auld.magic.__version__


def test_fake_pkg_dunders():
    with pytest.raises(AttributeError):
        _ = auld.magic.__foo__  # type: ignore


def test_pkg_all():
    assert len(auld.magic.__all__) > 0


@pytest.mark.xfail(reason="Not yet implemented.")
def test_pkg_all_contains_public_api():
    # I want to somehow gather all the public API names from the
    # 'public_api' file and assert that they are in __all__, but
    # I haven't decided on the best way to do that yet.
    raise NotImplementedError
