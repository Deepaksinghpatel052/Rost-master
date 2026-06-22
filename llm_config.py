import json
import os

CONFIG_FILE = "llm_config.json"

# Default state: cloud (Claude) OFF rahega, Ollama (local) default use hoga
DEFAULT_CONFIG = {
    "cloud_enabled": False
}


def _read_config() -> dict:
    """Config file se current state padhta hai. File na ho to default bana deta hai."""
    if not os.path.exists(CONFIG_FILE):
        _write_config(DEFAULT_CONFIG)
        return DEFAULT_CONFIG.copy()

    with open(CONFIG_FILE, "r") as f:
        return json.load(f)


def _write_config(config: dict) -> None:
    """Config file mein state save karta hai"""
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=2)


def is_cloud_enabled() -> bool:
    """Check karta hai abhi cloud (Claude) ON hai ya OFF"""
    config = _read_config()
    return config.get("cloud_enabled", False)


def set_cloud_enabled(enabled: bool) -> None:
    """Cloud LLM ko ON/OFF karta hai"""
    config = _read_config()
    config["cloud_enabled"] = enabled
    _write_config(config)


def get_active_provider() -> str:
    """Batata hai abhi konsa provider active hai: 'cloud' ya 'local'"""
    return "cloud" if is_cloud_enabled() else "local"