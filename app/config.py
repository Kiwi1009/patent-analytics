import os
import yaml
from pathlib import Path
from typing import Dict, Any
from dotenv import load_dotenv
from .model import QueryConfig, ProviderConfig


class ConfigManager:
    def __init__(self, config_path: str = "config/queries.yaml", env_path: str = ".env"):
        self.config_path = Path(config_path)
        self.env_path = Path(env_path)
        self._load_env()
        self._load_config()
    
    def _load_env(self):
        """載入環境變數"""
        if self.env_path.exists():
            load_dotenv(self.env_path)
    
    def _load_config(self):
        """載入YAML配置檔案"""
        if not self.config_path.exists():
            raise FileNotFoundError(f"Configuration file not found: {self.config_path}")
        
        with open(self.config_path, 'r', encoding='utf-8') as f:
            config_data = yaml.safe_load(f)
        
        self.query_config = QueryConfig(**config_data)
    
    def get_provider_config(self, provider_name: str) -> ProviderConfig:
        """根據提供者名稱獲取配置"""
        provider_configs = {
            "patentsview": ProviderConfig(
                name="patentsview",
                base_url=os.getenv("PATENTSVIEW_BASE", "https://api.patentsview.org"),
                api_key=os.getenv("PATENTSVIEW_API_KEY")
            ),
            "google_patents": ProviderConfig(
                name="google_patents",
                base_url="https://patents.google.com",
                api_key=None
            ),
            "espacenet": ProviderConfig(
                name="espacenet",
                base_url="https://worldwide.espacenet.com",
                api_key=None
            ),
            "epo_ops": ProviderConfig(
                name="epo_ops",
                base_url=os.getenv("EPO_OPS_BASE", "https://ops.epo.org"),
                api_key=os.getenv("EPO_OPS_KEY"),
                api_secret=os.getenv("EPO_OPS_SECRET")
            ),
            "lens": ProviderConfig(
                name="lens",
                base_url=os.getenv("LENS_API_BASE", "https://api.lens.org"),
                api_key=os.getenv("LENS_API_KEY")
            )
        }
        
        if provider_name not in provider_configs:
            raise ValueError(f"Unsupported provider: {provider_name}")
        
        return provider_configs[provider_name]
    
    def get_query_config(self) -> QueryConfig:
        """獲取查詢配置"""
        return self.query_config 