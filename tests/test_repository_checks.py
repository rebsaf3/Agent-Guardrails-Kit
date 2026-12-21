"""Check failures are observable, especially Markdown and portability regressions."""

from pathlib import Path
import tempfile
import unittest

from scripts.check_repository import (
    check_repository, heading_anchors, load_json, local_link_error, markdown_errors,
)


class RepositoryCheckTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def test_detects_original_readme_fence_regression(self):
        path = self.write("README.md", "```markdown\n# Hidden heading\n")
        errors = markdown_errors(self.root, path)
        self.assertTrue(any("rendered H1" in error for error in errors))
        self.assertTrue(any("unclosed code fence" in error for error in errors))

    def test_closed_fence_does_not_treat_code_as_a_heading_or_link(self):
        path = self.write("README.md", "# Visible\n\n```md\n# Code\n[not a link](missing.md)\n```\n")
        self.assertEqual(markdown_errors(self.root, path), [])
        self.assertEqual(heading_anchors(path.read_text()), {"visible"})

    def test_multiple_h1_headings_are_reported(self):
        path = self.write("README.md", "# First\n\n# Second\n")
        self.assertTrue(any("exactly one H1" in e for e in markdown_errors(self.root, path)))

    def test_links_and_reference_links_check_targets_and_anchors(self):
        self.write("Guide.md", "# Guide\n\n## Required fields\n")
        path = self.write(
            "README.md",
            "# Home\n\n[good](Guide.md#required-fields)\n\n[bad][ref]\n\n[ref]: Guide.md#absent\n",
        )
        errors = markdown_errors(self.root, path)
        self.assertEqual(len(errors), 1)
        self.assertIn("missing heading anchor", errors[0])

    def test_missing_links_and_images_are_reported(self):
        path = self.write("README.md", "# Home\n\n[missing](absent.md)\n\n![diagram](absent.svg)\n")
        self.assertEqual(len(markdown_errors(self.root, path)), 2)

    def test_link_casing_is_portable(self):
        self.write("Guide.md", "# Guide\n")
        source = self.write("README.md", "# Home\n")
        self.assertIsNotNone(local_link_error(self.root, source, "guide.md"))
        self.assertIsNone(local_link_error(self.root, source, "Guide.md"))

    def test_external_links_are_not_fetched_and_escaping_links_fail(self):
        source = self.write("README.md", "# Home\n")
        self.assertIsNone(local_link_error(self.root, source, "https://example.com/not-fetched"))
        self.assertIn("escapes", local_link_error(self.root, source, "../outside.md"))

    def test_duplicate_headings_and_inline_formatting_have_anchors(self):
        self.assertEqual(
            heading_anchors("# Home\n\n## Use `JSON`\n\n## Use `JSON`\n"),
            {"home", "use-json", "use-json-1"},
        )

    def test_completed_examples_reject_unresolved_template_fields(self):
        path = self.write("examples/Example.md", "# Example\n\n{{unresolved}}\n")
        self.assertTrue(any("unresolved" in e for e in markdown_errors(self.root, path)))

    def test_json_rejects_duplicate_keys_and_nonstandard_constants(self):
        for text in ('{"status": "ok", "status": "error"}', '{"value": NaN}'):
            with self.subTest(text=text):
                path = self.write("invalid.json", text)
                with self.assertRaises(ValueError):
                    load_json(path)

    def test_empty_repository_cannot_pass(self):
        errors, _ = check_repository(self.root)
        self.assertTrue(any("required schema" in e for e in errors))
        self.assertTrue(any("no JSON examples" in e for e in errors))
        self.assertTrue(any("missing README" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
