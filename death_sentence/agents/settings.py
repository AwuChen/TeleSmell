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
    openai_vision_model: str = os.getenv("OPENAI_VISION_MODEL", os.getenv("OPENAI_MODEL", "gpt-5"))
    scents_path: Path = Path(os.getenv("SCENTS_JSON_PATH", PROJECT_ROOT / "scent_classification.json"))
    cartridge_sets_path: Path = Path(
        os.getenv("CARTRIDGE_SETS_PATH", PROJECT_ROOT / "cartridge_sets.json")
    )
    prompts_dir: Path = PROJECT_ROOT / "agents" / "prompts"
    dialogue_log_dir: Path = Path(
        os.getenv("DIALOGUE_LOG_DIR", PROJECT_ROOT / "logs" / "dialogue")
    )
    dialogue_logging_enabled: bool = os.getenv("DIALOGUE_LOGGING", "true").lower() == "true"
    learned_examples_path: Path = Path(
        os.getenv("LEARNED_EXAMPLES_PATH", PROJECT_ROOT / "learned_examples.json")
    )
    learned_examples_enabled: bool = os.getenv("LEARNED_EXAMPLES_ENABLED", "true").lower() == "true"
    learned_examples_top_k: int = int(os.getenv("LEARNED_EXAMPLES_TOP_K", "3"))
    sequence_total_seconds: int = int(os.getenv("SEQUENCE_TOTAL_SECONDS", "30"))
    scent_duration_max: int = int(os.getenv("SCENT_DURATION_MAX", "15"))
    # Default 12 = full palette (no narrowing). Lower only when experimenting with pre-filter.
    descriptor_filter_top_k: int = int(os.getenv("DESCRIPTOR_FILTER_TOP_K", "12"))


settings = Settings()

