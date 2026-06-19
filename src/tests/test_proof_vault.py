# filepath: src/tests/test_proof_vault.py

import pytest

from db.models.verification import UserProofBlob
from services import blobstore
from services.blobstore import BlobError


def test_store_then_read_roundtrips_plaintext(db_session):
    data = b"fake-government-id-photo-bytes"
    locator = blobstore.store_proof_bytes(db_session, data)
    assert blobstore.read_proof_bytes(db_session, locator) == data


def test_bytes_at_rest_are_encrypted(db_session):
    # The whole point of the encryptable blob layer: at rest it's ciphertext.
    data = b"sensitive identity document content"
    locator = blobstore.store_proof_bytes(db_session, data)
    stored = db_session.get(UserProofBlob, locator).data
    assert stored != data
    assert b"sensitive" not in stored  # plaintext not visible at rest


def test_delete_erases(db_session):
    locator = blobstore.store_proof_bytes(db_session, b"x")
    blobstore.delete_proof_bytes(db_session, locator)
    with pytest.raises(BlobError):
        blobstore.read_proof_bytes(db_session, locator)


def test_delete_is_idempotent(db_session):
    blobstore.delete_proof_bytes(db_session, "no-such-locator")  # no raise


def test_read_missing_raises(db_session):
    with pytest.raises(BlobError):
        blobstore.read_proof_bytes(db_session, "deadbeef")


def test_two_stores_get_distinct_locators(db_session):
    a = blobstore.store_proof_bytes(db_session, b"one")
    b = blobstore.store_proof_bytes(db_session, b"two")
    assert a != b
    assert blobstore.read_proof_bytes(db_session, a) == b"one"
    assert blobstore.read_proof_bytes(db_session, b) == b"two"
