# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSchoolExtracurricularSessionName(YamlTransactionCase):
    """Display name and Many2one search of the session models."""

    def test_school_extracurricular_session_name(self):
        """Run the display name scenario of the four session models."""
        self.run_yaml_scenario("test_data_school_extracurricular_session_name.yaml")

    def test_school_extracurricular_session_name_search(self):
        """Find session models by every value they are searchable by.

        Python only (P1, L-01): the YAML ``action: call`` discards the
        return value of ``name_search``, and a ``display_name`` domain
        does not reach ``_name_search``.
        """
        self.run_yaml_scenario("test_data_school_extracurricular_session_name.yaml")
        offering = [("offering_id.name", "=", "OFFNAME-Alpha")]
        session_offering = [("session_id.offering_id.name", "=", "OFFNAME-Alpha")]
        self._check_name_search(
            "school_extracurricular_session",
            offering,
            ["OFFNAME-Alpha", "Activity Alpha", "Topic Alpha"],
        )
        self._check_name_search(
            "school_extracurricular_session_attendance",
            session_offering,
            ["Pupil Alpha", "OFFNAME-Alpha"],
        )
        self._check_name_search(
            "school_extracurricular_session_instructor",
            session_offering,
            ["OFFNAME-Alpha"],
        )
        self._check_name_search(
            "school_extracurricular_session_instructor",
            session_offering + [("teacher_id", "!=", False)],
            ["Coach Alpha"],
        )
        self._check_name_search(
            "school_extracurricular_session_instructor",
            session_offering + [("partner_id", "!=", False)],
            ["Partner Alpha"],
        )
        self._check_name_search(
            "school_extracurricular_offering_instructor",
            offering,
            ["OFFNAME-Alpha"],
        )
        self._check_name_search(
            "school_extracurricular_offering_instructor",
            offering + [("teacher_id", "!=", False)],
            ["Coach Alpha"],
        )
        self._check_name_search(
            "school_extracurricular_offering_instructor",
            offering + [("partner_id", "!=", False)],
            ["Partner Alpha"],
        )

    def _check_name_search(self, model_name, domain, texts):
        """Assert ``name_search`` returns exactly the expected records.

        :param model_name: model being searched
        :param domain: domain selecting the records expected to match
        :param texts: values that must each find exactly those records
        :return: None
        """
        model = self.env[model_name]
        expected = model.search(domain)
        self.assertTrue(expected, model_name)
        for text in texts:
            found_ids = [found[0] for found in model.name_search(text)]
            self.assertEqual(sorted(found_ids), sorted(expected.ids), text)
        self.assertFalse(model.name_search("No Such Session Row"))
