import uuid

from sqlalchemy import Boolean, ForeignKey, String
from sqlalchemy.types import Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.app.models.base import Base, TimestampMixin, UUIDPrimaryKeyMixin


class OwnerProfile(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "owner_profiles"

    display_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
    )

    settings: Mapped["AppSettings"] = relationship(
        back_populates="owner",
        uselist=False,
        cascade="all, delete-orphan",
    )


class AppSettings(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "app_settings"

    owner_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("owner_profiles.id", ondelete="CASCADE"),
        nullable=False,
        unique=True,
    )

    timezone: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        default="Asia/Kolkata",
    )

    week_start: Mapped[str] = mapped_column(
        String(10),
        nullable=False,
        default="monday",
    )

    locale: Mapped[str] = mapped_column(
        String(10),
        nullable=False,
        default="en-IN",
    )

    theme: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        default="light",
    )

    reduced_motion: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False,
    )

    owner: Mapped["OwnerProfile"] = relationship(
        back_populates="settings",
    )

    
