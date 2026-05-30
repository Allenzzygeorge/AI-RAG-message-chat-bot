from app.models.enums import FileKind
from app.services.file_classifier import classify_file_kind, sanitize_filename


def test_classifies_supported_file_types() -> None:
    assert classify_file_kind("report.pdf", "application/pdf") == FileKind.DOCUMENT
    assert classify_file_kind("scan.png", "image/png") == FileKind.IMAGE
    assert classify_file_kind("voice.m4a", "audio/mp4") == FileKind.AUDIO


def test_unknown_file_type_is_explicit() -> None:
    assert classify_file_kind("archive.zip", "application/zip") == FileKind.UNKNOWN


def test_sanitize_filename_keeps_storage_keys_predictable() -> None:
    assert sanitize_filename("lab report #1.pdf") == "lab_report__1.pdf"
