import urllib.parse
from typing import List
from ..model import QueryRequest, AssigneeResult
from .base import Provider


def build_keyword_only_query(ai_term: str, effect_terms: List[str]) -> str:
    """
    回傳給 Google Patents 的最小穩定查詢字串：只含 AI + 效益關鍵字
    使用方式：貼到 GP 搜尋框，進頁面後於左側 UI 勾選 CPC 與日期
    """
    ai = f"\"{ai_term}\"" if not (ai_term.startswith('"') and ai_term.endswith('"')) else ai_term
    # 只保留 1~3 個代表性詞，避免太長導致 GP 解析不穩
    effects = effect_terms[:3]
    effects = [f"\"{t}\"" if not (t.startswith('"') and t.endswith('"')) else t for t in effects]
    eff_block = " OR ".join(effects) if len(effects) > 1 else effects[0]
    # 空白在 GP = AND
    return f"{ai_term} {eff_block}"

def build_gp_url(q: str) -> str:
    return "https://patents.google.com/?q=" + urllib.parse.quote(q)

# 保留原有函數以維持向後相容性
def build_query(effect_keywords: List[str], ai_keywords: List[str], cpcs: List[str], from_year: int) -> str:
    eff = "(" + " OR ".join(effect_keywords) + ")"
    ai  = "(" + " OR ".join(ai_keywords)   + ")" if ai_keywords else ""
    cpc = "(" + " OR ".join([f"CPC={c}" for c in cpcs]) + ")" if cpcs else ""
    parts = [p for p in [eff, ai, cpc, f"after:{from_year}"] if p]
    return " AND ".join(parts)

def build_url(query: str) -> str:
    return "https://patents.google.com/?q=" + urllib.parse.quote(query)

class GooglePatentsProvider:
    """Google Patents Provider - 僅生成查詢URL，不進行數據抓取"""
    
    def __init__(self, config: dict):
        self.config = config
    
    def is_available(self) -> bool:
        """Google Patents 僅用於生成查詢URL，不需要API連線"""
        return True
    
    def count(self, query: dict) -> int:
        """Google Patents 不提供自動計數，返回0"""
        return 0
    
    def top_assignees(self, query: dict, top_n: int = 10) -> List[dict]:
        """Google Patents 不提供自動權利人統計，返回空列表"""
        return [] 