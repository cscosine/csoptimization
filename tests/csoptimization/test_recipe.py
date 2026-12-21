"""The recipe: what it releases, and the samples."""

from csoptimization_project import create_recipe


def test_the_release_has_the_two_libraries() -> None:
    published = {p.repo: p for p in create_recipe().published}
    assert list(published) == ["csBlockMatrix", "csNelson"]
    assert "csBlockMatrix" in published["csNelson"].depends
