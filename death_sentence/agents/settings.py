from __future__ import annotations

import os
from pathlib import Path
from dotenv import load_dotenv

REPO_ROOT = Path(__file__).resolve().parents[2]
PROJECT_ROOT = Path(__file__).resolve().parents[1]

load_dotenv(REPO_ROOT / ".env")


class Settings:
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    openai_model: str = os.getenv("OPENAI_MODEL", "gpt-5")
    scents_path: Path = Path(os.getenv("SCENTS_JSON_PATH", PROJECT_ROOT / "scent_classification.json"))
    cartridge_sets_path: Path = Path(
        os.getenv("CARTRIDGE_SETS_PATH", PROJECT_ROOT / "cartridge_sets.json")
    )
    cartridge_state_path: Path = Path(
        os.getenv("CARTRIDGE_STATE_PATH", PROJECT_ROOT / "cartridge_state.json")
    )
    prompts_dir: Path = PROJECT_ROOT / "agents" / "prompts"
    dialogue_log_dir: Path = Path(
        os.getenv("DIALOGUE_LOG_DIR", PROJECT_ROOT / "logs" / "dialogue")
    )
    dialogue_logging_enabled: bool = os.getenv("DIALOGUE_LOGGING", "true").lower() == "true"


settings = Settings()

