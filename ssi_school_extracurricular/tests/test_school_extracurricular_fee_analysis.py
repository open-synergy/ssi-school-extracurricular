# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSchoolExtracurricularFeeAnalysis(
    YamlTransactionCase
):  # pylint: disable=too-few-public-methods
    """Scenario tests for ``school_extracurricular_fee_analysis``."""

    def test_school_extracurricular_fee_analysis(self):
        """Run the Route A/B, External Coach, and access-restriction scenarios."""
        self.run_yaml_scenario("test_data_school_extracurricular_fee_analysis.yaml")

    def test_school_extracurricular_fee_analysis_name_search(self):
        """Find fee rows by participant, student, and product name.

        Python only (P1, L-01): the YAML ``action: call`` discards the
        return value of ``name_search``, and a ``display_name`` domain
        does not reach ``_name_search``.
        """
        self.run_yaml_scenario("test_data_school_extracurricular_fee_analysis.yaml")
        model = self.env["school_extracurricular_fee_analysis"]
        row = model.search(
            [("student_id.name", "=", "Student Fee Analysis RA")], limit=1
        )
        self.assertTrue(row)
        for text in [
            row.participant_id.name,
            row.student_id.name,
            row.product_id.name,
        ]:
            found_ids = [found[0] for found in model.name_search(text)]
            self.assertIn(row.id, found_ids, text)
        self.assertFalse(model.name_search("No Such Fee Row"))
