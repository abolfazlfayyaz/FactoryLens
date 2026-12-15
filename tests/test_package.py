import factorylens


def test_package_import():
    assert factorylens is not None


def test_package_version():
    assert factorylens.__version__ == "0.1.0"