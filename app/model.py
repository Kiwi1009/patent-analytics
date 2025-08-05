from typing import List, Dict, Optional
from pydantic import BaseModel, Field
from datetime import datetime


class Keywords(BaseModel):
    include: List[str] = Field(description="主要關鍵字列表")
    ai: Optional[List[str]] = Field(default=None, description="AI相關關鍵字列表")
    ai_core: Optional[str] = Field(default="artificial intelligence", description="核心AI關鍵字")
    short: Optional[List[str]] = Field(default=None, description="簡短關鍵字列表（用於Google Patents）")


class EffectItem(BaseModel):
    key: str = Field(description="功效項目唯一識別碼")
    title: str = Field(description="功效項目標題")
    keywords: Keywords = Field(description="關鍵字配置")
    cpcs: List[str] = Field(description="CPC分類代碼列表")


class QueryConfig(BaseModel):
    from_year: int = Field(description="起始年份")
    default_cpcs: List[str] = Field(description="預設CPC分類代碼")
    effects: List[EffectItem] = Field(description="功效項目列表")


class AssigneeResult(BaseModel):
    assignee: str = Field(description="權利人名稱")
    count: int = Field(description="專利件數")
    rank: int = Field(description="排名")


class EffectResult(BaseModel):
    effect_key: str = Field(description="功效項目識別碼")
    effect_title: str = Field(description="功效項目標題")
    total_count: int = Field(description="專利總數")
    assignees: List[AssigneeResult] = Field(description="前10名權利人")
    google_query: str = Field(description="Google Patents關鍵字查詢字串")
    google_url: str = Field(description="Google Patents關鍵字查詢URL")
    espacenet_query: Optional[str] = Field(default="", description="Espacenet Smart search查詢字串")
    error_message: Optional[str] = Field(default=None, description="錯誤訊息")


class QueryRequest(BaseModel):
    keywords: Dict[str, List[str]] = Field(description="查詢關鍵字")
    cpc: List[str] = Field(description="CPC分類代碼")
    from_year: int = Field(description="起始年份")


class ProviderConfig(BaseModel):
    name: str = Field(description="資料來源名稱")
    base_url: str = Field(description="API基礎URL")
    api_key: Optional[str] = Field(default=None, description="API金鑰")
    api_secret: Optional[str] = Field(default=None, description="API密鑰") 