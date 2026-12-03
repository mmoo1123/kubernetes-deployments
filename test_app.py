def test_addition():
    assert 2 + 3 == 5


def test_string():
    assert "devops".upper() == "DEVOPS"


def test_list():
    items = ["docker", "kubernetes", "github"]
    assert "docker" in items
