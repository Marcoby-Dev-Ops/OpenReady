import copy
import unittest

from tools.render_handbook import CATALOG, GUIDANCE, HANDBOOK, read_json, render_pages, validate_guidance

CAT = read_json(CATALOG)
GUIDE = read_json(GUIDANCE)


class HandbookTests(unittest.TestCase):
    def test_all_controls_have_exactly_one_version_bound_entry(self):
        by_id = validate_guidance(CAT, GUIDE)
        self.assertEqual(set(by_id), {c["id"] for c in CAT["controls"]})

    def test_missing_or_duplicate_entry_rejected(self):
        for mutation in ("missing", "duplicate"):
            data = copy.deepcopy(GUIDE)
            if mutation == "missing":
                data["guidance"].pop()
            else:
                data["guidance"].append(data["guidance"][0])
            with self.subTest(mutation=mutation), self.assertRaises(ValueError):
                validate_guidance(CAT, data)

    def test_unknown_or_old_control_version_rejected(self):
        for field, value in (("control_id", "X-999"), ("control_version", 999)):
            data = copy.deepcopy(GUIDE)
            data["guidance"][0][field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                validate_guidance(CAT, data)

    def test_definition_change_without_version_bump_rejected(self):
        catalog = copy.deepcopy(CAT)
        catalog["controls"][0]["requirement"] += " Revised requirement."
        with self.assertRaisesRegex(ValueError, "definition changed"):
            validate_guidance(catalog, GUIDE)

    def test_incomplete_guidance_rejected(self):
        for field, value in (
            ("rationale", " "),
            ("principles", []),
            ("implementation_guidance", ["only one"]),
            ("anti_patterns", ["one", "one"]),
            ("verification_scenarios", [{"scenario": "example", "expected_outcome": " "}]),
        ):
            data = copy.deepcopy(GUIDE)
            data["guidance"][0][field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                validate_guidance(CAT, data)

    def test_scenario_missing_expectation_rejected(self):
        data = copy.deepcopy(GUIDE)
        del data["guidance"][0]["verification_scenarios"][0]["expected_outcome"]
        with self.assertRaisesRegex(ValueError, "expected_outcome"):
            validate_guidance(CAT, data)

    def test_generated_pages_are_current_and_reproducible(self):
        pages = render_pages(CAT, GUIDE)
        self.assertEqual(pages, render_pages(copy.deepcopy(CAT), copy.deepcopy(GUIDE)))
        self.assertEqual(len(pages), len(CAT["domains"]) + 1)
        for filename, content in pages.items():
            with self.subTest(filename=filename):
                self.assertEqual((HANDBOOK / filename).read_text(encoding="utf-8"), content)

    def test_founder_guide_is_present(self):
        self.assertTrue((HANDBOOK / "founder-review.md").is_file())

    def test_alternative_ownership_scope_is_not_rendered_universal(self):
        page = render_pages(CAT, GUIDE)["security.md"]
        section = page.split("## SEC-005\n", 1)[1].split("\n## SEC-006", 1)[0]
        self.assertIn("`multi_tenant`, `user_scoped_data` (at least one present; unknown material scope remains unresolved)", section)
        self.assertNotIn("**Applicability:** Universal", section)


if __name__ == "__main__":
    unittest.main()
