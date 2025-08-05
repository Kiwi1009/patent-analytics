#!/usr/bin/env python3
"""
Demo script for patent analytics
"""

import sys
from pathlib import Path
from rich.console import Console
from rich.table import Table

# 添加專案根目錄到Python路徑
sys.path.insert(0, str(Path(__file__).parent))

from app.config import ConfigManager
from app.query_builder import QueryBuilder
from app.providers.google_patents import GooglePatentsProvider

console = Console()


def demo_config_loading():
    """演示配置載入"""
    console.print("[bold blue]Demo: Configuration Loading[/bold blue]")
    
    try:
        config_manager = ConfigManager("config/queries.yaml")
        query_config = config_manager.get_query_config()
        
        console.print(f"✓ Loaded configuration with {len(query_config.effects)} effects")
        
        # 顯示前3個功效項目
        table = Table(title="Sample Effects")
        table.add_column("Key", style="cyan")
        table.add_column("Title", style="green")
        table.add_column("Include Keywords", style="yellow")
        table.add_column("AI Keywords", style="magenta")
        
        for effect in query_config.effects[:3]:
            include_count = len(effect.keywords.include)
            ai_count = len(effect.keywords.ai)
            table.add_row(
                effect.key,
                effect.title,
                f"{include_count} keywords",
                f"{ai_count} keywords"
            )
        
        console.print(table)
        return True
        
    except Exception as e:
        console.print(f"[red]Failed to load configuration: {e}[/red]")
        return False


def demo_query_building():
    """演示查詢建構"""
    console.print("\n[bold blue]Demo: Query Building[/bold blue]")
    
    try:
        config_manager = ConfigManager("config/queries.yaml")
        query_config = config_manager.get_query_config()
        
        # 為第一個功效項目建構查詢
        effect = query_config.effects[0]
        query = QueryBuilder.build_query(effect, 2020, ["G05B", "G06F", "G06N"])
        
        console.print(f"✓ Built query for '{effect.title}'")
        console.print(f"  Keywords: {query.keywords}")
        console.print(f"  CPC: {query.cpc}")
        console.print(f"  From Year: {query.from_year}")
        
        return True
        
    except Exception as e:
        console.print(f"[red]Failed to build query: {e}[/red]")
        return False


def demo_google_patents_url():
    """演示Google Patents URL生成"""
    console.print("\n[bold blue]Demo: Google Patents URL Generation[/bold blue]")
    
    try:
        config_manager = ConfigManager("config/queries.yaml")
        query_config = config_manager.get_query_config()
        
        # 為第一個功效項目生成Google Patents URL
        effect = query_config.effects[0]
        query = QueryBuilder.build_query(effect, 2020, ["G05B", "G06F", "G06N"])
        
        google_provider = GooglePatentsProvider(None)
        url = google_provider.build_url(query)
        
        console.print(f"✓ Generated Google Patents URL for '{effect.title}'")
        console.print(f"  URL: {url}")
        
        return True
        
    except Exception as e:
        console.print(f"[red]Failed to generate Google Patents URL: {e}[/red]")
        return False


def main():
    """主函數"""
    console.print("[bold green]Patent Analytics Demo[/bold green]")
    console.print("=" * 50)
    
    # 檢查配置檔案是否存在
    if not Path("config/queries.yaml").exists():
        console.print("[red]Configuration file not found: config/queries.yaml[/red]")
        return 1
    
    # 執行演示
    success = True
    success &= demo_config_loading()
    success &= demo_query_building()
    success &= demo_google_patents_url()
    
    if success:
        console.print("\n[bold green]✓ All demos completed successfully![/bold green]")
        console.print("\nTo run full analysis:")
        console.print("python -m app run --provider patentsview --config config/queries.yaml --out out/")
    else:
        console.print("\n[red]Some demos failed. Please check the errors above.[/red]")
        return 1
    
    return 0


if __name__ == "__main__":
    sys.exit(main()) 