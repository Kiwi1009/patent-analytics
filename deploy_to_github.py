#!/usr/bin/env python3
"""
GitHub部署腳本
自動化將專案上傳到GitHub的流程
"""

import os
import subprocess
import sys
from pathlib import Path

def run_command(command, cwd=None):
    """執行命令並返回結果"""
    try:
        result = subprocess.run(
            command, 
            shell=True, 
            cwd=cwd, 
            capture_output=True, 
            text=True, 
            check=True
        )
        print(f"✅ {command}")
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"❌ {command}")
        print(f"錯誤: {e.stderr}")
        return None

def check_git_status():
    """檢查Git狀態"""
    print("🔍 檢查Git狀態...")
    
    # 檢查是否在Git倉庫中
    if not run_command("git status"):
        print("❌ 當前目錄不是Git倉庫")
        return False
    
    # 檢查是否有未提交的變更
    status = run_command("git status --porcelain")
    if status and status.strip():
        print("⚠️  發現未提交的變更:")
        print(status)
        return False
    
    return True

def setup_git():
    """設定Git配置"""
    print("🔧 設定Git配置...")
    
    # 設定用戶名和郵箱（如果未設定）
    if not run_command("git config user.name"):
        name = input("請輸入您的GitHub用戶名: ")
        run_command(f'git config user.name "{name}"')
    
    if not run_command("git config user.email"):
        email = input("請輸入您的GitHub郵箱: ")
        run_command(f'git config user.email "{email}"')

def create_github_repo():
    """建立GitHub倉庫"""
    print("🚀 建立GitHub倉庫...")
    
    repo_name = input("請輸入GitHub倉庫名稱 (預設: patent-analytics): ").strip()
    if not repo_name:
        repo_name = "patent-analytics"
    
    description = input("請輸入倉庫描述 (可選): ").strip()
    
    # 使用GitHub CLI建立倉庫
    if run_command("gh --version"):
        cmd = f'gh repo create {repo_name} --public'
        if description:
            cmd += f' --description "{description}"'
        
        if run_command(cmd):
            print(f"✅ GitHub倉庫建立成功: https://github.com/{run_command('gh api user --jq .login').strip()}/{repo_name}")
            return repo_name
    else:
        print("⚠️  GitHub CLI未安裝，請手動建立倉庫")
        print(f"請在GitHub上建立倉庫: {repo_name}")
        return repo_name
    
    return None

def push_to_github(repo_name):
    """推送到GitHub"""
    print("📤 推送到GitHub...")
    
    # 添加遠端倉庫
    username = run_command('gh api user --jq .login').strip()
    remote_url = f"https://github.com/{username}/{repo_name}.git"
    
    if not run_command(f"git remote add origin {remote_url}"):
        print("⚠️  遠端倉庫可能已存在")
    
    # 推送到GitHub
    if run_command("git push -u origin main"):
        print(f"✅ 成功推送到GitHub: https://github.com/{username}/{repo_name}")
        return True
    
    return False

def main():
    """主函數"""
    print("🎯 專利分析工具 - GitHub部署腳本")
    print("=" * 50)
    
    # 檢查當前目錄
    current_dir = Path.cwd()
    if not (current_dir / "app").exists():
        print("❌ 請在專案根目錄執行此腳本")
        sys.exit(1)
    
    print(f"📁 當前目錄: {current_dir}")
    
    # 檢查Git狀態
    if not check_git_status():
        print("❌ Git狀態檢查失敗")
        sys.exit(1)
    
    # 設定Git
    setup_git()
    
    # 建立GitHub倉庫
    repo_name = create_github_repo()
    if not repo_name:
        print("❌ 無法建立GitHub倉庫")
        sys.exit(1)
    
    # 推送到GitHub
    if push_to_github(repo_name):
        print("\n🎉 部署完成！")
        print(f"📖 查看您的專案: https://github.com/{run_command('gh api user --jq .login').strip()}/{repo_name}")
        print("\n📝 下一步:")
        print("1. 在GitHub上設定倉庫描述")
        print("2. 添加Topics標籤")
        print("3. 設定GitHub Pages (可選)")
        print("4. 邀請協作者 (可選)")
    else:
        print("❌ 推送到GitHub失敗")
        sys.exit(1)

if __name__ == "__main__":
    main() 