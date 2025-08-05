# AI-Driven Patent Retrieval & Assignee Analytics Tool

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen.svg)]()

一個基於功效魚骨圖關鍵字的AI驅動專利檢索與權利人統計工具，支援多種專利資料來源，提供準確的專利統計和Google Patents查詢字串。

## 🌟 主要特色

- **功效導向查詢**：基於9大功效類別的專利檢索
- **多資料來源支援**：PatentsView API、EPO OPS、Lens.org
- **Google Patents整合**：生成正確的查詢字串供人工驗證
- **權利人統計**：Top 10權利人專利數量分析
- **多格式輸出**：Excel（多工作表）、CSV（彙整）
- **無瀏覽器依賴**：純API驅動，穩定可靠
- **模擬模式**：API不可用時自動切換到模擬數據

## 📊 功效類別

1. **生產效率** (Production Efficiency)
2. **勞動成本降低** (Labor Cost Reduction)
3. **錯誤減少** (Error Reduction)
4. **品質改善** (Quality Improvement)
5. **生產靈活性與客製化** (Production Flexibility & Customization)
6. **創新加速** (Innovation Acceleration)
7. **知識管理** (Knowledge Management)
8. **安全與風險緩解** (Safety and Risk Mitigation)
9. **能源與資源優化** (Energy and Resource Optimization)

## 🚀 快速開始

### 安裝

```bash
# 克隆專案
git clone https://github.com/yourusername/patent-analytics.git
cd patent-analytics

# 安裝依賴
pip install -r requirements.txt

# 或使用自動安裝腳本
python install.py
```

### 基本使用

```bash
# 執行完整分析
python -m app run --provider patentsview --config config/queries.yaml --out out/

# 驗證配置
python -m app validate

# 測試提供者
python -m app test-provider --provider google_patents
```

## 📁 專案結構

```
patent-analytics/
├── app/                    # 主要應用程式
│   ├── __init__.py
│   ├── cli.py             # 命令列介面
│   ├── config.py          # 配置管理
│   ├── model.py           # 資料模型
│   ├── runner.py          # 執行引擎
│   ├── export.py          # 輸出處理
│   ├── query_builder.py   # 查詢建構器
│   └── providers/         # 資料來源提供者
│       ├── __init__.py
│       ├── base.py        # 抽象基類
│       ├── patentsview.py # PatentsView API
│       └── google_patents.py # Google Patents
├── config/                # 配置檔案
│   ├── queries.yaml       # 查詢配置
│   └── .env.example       # 環境變數範例
├── tests/                 # 測試檔案
├── out/                   # 輸出目錄
├── requirements.txt       # Python依賴
├── README.md             # 專案說明
├── LICENSE               # 授權檔案
└── .gitignore           # Git忽略檔案
```

## 🔧 配置

### 環境變數

複製 `.env.example` 到 `.env` 並填入您的API金鑰：

```bash
# PatentsView API (可選)
PATENTSVIEW_API_KEY=your_api_key_here

# EPO OPS API (可選)
EPO_OPS_KEY=your_epo_key_here
EPO_OPS_SECRET=your_epo_secret_here

# Lens.org API (可選)
LENS_API_KEY=your_lens_key_here
```

### 查詢配置

編輯 `config/queries.yaml` 來自定義功效類別和關鍵字：

```yaml
from_year: 2020
default_cpcs: ["G05B", "G06F", "G06N"]

effects:
  - key: production_efficiency
    title: Production Efficiency
    keywords:
      include: ["production efficiency", "process optimization", "throughput"]
      ai: ["artificial intelligence", "machine learning", "AI"]
    cpcs: ["G05B", "G06F", "G06N"]
```

## 📈 輸出格式

### Excel檔案 (`out/results.xlsx`)
- 每個功效類別一個工作表
- 欄位：`total_count`, `google_query`, `google_url`, `rank`, `assignee`, `count`

### CSV檔案 (`out/results.csv`)
- 彙整所有功效類別數據
- 欄位：`effect_key`, `effect_title`, `total_count`, `rank`, `assignee`, `count`, `google_query`, `google_url`

## 🔗 Google Patents整合

系統會為每個功效類別生成正確的Google Patents查詢字串，例如：

```
("production efficiency" OR productivity OR "process optimization") AND ("artificial intelligence" OR "machine learning" OR AI) AND (CPC=G05B OR CPC=G06F OR CPC=G06N) AND after:2020
```

您可以直接複製這些查詢字串到Google Patents進行人工驗證。

## 🧪 測試

```bash
# 執行所有測試
python run_tests.py

# 或使用pytest
pytest tests/
```

## 📚 文件

- [使用指南](USAGE.md) - 詳細使用說明
- [執行報告](EXECUTION_REPORT.md) - 系統執行狀態
- [驗收報告](ACCEPTANCE_REPORT.md) - 功能驗收結果
- [Google Patents範例](GOOGLE_PATENTS_EXAMPLES.md) - 查詢範例

## 🤝 貢獻

歡迎提交Issue和Pull Request！

1. Fork專案
2. 建立功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交變更 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 開啟Pull Request

## 📄 授權

本專案採用MIT授權 - 詳見 [LICENSE](LICENSE) 檔案

## 🙏 致謝

- [PatentsView API](https://patentsview.org/apis/purpose) - 美國專利資料
- [EPO OPS](https://developers.epo.org/) - 歐洲專利資料
- [Lens.org](https://www.lens.org/) - 全球專利資料
- [Google Patents](https://patents.google.com/) - 專利搜尋平台

## 📞 支援

如有問題或建議，請：
- 開啟 [Issue](https://github.com/yourusername/patent-analytics/issues)
- 發送郵件至：your-email@example.com

---

⭐ 如果這個專案對您有幫助，請給我們一個星標！ 