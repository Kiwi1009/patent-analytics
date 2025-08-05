import typer
from pathlib import Path
from typing import Optional
from rich.console import Console
from rich import print as rprint

from .runner import PatentAnalyticsRunner

app = typer.Typer(help="AI-Driven Patent Retrieval & Assignee Analytics")
console = Console()


@app.command()
def run(
    provider: str = typer.Option("patentsview", "--provider", "-p", 
                                help="Data provider: patentsview, epo_ops, lens, google_patents"),
    config: str = typer.Option("config/queries.yaml", "--config", "-c", 
                              help="Path to queries configuration file"),
    out: str = typer.Option("out/", "--out", "-o", 
                           help="Output directory"),
    from_year: Optional[int] = typer.Option(None, "--from-year", "-y", 
                                           help="Override from_year in config"),
    cpc: Optional[str] = typer.Option(None, "--cpc", 
                                     help="Override CPC codes (comma-separated, e.g., G05B,G06F,G06N)")
):
    """
    Run patent analytics with specified configuration.
    
    Example:
        python -m app run --provider patentsview --config config/queries.yaml --out out/
    """
    try:
        # 檢查配置檔案是否存在
        if not Path(config).exists():
            console.print(f"[red]Configuration file not found: {config}[/red]")
            raise typer.Exit(1)
        
        # 建立執行器
        runner = PatentAnalyticsRunner(config_path=config, output_dir=out)
        
        # 執行分析
        console.print(f"[bold blue]Starting patent analytics with provider: {provider}[/bold blue]")
        results = runner.run(provider_name=provider, from_year=from_year, cpc_filter=cpc)
        
        # 顯示結果
        runner.display_results(results)
        
        # 匯出結果
        runner.export_results(results)
        
        console.print(f"\n[bold green]Analysis completed successfully![/bold green]")
        
    except Exception as e:
        console.print(f"[red]Error: {str(e)}[/red]")
        raise typer.Exit(1)


@app.command()
def validate(
    config: str = typer.Option("config/queries.yaml", "--config", "-c", 
                              help="Path to queries configuration file")
):
    """
    Validate configuration file without running analysis.
    """
    try:
        from .config import ConfigManager
        
        console.print(f"[blue]Validating configuration file: {config}[/blue]")
        
        config_manager = ConfigManager(config)
        query_config = config_manager.get_query_config()
        
        console.print(f"[green]✓ Configuration is valid[/green]")
        console.print(f"  - From year: {query_config.from_year}")
        console.print(f"  - Default CPCs: {', '.join(query_config.default_cpcs)}")
        console.print(f"  - Effects: {len(query_config.effects)}")
        
        for effect in query_config.effects:
            console.print(f"    - {effect.title} ({effect.key})")
            console.print(f"      Include keywords: {len(effect.keywords.include)}")
            console.print(f"      AI keywords: {len(effect.keywords.ai)}")
            console.print(f"      CPCs: {', '.join(effect.cpcs) if effect.cpcs else 'default'}")
        
    except Exception as e:
        console.print(f"[red]Configuration validation failed: {str(e)}[/red]")
        raise typer.Exit(1)


@app.command()
def test_provider(
    provider: str = typer.Option("patentsview", "--provider", "-p", 
                                help="Data provider to test"),
    config: str = typer.Option("config/queries.yaml", "--config", "-c", 
                              help="Path to queries configuration file")
):
    """
    Test if a provider is available and working.
    """
    try:
        from .config import ConfigManager
        from .providers import PatentsViewProvider, GooglePatentsProvider
        
        console.print(f"[blue]Testing provider: {provider}[/blue]")
        
        config_manager = ConfigManager(config)
        provider_config = config_manager.get_provider_config(provider)
        
        if provider == "patentsview":
            test_provider = PatentsViewProvider(provider_config)
        elif provider == "google_patents":
            test_provider = GooglePatentsProvider(provider_config)
        elif provider == "google-patents":
            test_provider = GooglePatentsProvider(provider_config)
        else:
            console.print(f"[red]Unsupported provider: {provider}[/red]")
            raise typer.Exit(1)
        
        if test_provider.is_available():
            console.print(f"[green]✓ Provider {provider} is available[/green]")
        else:
            console.print(f"[red]✗ Provider {provider} is not available[/red]")
            raise typer.Exit(1)
        
    except Exception as e:
        console.print(f"[red]Provider test failed: {str(e)}[/red]")
        raise typer.Exit(1)


if __name__ == "__main__":
    app() 