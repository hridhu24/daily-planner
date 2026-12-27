
import uuid
from datetime import date, datetime, timezone
from decimal import Decimal

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    Date,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    Numeric,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.dialects.mysql import TINYINT
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.types import Uuid

from backend.app.models.base import (
    Base,
    TimestampMixin,
    UUIDPrimaryKeyMixin,
)


class Habit(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "habits"

    name: Mapped[str] = mapped_column(
        String(120),
        nullable=False,
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    tracking_type: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    data_source: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="manual",
    )

    category: Mapped[str | None] = mapped_column(
        String(10),
        nullable=True,
    )

    xp_amount: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=10,
    )

    icon: Mapped[str | None] = mapped_column(
        String(80),
        nullable=True,
    )

    color: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True,
    )

    start_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    end_date: Mapped[date | None] = mapped_column(
        Date,
        nullable=True,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
    )

    archived_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    schedule_versions: Mapped[list["HabitScheduleVersion"]] = relationship(
        back_populates="habit",
        cascade="all, delete-orphan",
        order_by="HabitScheduleVersion.effective_from",
    )

    logs: Mapped[list["HabitLog"]] = relationship(
        back_populates="habit",
    )

    __table_args__ = (
        CheckConstraint(
            "tracking_type IN "
            "('boolean', 'count', 'duration', 'pages', 'distance', 'steps')",
            name="valid_tracking_type",
        ),
        CheckConstraint(
            "data_source IN ('manual', 'water', 'sleep', 'reading')",
            name="valid_data_source",
        ),
        CheckConstraint(
            "category IS NULL OR category IN ('Body', 'Mind', 'Life')",
            name="valid_habit_category",
        ),
        CheckConstraint(
            "end_date IS NULL OR end_date >= start_date",
            name="valid_habit_date_range",
        ),
    )


class HabitScheduleVersion(UUIDPrimaryKeyMixin, Base):
    __tablename__ = "habit_schedule_versions"

    habit_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("habits.id", ondelete="CASCADE"),
        nullable=False,
    )

    schedule_type: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    times_per_week: Mapped[int | None] = mapped_column(
        TINYINT(unsigned=True),
        nullable=True,
    )

    target_value: Mapped[Decimal | None] = mapped_column(
        Numeric(12, 3),
        nullable=True,
    )

    unit: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True,
    )

    effective_from: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    effective_to: Mapped[date | None] = mapped_column(
        Date,
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    habit: Mapped["Habit"] = relationship(
        back_populates="schedule_versions",
    )

    schedule_days: Mapped[list["HabitScheduleDay"]] = relationship(
        back_populates="schedule_version",
        cascade="all, delete-orphan",
    )

    exceptions: Mapped[list["HabitScheduleException"]] = relationship(
        back_populates="schedule_version",
        cascade="all, delete-orphan",
    )

    __table_args__ = (
        CheckConstraint(
            "schedule_type IN "
            "('daily', 'selected_weekdays', 'custom', 'times_per_week')",
            name="valid_schedule_type",
        ),
        CheckConstraint(
            "(schedule_type = 'times_per_week' "
            "AND times_per_week BETWEEN 1 AND 7) "
            "OR "
            "(schedule_type <> 'times_per_week' "
            "AND times_per_week IS NULL)",
            name="valid_times_per_week",
        ),
        CheckConstraint(
            "target_value IS NULL OR target_value > 0",
            name="positive_schedule_target",
        ),
        CheckConstraint(
            "effective_to IS NULL OR effective_to >= effective_from",
            name="valid_schedule_date_range",
        ),
        Index(
            "ix_habit_schedule_versions_habit_effective",
            "habit_id",
            "effective_from",
            "effective_to",
        ),
    )


class HabitScheduleDay(UUIDPrimaryKeyMixin, Base):
    __tablename__ = "habit_schedule_days"

    schedule_version_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("habit_schedule_versions.id", ondelete="CASCADE"),
        nullable=False,
    )

    weekday: Mapped[int] = mapped_column(
        TINYINT(unsigned=True),
        nullable=False,
    )

    schedule_version: Mapped["HabitScheduleVersion"] = relationship(
        back_populates="schedule_days",
    )

    __table_args__ = (
        UniqueConstraint(
            "schedule_version_id",
            "weekday",
            name="uq_habit_schedule_day_version_weekday",
        ),
        CheckConstraint(
            "weekday >= 1 AND weekday <= 7",
            name="valid_weekday",
        ),
    )


class HabitScheduleException(UUIDPrimaryKeyMixin, Base):
    __tablename__ = "habit_schedule_exceptions"

    schedule_version_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("habit_schedule_versions.id", ondelete="CASCADE"),
        nullable=False,
    )

    exception_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    exception_type: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    schedule_version: Mapped["HabitScheduleVersion"] = relationship(
        back_populates="exceptions",
    )

    __table_args__ = (
        UniqueConstraint(
            "schedule_version_id",
            "exception_date",
            name="uq_habit_schedule_exception_version_date",
        ),
        CheckConstraint(
            "exception_type IN ('skip', 'extra')",
            name="valid_exception_type",
        ),
        Index(
            "ix_habit_schedule_exceptions_date",
            "exception_date",
        ),
    )


class HabitLog(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "habit_logs"

    habit_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("habits.id", ondelete="RESTRICT"),
        nullable=False,
    )

    local_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    value: Mapped[Decimal | None] = mapped_column(
        Numeric(12, 3),
        nullable=True,
    )

    is_completed: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False,
    )

    boolean_completion_date: Mapped[date | None] = mapped_column(
        Date,
        nullable=True,
    )

    idempotency_key: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    recorded_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    habit: Mapped["Habit"] = relationship(
        back_populates="logs",
    )

    __table_args__ = (
        UniqueConstraint(
            "habit_id",
            "boolean_completion_date",
            name="uq_habit_logs_boolean_completion",
        ),
        UniqueConstraint(
            "idempotency_key",
            name="uq_habit_logs_idempotency_key",
        ),
        CheckConstraint(
            "boolean_completion_date IS NULL OR "
            "(is_completed = TRUE AND boolean_completion_date = local_date)",
            name="valid_boolean_completion_date",
        ),
        Index(
            "ix_habit_logs_habit_id_local_date",
            "habit_id",
            "local_date",
        ),
    )
