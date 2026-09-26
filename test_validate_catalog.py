import copy
import unittest
from validate_catalog import validate


class CatalogValidationTests(unittest.TestCase):
    def setUp(self):
        self.catalog = {"format": "meadow-package-catalog", "version": 1, "packages": [{
            "packageId": "com.example.story", "title": "Story", "description": "My story",
            "version": 1, "releaseAssetId": 123, "minimumAppSchemaVersion": 34, "sha256": "a" * 64}]}

    def test_valid_catalog(self):
        validate(self.catalog)

    def test_empty_catalog(self):
        self.catalog["packages"] = []
        validate(self.catalog)

    def test_duplicate_identity(self):
        self.catalog["packages"].append(copy.deepcopy(self.catalog["packages"][0]))
        with self.assertRaises(AssertionError):
            validate(self.catalog)

    def test_invalid_id_hash_version_and_asset(self):
        for key, value in [("packageId", "../escape"), ("sha256", "invalid"), ("version", True), ("releaseAssetId", -1)]:
            with self.subTest(key=key):
                changed = copy.deepcopy(self.catalog)
                changed["packages"][0][key] = value
                with self.assertRaises(AssertionError):
                    validate(changed)

    def test_official_repository_cannot_be_url_or_traversal(self):
        for repository in ["https://example.com/owner/repo", "../repo", "owner/.."]:
            self.catalog["officialRepositories"] = [repository]
            with self.assertRaises(AssertionError):
                validate(self.catalog)


if __name__ == "__main__":
    unittest.main()
