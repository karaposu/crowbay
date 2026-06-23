# filepath: src/db/seed_proof.py

"""DEV ONLY: seed an uploaded KYC proof for a user WITHOUT the Telegram gateway.

The real upload path (POST /verification/proofs → ingest_proof) is built but gated on
PROOF_UPLOAD_ENABLED + the self-hosted Telegram gateway (the bot forwards a file from
the gateway's shared volume). This script writes the same encrypted UserProof from a
LOCAL file (or random bytes), so the operator extraction dashboard has data to work on
before the gateway is live.

Run from src/:
  python -m db.seed_proof --email jumper@x.com --proof-type government_id_photo --file /path/to/id.jpg
  python -m db.seed_proof --email jumper@x.com --proof-type selfie_video   # random bytes if no --file

Requires the reference proof types (run `make seed` first).
"""

import argparse
import hashlib

from db.engine import SessionLocal
from db.models import User
from db.models.verification import ProofType, UserProof
from services import blobstore
from services import verification as verification_service


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--email", required=True)
    parser.add_argument("--proof-type", default="government_id_photo")
    parser.add_argument("--file", help="local file for the proof bytes; random if omitted")
    args = parser.parse_args()

    if args.file:
        with open(args.file, "rb") as fh:
            data = fh.read()
    else:
        data = b"DEV-FAKE-PROOF-" + hashlib.sha256(args.email.encode()).digest()

    session = SessionLocal()
    try:
        user = session.query(User).filter(User.email == args.email.lower()).first()
        if user is None:
            raise SystemExit(f"User not found: {args.email}")
        pt = session.query(ProofType).filter(ProofType.proof_name == args.proof_type).first()
        if pt is None:
            raise SystemExit(f"Unknown proof type: {args.proof_type} (run `make seed` first)")

        verification_service.record_consent(session, user)  # consent precedes a proof
        locator = blobstore.store_proof_bytes(session, data)  # encrypted at rest
        proof = UserProof(
            user_id=user.id,
            proof_type_id=pt.id,
            status="uploaded",
            storage_backend=blobstore.ENCRYPTED_USER_PROOF,
            locator=locator,
            file_hash=hashlib.sha256(data).hexdigest(),
        )
        session.add(proof)
        session.flush()
        session.commit()
        print(
            f"Seeded proof #{proof.id} ({args.proof_type}, {len(data)} bytes) "
            f"for user {user.id} ({args.email})"
        )
    finally:
        session.close()


if __name__ == "__main__":
    main()
