import uuid
from datetime import date
from decimal import Decimal

from sqlalchemy import (
    Boolean,
    Date,
    ForeignKey,
    Index,
    Numeric,
    String,
    Text,
    CheckConstraint,
    UniqueConstraint
)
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
        String(150),
        nullable=False,
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    tracking_type: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
    )

    target_value: Mapped[Decimal | None] = mapped_column(
        Numeric(12, 2),
        nullable=True,
    )

    unit: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True,
    )

    icon: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )

    colour: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True,
    )

    reminder_enabled: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False,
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

    schedule_versions: Mapped[list["HabitScheduleVersion"]] = relationship(
        back_populates="habit",
        cascade="all, delete-orphan",
        order_by="HabitScheduleVersion.effective_from",
    )

    logs: Mapped[list["HabitLog"]] = relationship(
        back_populates="habit",
    )


class HabitScheduleVersion(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "habit_schedule_versions"

    habit_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("habits.id", ondelete="CASCADE"),
        nullable=False,
    )

    effective_from: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    effective_to: Mapped[date | None] = mapped_column(
        Date,
        nullable=True,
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


class HabitScheduleDay(UUIDPrimaryKeyMixin, Base):
    __tablename__ = "habit_schedule_days"

    schedule_version_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("habit_schedule_versions.id", ondelete="CASCADE"),
        nullable=False,
    )

    weekday: Mapped[int] = mapped_column(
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
            "weekday >= 0 AND weekday <= 6",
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

    schedule_version: Mapped["HabitScheduleVersion"] = relationship(
        back_populates="exceptions",
    )

    __table_args__ = (
        UniqueConstraint(
            "schedule_version_id",
            "exception_date",
            name="uq_habit_schedule_exception_version_date",
        ),
    )


class HabitLog(UUIDPrimaryKeyMixin, Base):
    __tablename__ = "habit_logs"

    habit_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("habits.id", ondelete="RESTRICT"),
        nullable=False,
    )

    log_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    value: Mapped[Decimal | None] = mapped_column(
        Numeric(12, 2),
        nullable=True,
    )

    is_completed: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False,
    )

    habit: Mapped["Habit"] = relationship(
        back_populates="logs",
    )

    __table_args__ = (
        Index(
            "ix_habit_logs_habit_id_log_date",
            "habit_id",
            "log_date",
        ),
    )