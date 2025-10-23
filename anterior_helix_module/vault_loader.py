"""
Vault loader for loading seed, a priori, and a posteriori vaults.
"""

import json
import os
from typing import Dict, Any, Optional
from pathlib import Path

class VaultLoader:
    """
    Loads and manages various vaults for the reasoning system.
    """
    def __init__(self, config_path: str = "config.json"):
        self.config_path = Path(config_path)
        self.config = self._load_config()
        self.vaults: Dict[str, Any] = {}

    def _load_config(self) -> Dict[str, Any]:
        """Load configuration file."""
        if self.config_path.exists():
            with open(self.config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {
            "reflection_vault_path": "anterior_reflection_vault.json",
            "seed_vault_path": "seed_vault.json",
            "a_priori_vault_path": "a_priori_vault.json",
            "a_posteriori_vault_path": "a_posteriori_vault.json"
        }

    def load_reflection_vault(self) -> Dict[str, Any]:
        """Load historical decision vault."""
        return self._load_vault(self.config.get("reflection_vault_path", "anterior_reflection_vault.json"))

    def load_seed_vault(self) -> Dict[str, Any]:
        """Load seed knowledge vault."""
        return self._load_vault(self.config.get("seed_vault_path", "seed_vault.json"))

    def load_a_priori_vault(self) -> Dict[str, Any]:
        """Load a priori knowledge vault."""
        return self._load_vault(self.config.get("a_priori_vault_path", "a_priori_vault.json"))

    def load_a_posteriori_vault(self) -> Dict[str, Any]:
        """Load a posteriori knowledge vault."""
        return self._load_vault(self.config.get("a_posteriori_vault_path", "a_posteriori_vault.json"))

    def _load_vault(self, path: str) -> Dict[str, Any]:
        """Load a vault from JSON file."""
        vault_path = Path(path)
        if vault_path.exists():
            try:
                with open(vault_path, 'r', encoding='utf-8') as f:
                    vault = json.load(f)
                    print(f"✅ Loaded vault: {path} with {len(vault)} entries")
                    return vault
            except Exception as e:
                print(f"⚠️ Failed to load vault {path}: {e}")
        else:
            print(f"ℹ️ Vault not found: {path}, using empty vault")
        return {}

    def save_vault(self, path: str, data: Dict[str, Any]) -> None:
        """Save vault data to JSON file."""
        try:
            with open(path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            print(f"💾 Saved vault: {path}")
        except Exception as e:
            print(f"❌ Failed to save vault {path}: {e}")