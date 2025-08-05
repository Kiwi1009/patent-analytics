import logging
from pathlib import Path
from typing import List, Optional
from rich.console import Console
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn

from .config import ConfigManager
from .model import EffectResult, QueryRequest
from .query_builder import QueryBuilder
from .export import Exporter
from .providers import PatentsViewProvider, GooglePatentsProvider, EspacenetProvider
from .providers.google_patents import build_keyword_only_query, build_gp_url
from .providers.espacenet import build_smart_query


class PatentAnalyticsRunner:
    """專利分析執行器"""
    
    def __init__(self, config_path: str = "config/queries.yaml", output_dir: str = "out"):
        self.console = Console()
        self.config_manager = ConfigManager(config_path)
        self.exporter = Exporter(output_dir)
        self.setup_logging(output_dir)
    
    def setup_logging(self, output_dir: str):
        """設定日誌"""
        log_dir = Path(output_dir) / "logs"
        log_dir.mkdir(exist_ok=True)
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_dir / "patent_analytics.log", encoding='utf-8'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
    
    def get_provider(self, provider_name: str):
        """取得指定的資料提供者"""
        provider_config = self.config_manager.get_provider_config(provider_name)
        
        if provider_name == "patentsview":
            return PatentsViewProvider(provider_config)
        elif provider_name == "google_patents":
            return GooglePatentsProvider(provider_config)
        elif provider_name == "espacenet":
            return EspacenetProvider(provider_config)
        else:
            raise ValueError(f"Unsupported provider: {provider_name}")
    
    def run(self, provider_name: str = "patentsview", from_year: Optional[int] = None, 
            cpc_filter: Optional[str] = None) -> List[EffectResult]:
        """執行專利分析"""
        self.logger.info(f"Starting patent analytics with provider: {provider_name}")
        
        # 取得配置
        query_config = self.config_manager.get_query_config()
        provider = self.get_provider(provider_name)
        
        # 檢查提供者可用性
        if not provider.is_available():
            raise Exception(f"Provider {provider_name} is not available")
        
        # 處理參數覆蓋
        from_year = from_year or query_config.from_year
        default_cpcs = query_config.default_cpcs
        if cpc_filter:
            default_cpcs = [cpc.strip() for cpc in cpc_filter.split(",")]
        
        # 建構查詢
        queries = QueryBuilder.build_queries_for_effects(
            query_config.effects, from_year, default_cpcs
        )
        
        # 執行查詢
        results = []
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=self.console
        ) as progress:
            
            for effect in query_config.effects:
                task = progress.add_task(f"Processing {effect.title}...", total=None)
                
                try:
                    query = queries[effect.key]
                    
                    # 取得專利總數
                    total_count = provider.count(query)
                    
                    # 取得前10名權利人
                    assignees = provider.top_assignees(query, top_n=10)
                    
                    # 產生「Google Patents：關鍵字最小組」查詢（到頁面用左側勾 CPC/日期）
                    ai_term = getattr(effect.keywords, 'ai_core', 'artificial intelligence')
                    # 若 yaml 有 keywords.short 就用，否則 fallback 到 include 前 2~3 個詞
                    effect_short = getattr(effect.keywords, 'short', None) or effect.keywords.include[:3]
                    gp_keyword_only = build_keyword_only_query(ai_term, effect_short)
                    gp_keyword_url = build_gp_url(gp_keyword_only)

                    # 產生 Espacenet Smart search（含 CPC 與日期，可直接貼）
                    esp_query = build_smart_query(ai_term, effect_short, query.cpc, query.from_year)
                    
                    # 建立結果
                    result = EffectResult(
                        effect_key=effect.key,
                        effect_title=effect.title,
                        total_count=total_count,
                        assignees=assignees,
                        google_query=gp_keyword_only,
                        google_url=gp_keyword_url,
                        espacenet_query=esp_query
                    )
                    
                    self.logger.info(f"Completed {effect.title}: {total_count} patents, {len(assignees)} assignees")
                    
                except Exception as e:
                    self.logger.error(f"Error processing {effect.title}: {str(e)}")
                    
                    # 建立錯誤結果
                    result = EffectResult(
                        effect_key=effect.key,
                        effect_title=effect.title,
                        total_count=0,
                        assignees=[],
                        google_query="",
                        google_url="",
                        error_message=str(e)
                    )
                
                results.append(result)
                progress.update(task, completed=True)
        
        return results
    
    def display_results(self, results: List[EffectResult]):
        """在終端機顯示結果"""
        # 建立摘要表格
        summary_table = Table(title="Patent Analytics Summary")
        summary_table.add_column("Effect", style="cyan")
        summary_table.add_column("Total Patents", style="green")
        summary_table.add_column("Top Assignee", style="yellow")
        summary_table.add_column("Status", style="red")
        
        for result in results:
            if result.error_message:
                summary_table.add_row(
                    result.effect_title,
                    "0",
                    "ERROR",
                    "Failed"
                )
            else:
                top_assignee = result.assignees[0].assignee if result.assignees else "No data"
                summary_table.add_row(
                    result.effect_title,
                    str(result.total_count),
                    top_assignee,
                    "Success"
                )
        
        self.console.print(summary_table)
        
        # 顯示詳細結果
        for result in results:
            if not result.error_message and result.assignees:
                self.console.print(f"\n[bold cyan]{result.effect_title}[/bold cyan]")
                
                assignee_table = Table()
                assignee_table.add_column("Rank", style="dim")
                assignee_table.add_column("Assignee", style="cyan")
                assignee_table.add_column("Count", style="green")
                
                for assignee in result.assignees[:5]:  # 只顯示前5名
                    assignee_table.add_row(
                        str(assignee.rank),
                        assignee.assignee,
                        str(assignee.count)
                    )
                
                self.console.print(assignee_table)
    
    def export_results(self, results: List[EffectResult]):
        """匯出結果"""
        try:
            excel_path = self.exporter.to_excel(results)
            csv_path = self.exporter.to_csv(results)
            
            self.console.print(f"\n[green]Results exported successfully:[/green]")
            self.console.print(f"Excel: {excel_path}")
            self.console.print(f"CSV: {csv_path}")
            
        except Exception as e:
            self.logger.error(f"Export failed: {str(e)}")
            self.console.print(f"[red]Export failed: {str(e)}[/red]") 