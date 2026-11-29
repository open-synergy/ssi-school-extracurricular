# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSchoolExtracurricularDataOwnership(YamlTransactionCase):
    """Scenario tests for the offering and participant data ownership."""

    def test_school_extracurricular_data_ownership(self):
        """Run the data ownership and coach assessment scenario."""
        self.run_yaml_scenario("test_data_school_extracurricular_data_ownership.yaml")
