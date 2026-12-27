
"""align habit schema with approved design

Revision ID: cb007eb17c97
Revises: 14d0b9ea99d8
Create Date: 2026-12-28 01:00:27.200583
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import mysql


# revision identifiers, used by Alembic.
revision: str = "cb007eb17c97"
down_revision: Union[str, Sequence[str], None] = "14d0b9ea99d8"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""

    # --------------------------------------------------
    # HABIT LOGS
    # --------------------------------------------------

    op.add_column(
        "habit_logs",
        sa.Column("local_date", sa.Date(), nullable=False),
    )

    op.add_column(
        "habit_logs",
        sa.Column("boolean_completion_date", sa.Date(), nullable=True),
    )

    op.add_column(
        "habit_logs",
        sa.Column("idempotency_key", sa.String(length=255), nullable=False),
    )

    op.add_column(
        "habit_logs",
        sa.Column(
            "recorded_at",
            sa.DateTime(timezone=True),
            nullable=False,
        ),
    )

    op.add_column(
        "habit_logs",
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            nullable=False,
        ),
    )

    op.add_column(
        "habit_logs",
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            nullable=False,
        ),
    )

    op.alter_column(
        "habit_logs",
        "value",
        existing_type=mysql.DECIMAL(precision=12, scale=2),
        type_=sa.Numeric(precision=12, scale=3),
        existing_nullable=True,
    )

    # Create the replacement index BEFORE dropping the old one.
    # MySQL requires an index beginning with habit_id for the FK.
    op.create_index(
        "ix_habit_logs_habit_id_local_date",
        "habit_logs",
        ["habit_id", "local_date"],
        unique=False,
    )

    op.drop_index(
        op.f("ix_habit_logs_habit_id_log_date"),
        table_name="habit_logs",
    )

    op.create_unique_constraint(
        "uq_habit_logs_boolean_completion",
        "habit_logs",
        ["habit_id", "boolean_completion_date"],
    )

    op.create_unique_constraint(
        "uq_habit_logs_idempotency_key",
        "habit_logs",
        ["idempotency_key"],
    )

    op.create_check_constraint(
        op.f("ck_habit_logs_valid_boolean_completion_date"),
        "habit_logs",
        "boolean_completion_date IS NULL OR "
        "(is_completed = TRUE AND boolean_completion_date = local_date)",
    )

    op.drop_column("habit_logs", "log_date")

    # --------------------------------------------------
    # HABIT SCHEDULE DAYS
    # --------------------------------------------------

    # Remove the old weekday constraint (0-6).
    op.drop_constraint(
        op.f("ck_habit_schedule_days_valid_weekday"),
        "habit_schedule_days",
        type_="check",
    )

    op.alter_column(
        "habit_schedule_days",
        "weekday",
        existing_type=mysql.INTEGER(),
        type_=mysql.TINYINT(unsigned=True),
        existing_nullable=False,
    )

    # Add the approved weekday constraint (1-7).
    op.create_check_constraint(
        op.f("ck_habit_schedule_days_valid_weekday"),
        "habit_schedule_days",
        "weekday >= 1 AND weekday <= 7",
    )

    # Existing unique constraint is retained.
    # uq_habit_schedule_day_version_weekday

    # --------------------------------------------------
    # HABIT SCHEDULE EXCEPTIONS
    # --------------------------------------------------

    op.add_column(
        "habit_schedule_exceptions",
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            nullable=False,
        ),
    )

    op.create_index(
        "ix_habit_schedule_exceptions_date",
        "habit_schedule_exceptions",
        ["exception_date"],
        unique=False,
    )

    op.create_check_constraint(
        op.f("ck_habit_schedule_exceptions_valid_exception_type"),
        "habit_schedule_exceptions",
        "exception_type IN ('skip', 'extra')",
    )

    # Existing unique constraint is retained.
    # uq_habit_schedule_exception_version_date

    # --------------------------------------------------
    # HABIT SCHEDULE VERSIONS
    # --------------------------------------------------

    op.add_column(
        "habit_schedule_versions",
        sa.Column(
            "schedule_type",
            sa.String(length=20),
            nullable=False,
        ),
    )

    op.add_column(
        "habit_schedule_versions",
        sa.Column(
            "times_per_week",
            mysql.TINYINT(unsigned=True),
            nullable=True,
        ),
    )

    op.add_column(
        "habit_schedule_versions",
        sa.Column(
            "target_value",
            sa.Numeric(precision=12, scale=3),
            nullable=True,
        ),
    )

    op.add_column(
        "habit_schedule_versions",
        sa.Column(
            "unit",
            sa.String(length=30),
            nullable=True,
        ),
    )

    op.create_index(
        "ix_habit_schedule_versions_habit_effective",
        "habit_schedule_versions",
        ["habit_id", "effective_from", "effective_to"],
        unique=False,
    )

    op.create_check_constraint(
        op.f("ck_habit_schedule_versions_valid_schedule_type"),
        "habit_schedule_versions",
        "schedule_type IN "
        "('daily', 'selected_weekdays', 'custom', 'times_per_week')",
    )

    op.create_check_constraint(
        op.f("ck_habit_schedule_versions_valid_times_per_week"),
        "habit_schedule_versions",
        "(schedule_type = 'times_per_week' "
        "AND times_per_week BETWEEN 1 AND 7) "
        "OR "
        "(schedule_type <> 'times_per_week' "
        "AND times_per_week IS NULL)",
    )

    op.create_check_constraint(
        op.f("ck_habit_schedule_versions_positive_schedule_target"),
        "habit_schedule_versions",
        "target_value IS NULL OR target_value > 0",
    )

    op.create_check_constraint(
        op.f("ck_habit_schedule_versions_valid_schedule_date_range"),
        "habit_schedule_versions",
        "effective_to IS NULL OR effective_to >= effective_from",
    )

    op.drop_column(
        "habit_schedule_versions",
        "updated_at",
    )

    # --------------------------------------------------
    # HABITS
    # --------------------------------------------------

    op.add_column(
        "habits",
        sa.Column(
            "data_source",
            sa.String(length=20),
            server_default=sa.text("'manual'"),
            nullable=False,
        ),
    )

    op.add_column(
        "habits",
        sa.Column(
            "category",
            sa.String(length=10),
            nullable=True,
        ),
    )

    op.add_column(
        "habits",
        sa.Column(
            "xp_amount",
            sa.Integer(),
            server_default=sa.text("10"),
            nullable=False,
        ),
    )

    op.add_column(
        "habits",
        sa.Column(
            "color",
            sa.String(length=30),
            nullable=True,
        ),
    )

    op.add_column(
        "habits",
        sa.Column(
            "archived_at",
            sa.DateTime(timezone=True),
            nullable=True,
        ),
    )

    op.alter_column(
        "habits",
        "name",
        existing_type=mysql.VARCHAR(
            collation="utf8mb4_unicode_ci",
            length=150,
        ),
        type_=sa.String(length=120),
        existing_nullable=False,
    )

    op.alter_column(
        "habits",
        "tracking_type",
        existing_type=mysql.VARCHAR(
            collation="utf8mb4_unicode_ci",
            length=30,
        ),
        type_=sa.String(length=20),
        existing_nullable=False,
    )

    op.alter_column(
        "habits",
        "icon",
        existing_type=mysql.VARCHAR(
            collation="utf8mb4_unicode_ci",
            length=50,
        ),
        type_=sa.String(length=80),
        existing_nullable=True,
    )

    op.create_check_constraint(
        op.f("ck_habits_valid_tracking_type"),
        "habits",
        "tracking_type IN "
        "('boolean', 'count', 'duration', 'pages', 'distance', 'steps')",
    )

    op.create_check_constraint(
        op.f("ck_habits_valid_data_source"),
        "habits",
        "data_source IN ('manual', 'water', 'sleep', 'reading')",
    )

    op.create_check_constraint(
        op.f("ck_habits_valid_habit_category"),
        "habits",
        "category IS NULL OR category IN ('Body', 'Mind', 'Life')",
    )

    op.create_check_constraint(
        op.f("ck_habits_valid_habit_date_range"),
        "habits",
        "end_date IS NULL OR end_date >= start_date",
    )

    # Remove fields replaced by the approved design.
    op.drop_column("habits", "target_value")
    op.drop_column("habits", "colour")
    op.drop_column("habits", "reminder_enabled")
    op.drop_column("habits", "unit")


def downgrade() -> None:
    """Downgrade schema."""

    # --------------------------------------------------
    # REMOVE NEW CHECK CONSTRAINTS
    # --------------------------------------------------

    op.drop_constraint(
        op.f("ck_habit_logs_valid_boolean_completion_date"),
        "habit_logs",
        type_="check",
    )

    op.drop_constraint(
        op.f("ck_habit_schedule_exceptions_valid_exception_type"),
        "habit_schedule_exceptions",
        type_="check",
    )

    op.drop_constraint(
        op.f("ck_habit_schedule_versions_valid_schedule_date_range"),
        "habit_schedule_versions",
        type_="check",
    )

    op.drop_constraint(
        op.f("ck_habit_schedule_versions_positive_schedule_target"),
        "habit_schedule_versions",
        type_="check",
    )

    op.drop_constraint(
        op.f("ck_habit_schedule_versions_valid_times_per_week"),
        "habit_schedule_versions",
        type_="check",
    )

    op.drop_constraint(
        op.f("ck_habit_schedule_versions_valid_schedule_type"),
        "habit_schedule_versions",
        type_="check",
    )

    op.drop_constraint(
        op.f("ck_habits_valid_habit_date_range"),
        "habits",
        type_="check",
    )

    op.drop_constraint(
        op.f("ck_habits_valid_habit_category"),
        "habits",
        type_="check",
    )

    op.drop_constraint(
        op.f("ck_habits_valid_data_source"),
        "habits",
        type_="check",
    )

    op.drop_constraint(
        op.f("ck_habits_valid_tracking_type"),
        "habits",
        type_="check",
    )

    # --------------------------------------------------
    # RESTORE OLD HABIT SCHEMA
    # --------------------------------------------------

    op.add_column(
        "habits",
        sa.Column(
            "unit",
            mysql.VARCHAR(
                collation="utf8mb4_unicode_ci",
                length=30,
            ),
            nullable=True,
        ),
    )

    op.add_column(
        "habits",
        sa.Column(
            "reminder_enabled",
            mysql.TINYINT(display_width=1),
            autoincrement=False,
            nullable=False,
            server_default=sa.text("0"),
        ),
    )

    op.add_column(
        "habits",
        sa.Column(
            "colour",
            mysql.VARCHAR(
                collation="utf8mb4_unicode_ci",
                length=30,
            ),
            nullable=True,
        ),
    )

    op.add_column(
        "habits",
        sa.Column(
            "target_value",
            mysql.DECIMAL(precision=12, scale=2),
            nullable=True,
        ),
    )

    op.alter_column(
        "habits",
        "icon",
        existing_type=sa.String(length=80),
        type_=mysql.VARCHAR(
            collation="utf8mb4_unicode_ci",
            length=50,
        ),
        existing_nullable=True,
    )

    op.alter_column(
        "habits",
        "tracking_type",
        existing_type=sa.String(length=20),
        type_=mysql.VARCHAR(
            collation="utf8mb4_unicode_ci",
            length=30,
        ),
        existing_nullable=False,
    )

    op.alter_column(
        "habits",
        "name",
        existing_type=sa.String(length=120),
        type_=mysql.VARCHAR(
            collation="utf8mb4_unicode_ci",
            length=150,
        ),
        existing_nullable=False,
    )

    op.drop_column("habits", "archived_at")
    op.drop_column("habits", "color")
    op.drop_column("habits", "xp_amount")
    op.drop_column("habits", "category")
    op.drop_column("habits", "data_source")

    # --------------------------------------------------
    # RESTORE OLD SCHEDULE VERSION SCHEMA
    # --------------------------------------------------

    op.add_column(
        "habit_schedule_versions",
        sa.Column(
            "updated_at",
            mysql.DATETIME(),
            nullable=False,
            server_default=sa.text("CURRENT_TIMESTAMP"),
        ),
    )

    op.drop_index(
        "ix_habit_schedule_versions_habit_effective",
        table_name="habit_schedule_versions",
    )

    op.drop_column("habit_schedule_versions", "unit")
    op.drop_column("habit_schedule_versions", "target_value")
    op.drop_column("habit_schedule_versions", "times_per_week")
    op.drop_column("habit_schedule_versions", "schedule_type")

    # --------------------------------------------------
    # RESTORE OLD SCHEDULE EXCEPTION SCHEMA
    # --------------------------------------------------

    op.drop_index(
        "ix_habit_schedule_exceptions_date",
        table_name="habit_schedule_exceptions",
    )

    op.drop_column(
        "habit_schedule_exceptions",
        "created_at",
    )

    # --------------------------------------------------
    # RESTORE OLD WEEKDAY SCHEMA
    # --------------------------------------------------

    op.drop_constraint(
        op.f("ck_habit_schedule_days_valid_weekday"),
        "habit_schedule_days",
        type_="check",
    )

    op.alter_column(
        "habit_schedule_days",
        "weekday",
        existing_type=mysql.TINYINT(unsigned=True),
        type_=mysql.INTEGER(),
        existing_nullable=False,
    )

    op.create_check_constraint(
        op.f("ck_habit_schedule_days_valid_weekday"),
        "habit_schedule_days",
        "weekday >= 0 AND weekday <= 6",
    )

    # --------------------------------------------------
    # RESTORE OLD HABIT LOG SCHEMA
    # --------------------------------------------------

    op.add_column(
        "habit_logs",
        sa.Column(
            "log_date",
            sa.DATE(),
            nullable=False,
        ),
    )

    op.drop_constraint(
        "uq_habit_logs_idempotency_key",
        "habit_logs",
        type_="unique",
    )

    op.drop_constraint(
        "uq_habit_logs_boolean_completion",
        "habit_logs",
        type_="unique",
    )

    # Restore the original index BEFORE dropping the new one.
    # This keeps an index beginning with habit_id for the FK.
    op.create_index(
        op.f("ix_habit_logs_habit_id_log_date"),
        "habit_logs",
        ["habit_id", "log_date"],
        unique=False,
    )

    op.drop_index(
        "ix_habit_logs_habit_id_local_date",
        table_name="habit_logs",
    )

    op.alter_column(
        "habit_logs",
        "value",
        existing_type=sa.Numeric(precision=12, scale=3),
        type_=mysql.DECIMAL(precision=12, scale=2),
        existing_nullable=True,
    )

    op.drop_column("habit_logs", "updated_at")
    op.drop_column("habit_logs", "created_at")
    op.drop_column("habit_logs", "recorded_at")
    op.drop_column("habit_logs", "idempotency_key")
    op.drop_column("habit_logs", "boolean_completion_date")
    op.drop_column("habit_logs", "local_date")
