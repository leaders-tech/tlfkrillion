"""Install 200 themed questions. Use a new migration for future packs."""

from yoyo import step

from backend.db.question_pack import install_pack_v4

__depends__ = {"012_proof_questions"}
steps = [step(install_pack_v4)]
