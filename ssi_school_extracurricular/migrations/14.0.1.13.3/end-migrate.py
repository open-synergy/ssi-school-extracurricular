# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

import logging

from openupgradelib import openupgrade, openupgrade_merge_records

_logger = logging.getLogger(__name__)

_MODULE = "ssi_school_extracurricular"
_MODELS = (
    "school_extracurricular_offering",
    "school_extracurricular_participant",
)


def _merge_officer_group(env, model):
    """Fold the removed Officer group of one model into Validator.

    Members, running approvals and policy relations of the Officer
    group move to the group behind the ``_manager_group`` XML ID. A
    database without the Officer group is left untouched.

    :param env: Odoo environment
    :param model: technical name of the model owning the groups
    :return: None
    """
    officer = env.ref(
        "%s.%s_officer_group" % (_MODULE, model), raise_if_not_found=False
    )
    validator = env.ref(
        "%s.%s_manager_group" % (_MODULE, model), raise_if_not_found=False
    )
    if not officer or not validator:
        _logger.info("No Officer group to merge for %s, skipped", model)
        return
    openupgrade_merge_records.merge_records(
        env,
        "res.groups",
        [officer.id],
        validator.id,
        method="sql",
    )


@openupgrade.migrate()
def migrate(env, version):
    """Merge the Officer groups into the Validator groups.

    :param env: Odoo environment
    :param version: previously installed module version
    :return: None
    """
    for model in _MODELS:
        _merge_officer_group(env, model)
