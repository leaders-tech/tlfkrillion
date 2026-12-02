"""Install the mathematics proof-method prompt. Add future prompts in new migrations."""

from yoyo import step

from backend.db.question_pack import install_pack_v3

__depends__ = {"011_admin_cosmetics"}
steps = [step(install_pack_v3)]
