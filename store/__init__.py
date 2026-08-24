"""The version archive: what a build contained, kept after the build is gone.

Steam overwrites the game bundle in place and an old build cannot be fetched
again, so three of the four patch-day comparisons read files that only exist
until the next update lands. This package captures them at extraction time and
keeps them, which is what lets `changelog` answer a question about a version
whose bundle has not existed for months.

The data lives in ``archive/`` and this package is ``store/`` because the two
cannot share a directory name -- see decision 32.
"""
