import pytest
from app.model import EffectItem, Keywords
from app.query_builder import QueryBuilder


class TestQueryBuilder:
    
    def test_build_query_basic(self):
        """測試基本查詢建構"""
        effect = EffectItem(
            key="test_effect",
            title="Test Effect",
            keywords=Keywords(
                include=["keyword1", "keyword2"],
                ai=["AI", "machine learning"]
            ),
            cpcs=["G05B", "G06F"]
        )
        
        query = QueryBuilder.build_query(effect, 2020, ["G05B", "G06F", "G06N"])
        
        assert query.keywords["include"] == ["keyword1", "keyword2"]
        assert query.keywords["ai"] == ["AI", "machine learning"]
        assert query.cpc == ["G05B", "G06F"]
        assert query.from_year == 2020
    
    def test_build_query_no_cpcs(self):
        """測試沒有指定CPC時使用預設CPC"""
        effect = EffectItem(
            key="test_effect",
            title="Test Effect",
            keywords=Keywords(
                include=["keyword1"],
                ai=["AI"]
            ),
            cpcs=[]
        )
        
        query = QueryBuilder.build_query(effect, 2020, ["G05B", "G06F", "G06N"])
        
        assert query.cpc == ["G05B", "G06F", "G06N"]
    
    def test_build_query_empty_keywords(self):
        """測試空關鍵字處理"""
        effect = EffectItem(
            key="test_effect",
            title="Test Effect",
            keywords=Keywords(
                include=[],
                ai=[]
            ),
            cpcs=["G05B"]
        )
        
        query = QueryBuilder.build_query(effect, 2020, ["G05B", "G06F", "G06N"])
        
        assert query.keywords == {}
        assert query.cpc == ["G05B"]
    
    def test_build_queries_for_effects(self):
        """測試為多個功效項目建構查詢"""
        effects = [
            EffectItem(
                key="effect1",
                title="Effect 1",
                keywords=Keywords(include=["kw1"], ai=["AI1"]),
                cpcs=["G05B"]
            ),
            EffectItem(
                key="effect2",
                title="Effect 2",
                keywords=Keywords(include=["kw2"], ai=["AI2"]),
                cpcs=["G06F"]
            )
        ]
        
        queries = QueryBuilder.build_queries_for_effects(effects, 2020, ["G05B", "G06F", "G06N"])
        
        assert len(queries) == 2
        assert "effect1" in queries
        assert "effect2" in queries
        assert queries["effect1"].cpc == ["G05B"]
        assert queries["effect2"].cpc == ["G06F"] 