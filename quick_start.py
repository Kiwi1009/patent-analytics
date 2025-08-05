#!/usr/bin/env python3
"""
Quick start script for patent analytics
"""

import os
import sys
import shutil
from pathlib import Path
from rich.console import Console
from rich.prompt import Confirm, Prompt

console = Console()


def setup_environment():
    """設定環境"""
    console.print("[bold blue]Setting up Patent Analytics Environment[/bold blue]")
    
    # 檢查Python版本
    if sys.version_info < (3, 8):
        console.print("[red]Python 3.8+ is required[/red]")
        return False
    
    # 安裝依賴
    console.print("[yellow]Installing dependencies...[/yellow]")
    try:
        import subprocess
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        console.print("[green]✓ Dependencies installed[/green]")
    except Exception as e:
        console.print(f"[red]Failed to install dependencies: {e}[/red]")
        return False
    
    # 建立環境變數檔案
    env_file = Path(".env")
    env_example = Path("config/env.example")
    
    if not env_file.exists() and env_example.exists():
        if Confirm.ask("Create .env file from template?"):
            shutil.copy(env_example, env_file)
            console.print("[green]✓ .env file created[/green]")
            console.print("[yellow]Please edit .env file to add your API keys[/yellow]")
    
    return True


def validate_config():
    """驗證配置"""
    console.print("[bold blue]Validating Configuration[/bold blue]")
    
    try:
        from app.cli import app
        import typer
        
        # 執行驗證命令
        result = typer.runner.run(app, ["validate"])
        return result.exit_code == 0
    except Exception as e:
        console.print(f"[red]Configuration validation failed: {e}[/red]")
        return False


def test_provider():
    """測試提供者連線"""
    console.print("[bold blue]Testing Provider Connection[/bold blue]")
    
    try:
        from app.cli import app
        import typer
        
        # 測試PatentsView連線
        result = typer.runner.run(app, ["test-provider", "--provider", "patentsview"])
        return result.exit_code == 0
    except Exception as e:
        console.print(f"[red]Provider test failed: {e}[/red]")
        return False


def run_sample_analysis():
    """執行範例分析"""
    console.print("[bold blue]Running Sample Analysis[/bold blue]")
    
    if not Confirm.ask("Run a sample analysis with PatentsView?"):
        return True
    
    try:
        from app.cli import app
        import typer
        
        # 執行範例分析
        result = typer.runner.run(app, [
            "run", 
            "--provider", "patentsview",
            "--config", "config/queries.yaml",
            "--out", "out/"
        ])
        
        if result.exit_code == 0:
            console.print("[green]✓ Sample analysis completed successfully![/green]")
            console.print("[yellow]Check the 'out/' directory for results[/yellow]")
            return True
        else:
            console.print("[red]Sample analysis failed[/red]")
            return False
            
    except Exception as e:
        console.print(f"[red]Sample analysis failed: {e}[/red]")
        return False


def main():
    """主函數"""
    console.print("[bold green]Patent Analytics Quick Start[/bold green]")
    console.print("=" * 50)
    
    # 設定環境
    if not setup_environment():
        console.print("[red]Setup failed. Please check the errors above.[/red]")
        return 1
    
    # 驗證配置
    if not validate_config():
        console.print("[red]Configuration validation failed.[/red]")
        return 1
    
    # 測試提供者
    if not test_provider():
        console.print("[yellow]Provider test failed. You may need to add API keys to .env file.[/yellow]")
    
    # 執行範例分析
    if not run_sample_analysis():
        console.print("[red]Sample analysis failed.[/red]")
        return 1
    
    console.print("\n[bold green]Quick start completed![/bold green]")
    console.print("\nNext steps:")
    console.print("1. Edit config/queries.yaml to customize your search")
    console.print("2. Add API keys to .env file if needed")
    console.print("3. Run: python -m app run --provider patentsview")
    
    return 0


if __name__ == "__main__":
    sys.exit(main()) 