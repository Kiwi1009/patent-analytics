from typing import Dict, List
from .model import QueryRequest, EffectItem


class QueryBuilder:
    """查詢建構器，將配置轉換為查詢請求"""
    
    @staticmethod
    def build_query(effect: EffectItem, from_year: int, default_cpcs: List[str]) -> QueryRequest:
        """
        建構查詢請求物件
        
        Args:
            effect: 功效項目
            from_year: 起始年份
            default_cpcs: 預設CPC分類代碼
            
        Returns:
            查詢請求物件
        """
        # 使用功效項目的CPC，如果沒有則使用預設CPC
        cpcs = effect.cpcs if effect.cpcs else default_cpcs
        
        # 組合關鍵字
        keywords = {}
        if effect.keywords.include:
            keywords["include"] = effect.keywords.include
        if effect.keywords.ai:
            keywords["ai"] = effect.keywords.ai
        
        return QueryRequest(
            keywords=keywords,
            cpc=cpcs,
            from_year=from_year
        )
    
    @staticmethod
    def build_queries_for_effects(effects: List[EffectItem], from_year: int, default_cpcs: List[str]) -> Dict[str, QueryRequest]:
        """
        為所有功效項目建構查詢請求
        
        Args:
            effects: 功效項目列表
            from_year: 起始年份
            default_cpcs: 預設CPC分類代碼
            
        Returns:
            功效項目識別碼到查詢請求的映射
        """
        queries = {}
        for effect in effects:
            queries[effect.key] = QueryBuilder.build_query(effect, from_year, default_cpcs)
        return queries 