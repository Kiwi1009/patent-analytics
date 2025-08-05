#!/usr/bin/env python3
"""
Installation script for patent analytics
"""

import sys
import subprocess
import shutil
from pathlib import Path
from rich.console import Console

console = Console()


def check_python_version():
    """檢查Python版本"""
    if sys.version_info < (3, 8):
        console.print("[red]Python 3.8+ is required[/red]")
        return False
    console.print(f"[green]✓ Python {sys.version_info.major}.{sys.version_info.minor} detected[/green]")
    return True


def install_dependencies():
    """安裝依賴套件"""
    console.print("[yellow]Installing dependencies...[/yellow]")
    
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ])
        console.print("[green]✓ Dependencies installed successfully[/green]")
        return True
    except subprocess.CalledProcessError as e:
        console.print(f"[red]Failed to install dependencies: {e}[/red]")
        return False


def create_output_directory():
    """建立輸出目錄"""
    out_dir = Path("out")
    out_dir.mkdir(exist_ok=True)
    console.print("[green]✓ Output directory created[/green]")
    return True


def setup_environment_file():
    """設定環境變數檔案"""
    env_file = Path(".env")
    env_example = Path("config/env.example")
    
    if not env_file.exists() and env_example.exists():
        shutil.copy(env_example, env_file)
        console.print("[green]✓ .env file created from template[/green]")
        console.print("[yellow]Please edit .env file to add your API keys[/yellow]")
    elif env_file.exists():
        console.print("[green]✓ .env file already exists[/green]")
    else:
        console.print("[yellow]No .env template found[/yellow]")
    
    return True


def run_basic_tests():
    """執行基本測試"""
    console.print("[yellow]Running basic tests...[/yellow]")
    
    try:
        # 測試配置載入
        sys.path.insert(0, str(Path(__file__).parent))
        from app.config import ConfigManager
        
        config_manager = ConfigManager("config/queries.yaml")
        query_config = config_manager.get_query_config()
        
        console.print(f"[green]✓ Configuration loaded: {len(query_config.effects)} effects[/green]")
        return True
        
    except Exception as e:
        console.print(f"[red]Basic test failed: {e}[/red]")
        return False


def main():
    """主函數"""
    console.print("[bold green]Patent Analytics Installation[/bold green]")
    console.print("=" * 50)
    
    # 檢查Python版本
    if not check_python_version():
        return 1
    
    # 安裝依賴
    if not install_dependencies():
        return 1
    
    # 建立輸出目錄
    if not create_output_directory():
        return 1
    
    # 設定環境檔案
    if not setup_environment_file():
        return 1
    
    # 執行基本測試
    if not run_basic_tests():
        return 1
    
    console.print("\n[bold green]✓ Installation completed successfully![/bold green]")
    console.print("\nNext steps:")
    console.print("1. Edit .env file to add API keys (optional)")
    console.print("2. Run demo: python demo.py")
    console.print("3. Run analysis: python -m app run --provider patentsview")
    
    return 0


if __name__ == "__main__":
    sys.exit(main()) 