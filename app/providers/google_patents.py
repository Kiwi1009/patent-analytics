import urllib.parse
from typing import List
from ..model import QueryRequest, AssigneeResult
from .base import Provider


def build_query(effect_keywords: List[str], ai_keywords: List[str], cpcs: List[str], from_year: int) -> str:
    """建構Google Patents查詢字串"""
    # Google Patents 正確語法：
    # ( <效益關鍵字群> ) AND ( <AI關鍵字群> ) AND (CPC=G05B OR CPC=G06F ...) AND after:2020
    eff = "(" + " OR ".join(effect_keywords) + ")"
    ai = "(" + " OR ".join(ai_keywords) + ")" if ai_keywords else ""
    cpc = "(" + " OR ".join([f"CPC={c}" for c in cpcs]) + ")" if cpcs else ""
    parts = [p for p in [eff, ai, cpc, f"after:{from_year}"] if p]
    return " AND ".join(parts)


def build_url(query: str) -> str:
    """生成Google Patents查詢URL"""
    return "https://patents.google.com/?q=" + urllib.parse.quote(query)


class GooglePatentsProvider(Provider):
    """Google Patents URL生成器（僅供人工核對）"""
    
    def __init__(self, config):
        super().__init__(config)
        self.base_url = "https://patents.google.com"
    
    def is_available(self) -> bool:
        """Google Patents總是可用（僅生成URL）"""
        return True
    
    def count(self, query: QueryRequest) -> int:
        """不實作數據抓取，回傳0"""
        return 0
    
    def top_assignees(self, query: QueryRequest, top_n: int = 10) -> List[AssigneeResult]:
        """不實作數據抓取，回傳空列表"""
        return [] 