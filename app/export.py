import pandas as pd
from pathlib import Path
from typing import List
from .model import EffectResult


class Exporter:
    """結果匯出器"""
    
    def __init__(self, output_dir: str = "out"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
    
    def to_excel(self, results: List[EffectResult], filename: str = "results.xlsx"):
        """匯出為Excel檔案，每個功效項目一個工作表"""
        excel_path = self.output_dir / filename
        
        with pd.ExcelWriter(excel_path, engine='openpyxl') as writer:
            # 為每個功效項目建立工作表
            for result in results:
                if result.error_message:
                    # 如果有錯誤，建立包含錯誤訊息的工作表
                    df = pd.DataFrame({
                        'effect_key': [result.effect_key],
                        'effect_title': [result.effect_title],
                        'total_count': [0],
                        'error_message': [result.error_message],
                        'google_url': [result.google_url]
                    })
                else:
                    # 正常結果，建立包含權利人統計的工作表
                    data = []
                    for assignee in result.assignees:
                                            data.append({
                        'effect_key': result.effect_key,
                        'effect_title': result.effect_title,
                        'total_count': result.total_count,
                        'rank': assignee.rank,
                        'assignee': assignee.assignee,
                        'count': assignee.count,
                        'google_query': result.google_query,
                        'google_url': result.google_url,
                        'espacenet_query': result.espacenet_query
                    })
                    
                    if not data:
                        # 沒有權利人數據，建立基本工作表
                        data = [{
                            'effect_key': result.effect_key,
                            'effect_title': result.effect_title,
                            'total_count': result.total_count,
                            'rank': 0,
                            'assignee': 'No data',
                            'count': 0,
                            'google_query': result.google_query,
                            'google_url': result.google_url,
                            'espacenet_query': result.espacenet_query
                        }]
                    
                    df = pd.DataFrame(data)
                
                # 寫入工作表，使用功效項目標題作為工作表名稱
                sheet_name = result.effect_title[:31]  # Excel工作表名稱限制31字元
                df.to_excel(writer, sheet_name=sheet_name, index=False)
        
        return excel_path
    
    def to_csv(self, results: List[EffectResult], filename: str = "results.csv"):
        """匯出為CSV檔案，包含所有功效項目的彙整資料"""
        csv_path = self.output_dir / filename
        
        all_data = []
        for result in results:
            if result.error_message:
                # 錯誤情況
                all_data.append({
                    'effect_key': result.effect_key,
                    'effect_title': result.effect_title,
                    'total_count': 0,
                    'rank': 0,
                    'assignee': 'ERROR',
                    'count': 0,
                    'google_query': result.google_query,
                    'google_url': result.google_url,
                    'espacenet_query': result.espacenet_query,
                    'error_message': result.error_message
                })
            else:
                # 正常情況
                for assignee in result.assignees:
                    all_data.append({
                        'effect_key': result.effect_key,
                        'effect_title': result.effect_title,
                        'total_count': result.total_count,
                        'rank': assignee.rank,
                        'assignee': assignee.assignee,
                        'count': assignee.count,
                        'google_query': result.google_query,
                        'google_url': result.google_url,
                        'espacenet_query': result.espacenet_query,
                        'error_message': ''
                    })
        
        df = pd.DataFrame(all_data)
        df.to_csv(csv_path, index=False, encoding='utf-8-sig')
        
        return csv_path 