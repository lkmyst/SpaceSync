"""Smoke test for the initial SpaceSync package.

This checks that the installable package can be imported. Business-rule
tests will be added as the database models and application features become
available on the main branch.
"""

import spacesync


def test_spacesync_package_is_importable() -> None:
    assert spacesync.__name__ == "spacesync"
