from abc import ABC, abstractmethod
from typing import List, Dict, Any
from ..model import QueryRequest, AssigneeResult


class Provider(ABC):
    """專利資料提供者抽象基礎類別"""
    
    def __init__(self, config):
        self.config = config
    
    @abstractmethod
    def count(self, query: QueryRequest) -> int:
        """
        取得專利總數
        
        Args:
            query: 查詢請求物件
            
        Returns:
            專利總數
        """
        pass
    
    @abstractmethod
    def top_assignees(self, query: QueryRequest, top_n: int = 10) -> List[AssigneeResult]:
        """
        取得前N名權利人統計
        
        Args:
            query: 查詢請求物件
            top_n: 回傳前N名，預設10名
            
        Returns:
            權利人結果列表，包含排名
        """
        pass
    
    @abstractmethod
    def is_available(self) -> bool:
        """
        檢查提供者是否可用
        
        Returns:
            是否可用
        """
        pass 