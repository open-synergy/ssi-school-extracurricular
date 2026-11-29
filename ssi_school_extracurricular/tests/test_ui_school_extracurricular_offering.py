# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

# HttpSavepointCase -- NOT HttpCase. In 14.0 plain HttpCase does not set
# up ``cls.env`` in ``setUpClass``, so Pre-Condition fixtures below would
# fail before the browser even starts.
from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiSchoolExtracurricularOffering(HttpSavepointCase):
    """Tour tests for the ``school_extracurricular_offering`` work instructions."""

    @classmethod
    def _create_teacher(cls, name):
        """Create a Teacher (and its backing Employee) with a unique name.

        Used to give every fixture Offering a distinct, list-visible marker
        (the Teacher column is shown in the tree view), so tour selectors
        can find the right row.

        :param name: unique name shared by the Employee and the Teacher
        :return: the created ``school_teacher`` record
        :rtype: recordset
        """
        employee = cls.env["hr.employee"].create({"name": name})
        return cls.env["school_teacher"].create(
            {
                "name": name,
                "code": "/",
                "employee_id": employee.id,
            }
        )

    @classmethod
    def _create_offering(cls, teacher):
        """Create a Draft Offering for the given Teacher fixture.

        :param teacher: the ``school_teacher`` record used both as the
            offering's Teacher and as the row's list marker
        :return: the created ``school_extracurricular_offering`` record
        :rtype: recordset
        """
        return cls.env["school_extracurricular_offering"].create(
            {
                "extracurricular_id": cls.extracurricular.id,
                "academic_year_id": cls.academic_year.id,
                "academic_term_id": cls.academic_term.id,
                "teacher_id": teacher.id,
                "date_start": "2026-07-01",
                "date_end": "2026-12-31",
                "product_id": cls.product.id,
                "price_unit": 150000.0,
            }
        )

    @classmethod
    def setUpClass(cls):
        """Create shared master data and one Offering per tour scenario.

        Offerings for the confirm/approve/reject/finish/cancel/restart tours
        are advanced to their Pre-Condition state here via direct method
        calls (not by clicking through the UI), following the same pattern
        already used by this module's YAML workflow scenarios.
        """
        super().setUpClass()
        # ``approve_ok``/``reject_ok`` are only granted to users listed in
        # ``active_approver_user_ids`` (policy_template/
        # school_extracurricular_offering.xml, Approve/Reject) -- SUPERUSER
        # is never a member (it is inactive at SQL level, see
        # odoo/addons/base/data/base_data.sql), so any fixture that reaches
        # an approve/reject call must run as a genuine approver instead of
        # ``cls.env`` (which is SUPERUSER here).
        cls.admin = cls.env.ref("base.user_admin")
        cls.grade_type = cls.env["school_grade_type"].create(
            {"name": "TOUR-OFFERING-GRADE-TYPE", "code": "/"}
        )
        cls.school = cls.env["school"].create(
            {
                "name": "TOUR-OFFERING-SCHOOL",
                "code": "/",
                "grade_type_id": cls.grade_type.id,
            }
        )
        cls.category = cls.env["school_extracurricular_category"].create(
            {"name": "TOUR-OFFERING-CATEGORY", "code": "/"}
        )
        cls.product = cls.env["product.product"].create(
            {"name": "TOUR-OFFERING-PRODUCT"}
        )
        cls.extracurricular = cls.env["school_extracurricular"].create(
            {
                "name": "TOUR-OFFERING-EXTRACURRICULAR",
                "code": "/",
                "category_id": cls.category.id,
                "school_id": cls.school.id,
                "product_id": cls.product.id,
            }
        )
        cls.academic_year = cls.env["school_academic_year"].create(
            {
                "name": "TOUR-OFFERING-YEAR",
                "code": "/",
                "date_start": "2026-07-01",
                "date_end": "2027-06-30",
            }
        )
        cls.academic_term = cls.env["school_academic_term"].create(
            {
                "name": "TOUR-OFFERING-TERM",
                "code": "/",
                "date_start": "2026-07-01",
                "date_end": "2026-12-31",
                "year_id": cls.academic_year.id,
            }
        )
        cls.env["school_teacher"].create(
            {
                "name": "TOUR-OFFERING-TEACHER",
                "code": "/",
                "employee_id": cls.env["hr.employee"]
                .create({"name": "TOUR-OFFERING-TEACHER"})
                .id,
            }
        )
        cls.env["base.cancel_reason"].create(
            {
                "name": "TOUR-OFFERING-CANCEL-REASON",
                "code": "/",
                "global_use": True,
            }
        )

        cls.offering_edit = cls._create_offering(
            cls._create_teacher("TOUR-OFFERING-EDIT")
        )
        cls.offering_delete = cls._create_offering(
            cls._create_teacher("TOUR-OFFERING-DELETE")
        )
        cls.offering_confirm = cls._create_offering(
            cls._create_teacher("TOUR-OFFERING-CONFIRM")
        )
        cls.offering_cancel = cls._create_offering(
            cls._create_teacher("TOUR-OFFERING-CANCEL")
        )

        cls.offering_approve = cls._create_offering(
            cls._create_teacher("TOUR-OFFERING-APPROVE")
        )
        # Plain SUPERUSER call, no with_user() needed: confirm_ok has
        # restrict_user=1 (policy_template/school_extracurricular_offering
        # .xml, Confirm), and mixin.policy._get_policy short-circuits
        # restrict_user to True for SUPERUSER_ID -- unlike approve_ok/
        # reject_ok below, which use restrict_additional's
        # active_approver_user_ids check that has no such bypass. The
        # actual approve/reject in this scenario happens in the browser
        # (as "admin"), not here.
        cls.offering_approve.action_confirm()

        cls.offering_reject = cls._create_offering(
            cls._create_teacher("TOUR-OFFERING-REJECT")
        )
        # Same reasoning as offering_approve above.
        cls.offering_reject.action_confirm()

        cls.offering_finish = cls._create_offering(
            cls._create_teacher("TOUR-OFFERING-FINISH")
        )
        cls.offering_finish.with_user(cls.admin).action_confirm()
        # approve_ok is a non-stored compute that only depends on
        # policy_template_id (see mixin.policy._compute_policy) --
        # not on the approval_ids that action_confirm() just created
        # -- so its cached (pre-confirm, False) value must be
        # invalidated here or action_approve_approval() below raises
        # "Document is not allowed to approve" even though admin is a
        # genuine approver. ``with_user(cls.admin)`` is also required on
        # the approve call itself: ``cls.env`` is SUPERUSER, which is
        # never in ``active_approver_user_ids`` (see comment above
        # ``cls.admin``), so calling as SUPERUSER always raises
        # "Document is not allowed to approve" regardless of the cache.
        cls.offering_finish.invalidate_cache()
        cls.offering_finish.with_user(cls.admin).action_approve_approval()
        cls.offering_finish.invalidate_cache()

        cls.offering_restart = cls._create_offering(
            cls._create_teacher("TOUR-OFFERING-RESTART")
        )
        cls.offering_restart.with_user(cls.admin).action_confirm()
        # reject_ok is subject to the same non-stored, confirm-blind
        # compute as approve_ok above -- invalidate before rejecting.
        # Same SUPERUSER-is-not-an-approver reasoning as approve above
        # applies to ``with_user(cls.admin)`` here too.
        cls.offering_restart.invalidate_cache()
        cls.offering_restart.with_user(cls.admin).action_reject_approval()
        cls.offering_restart.invalidate_cache()

        # Pre-Condition for the restart-approval tour: ``restart_approval_ok``
        # (see policy_template/school_extracurricular_offering.xml) only
        # grants the button when the confirmed record has NO
        # ``approval_template_id`` yet -- the stalled-without-a-template
        # scenario the button exists to recover from. The module's own
        # ``approval_template_school_extracurricular_offering`` matches
        # every offering, so it is deactivated for the duration of this one
        # ``action_confirm`` call to keep ``approval_template_id`` empty,
        # then reactivated immediately so it is available again when the
        # tour itself clicks Restart Approval Process.
        approval_template = cls.env.ref(
            "ssi_school_extracurricular"
            ".approval_template_school_extracurricular_offering"
        ).sudo()
        cls.offering_restart_approval = cls._create_offering(
            cls._create_teacher("TOUR-OFFERING-RESTART-APPROVAL")
        )
        approval_template.write({"active": False})
        cls.offering_restart_approval.with_user(cls.admin).action_confirm()
        approval_template.write({"active": True})
        # Same non-stored, confirm-blind compute reasoning as
        # ``offering_finish``/``offering_restart`` above: restart_approval_ok
        # is cached from the draft-state evaluation and must be invalidated
        # so the tour sees it re-evaluated for state ``confirm``.
        cls.offering_restart_approval.invalidate_cache()

        # Pre-Condition for the assess-participants tour: an Offering with
        # one Open Participant. Billing mode "free" needs no Allocation, and
        # the participant is opened through the real action methods.
        cls.grade = cls.env["school_grade"].create(
            {
                "name": "TOUR-OFFERING-GRADE",
                "code": "/",
                "type_id": cls.grade_type.id,
            }
        )
        cls.grade_class = cls.env["school_grade_class"].create(
            {
                "name": "TOUR-OFFERING-GRADE-CLASS",
                "code": "/",
                "school_id": cls.school.id,
                "grade_id": cls.grade.id,
            }
        )
        cls.offering_assess = cls._create_offering(
            cls._create_teacher("TOUR-OFFERING-ASSESS")
        )
        contact = cls.env["res.partner"].create(
            {"name": "TOUR-OFFERING-ASSESS-STUDENT"}
        )
        student = cls.env["school_student"].create(
            {
                "name": "TOUR-OFFERING-ASSESS-STUDENT",
                "code": "/",
                "contact_id": contact.id,
                "school_id": cls.school.id,
            }
        )
        enrollment = cls.env["school_enrollment"].create(
            {
                "academic_year_id": cls.academic_year.id,
                "academic_term_id": cls.academic_term.id,
                "school_id": cls.school.id,
                "grade_id": cls.grade.id,
                "grade_class_id": cls.grade_class.id,
                "student_id": student.id,
            }
        )
        cls.participant_assess = cls.env["school_extracurricular_participant"].create(
            {
                "offering_id": cls.offering_assess.id,
                "student_id": student.id,
                "enrollment_id": enrollment.id,
                "billing_mode": "free",
                "product_id": cls.product.id,
                "price_unit": 600000.0,
            }
        )
        cls.participant_assess.with_user(cls.admin).action_confirm()
        # Same confirm-blind policy cache and SUPERUSER-is-not-an-approver
        # reasoning as ``offering_finish`` above.
        cls.participant_assess.invalidate_cache()
        cls.participant_assess.with_user(cls.admin).action_approve_approval()
        cls.participant_assess.invalidate_cache()

    def test_create(self):
        """Run the create tour for ``school_extracurricular_offering``.

        IK: docs/school_extracurricular_offering/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_school_extracurricular_school_extracurricular_offering_create",
            login="admin",
        )

    def test_edit(self):
        """Run the edit tour for ``school_extracurricular_offering``.

        IK: docs/school_extracurricular_offering/02-edit.md
        """
        self.start_tour(
            "/web",
            "ssi_school_extracurricular_school_extracurricular_offering_edit",
            login="admin",
        )

    def test_delete(self):
        """Run the delete tour for ``school_extracurricular_offering``.

        IK: docs/school_extracurricular_offering/03-delete.md
        """
        self.start_tour(
            "/web",
            "ssi_school_extracurricular_school_extracurricular_offering_delete",
            login="admin",
        )

    def test_confirm(self):
        """Run the confirm tour for ``school_extracurricular_offering``.

        IK: docs/school_extracurricular_offering/04-confirm.md
        """
        self.start_tour(
            "/web",
            "ssi_school_extracurricular_school_extracurricular_offering_confirm",
            login="admin",
        )

    def test_approve(self):
        """Run the approve tour for ``school_extracurricular_offering``.

        IK: docs/school_extracurricular_offering/05-approve.md
        """
        self.start_tour(
            "/web",
            "ssi_school_extracurricular_school_extracurricular_offering_approve",
            login="admin",
        )

    def test_reject(self):
        """Run the reject tour for ``school_extracurricular_offering``.

        IK: docs/school_extracurricular_offering/06-reject.md
        """
        self.start_tour(
            "/web",
            "ssi_school_extracurricular_school_extracurricular_offering_reject",
            login="admin",
        )

    def test_finish(self):
        """Run the finish tour for ``school_extracurricular_offering``.

        IK: docs/school_extracurricular_offering/09-finish.md
        """
        self.start_tour(
            "/web",
            "ssi_school_extracurricular_school_extracurricular_offering_finish",
            login="admin",
        )

    def test_cancel(self):
        """Run the cancel tour for ``school_extracurricular_offering``.

        IK: docs/school_extracurricular_offering/10-cancel.md
        """
        self.start_tour(
            "/web",
            "ssi_school_extracurricular_school_extracurricular_offering_cancel",
            login="admin",
        )

    def test_restart(self):
        """Run the restart tour for ``school_extracurricular_offering``.

        IK: docs/school_extracurricular_offering/12-restart.md
        """
        self.start_tour(
            "/web",
            "ssi_school_extracurricular_school_extracurricular_offering_restart",
            login="admin",
        )

    def test_restart_approval(self):
        """Run the restart approval process tour for the offering.

        IK: docs/school_extracurricular_offering/14-restart-approval.md
        """
        self.start_tour(
            "/web",
            "ssi_school_extracurricular_school_extracurricular_offering"
            "_restart_approval",
            login="admin",
        )

    def test_assess_participants(self):
        """Run the assess participants tour for the offering.

        IK: docs/school_extracurricular_offering/15-assess-participants.md
        """
        self.start_tour(
            "/web",
            "ssi_school_extracurricular_school_extracurricular_offering"
            "_assess_participants",
            login="admin",
        )
