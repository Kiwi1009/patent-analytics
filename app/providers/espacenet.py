def build_smart_query(ai_term: str, effect_terms: list[str], cpcs: list[str], from_year: int = 2020) -> str:
    """
    產生 Espacenet Smart search 字串（可直接貼到 Espacenet 的 Smart search，一次帶 AI/效益/CPC/日期）
    """
    ai = f"\"{ai_term}\"" if not (ai_term.startswith('"') and ai_term.endswith('"')) else ai_term
    effects = effect_terms[:5]  # Smart search 可比 GP 放稍多一點
    effects = [f"\"{t}\"" if not (t.startswith('"') and t.endswith('"')) else t for t in effects]
    eff_block = " OR ".join(effects) if len(effects) > 1 else effects[0]
    cpc_block = " OR ".join([f"cpc={c}" for c in cpcs]) if cpcs else ""
    # pd>=YYYYMMDD
    return f"({ai}) AND ({eff_block}) AND ({cpc_block}) AND pd>={from_year}0101"

class EspacenetProvider:
    """Espacenet Provider - 僅生成Smart search查詢字串，不進行數據抓取"""
    
    def __init__(self, config: dict):
        self.config = config
    
    def is_available(self) -> bool:
        """Espacenet 僅用於生成查詢字串，不需要API連線"""
        return True
    
    def count(self, query: dict) -> int:
        """Espacenet 不提供自動計數，返回0"""
        return 0
    
    def top_assignees(self, query: dict, top_n: int = 10) -> list[dict]:
        """Espacenet 不提供自動權利人統計，返回空列表"""
        return [] 