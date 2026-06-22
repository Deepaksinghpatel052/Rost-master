import json
import os

CONFIG_FILE = "llm_config.json"

# Default state: cloud (Claude) is OFF, Ollama (local) is used by default
DEFAULT_CONFIG = {
    "cloud_enabled": False
}


def _read_config() -> dict:
    """Reads the current state from the config file. Creates default if missing."""
    if not os.path.exists(CONFIG_FILE):
        _write_config(DEFAULT_CONFIG)
        return DEFAULT_CONFIG.copy()

    with open(CONFIG_FILE, "r") as f:
        return json.load(f)


def _write_config(config: dict) -> None:
    """Writes the current state to the config file"""
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=2)


def is_cloud_enabled() -> bool:
    """Checks whether cloud (Claude) is currently ON or OFF"""
    config = _read_config()
    return config.get("cloud_enabled", False)


def set_cloud_enabled(enabled: bool) -> None:
    """Turns the cloud LLM ON/OFF"""
    config = _read_config()
    config["cloud_enabled"] = enabled
    _write_config(config)


def get_active_provider() -> str:
    """Returns which provider is currently active: 'cloud' or 'local'"""
    return "cloud" if is_cloud_enabled() else "local"