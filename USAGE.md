# 使用說明

## 快速開始

### 1. 安裝

```bash
# 安裝依賴
python install.py

# 或手動安裝
pip install -r requirements.txt
```

### 2. 設定

```bash
# 複製環境變數範例
cp config/env.example .env

# 編輯 .env 檔案（可選，PatentsView 不需要 API 金鑰）
```

### 3. 執行

```bash
# 執行演示
python demo.py

# 執行完整分析
python -m app run --provider patentsview --config config/queries.yaml --out out/
```

## 命令列選項

### 主要命令

```bash
# 執行分析
python -m app run [OPTIONS]

# 驗證配置
python -m app validate [OPTIONS]

# 測試提供者連線
python -m app test-provider [OPTIONS]
```

### 選項說明

- `--provider`: 資料來源
  - `patentsview` (預設): USPTO PatentsView API
  - `google_patents`: 僅生成查詢URL
  - `epo_ops`: 歐洲專利局 (需要API金鑰)
  - `lens`: Lens.org (需要API金鑰)

- `--config`: 查詢配置檔案路徑 (預設: config/queries.yaml)
- `--out`: 輸出目錄 (預設: out/)
- `--from-year`: 覆蓋起始年份
- `--cpc`: 覆蓋CPC分類代碼 (逗號分隔)

## 範例

### 基本使用

```bash
# 使用預設設定
python -m app run

# 指定年份和CPC
python -m app run --from-year 2021 --cpc G05B,G06F

# 使用不同輸出目錄
python -m app run --out results/
```

### 驗證和測試

```bash
# 驗證配置檔案
python -m app validate

# 測試PatentsView連線
python -m app test-provider --provider patentsview
```

## 輸出檔案

### Excel檔案 (results.xlsx)
- 每個功效項目一個工作表
- 包含專利總數、權利人排名、件數
- 提供Google Patents查詢URL

### CSV檔案 (results.csv)
- 所有功效項目的彙整資料
- 適合進一步分析

### 日誌檔案 (logs/patent_analytics.log)
- 詳細執行日誌
- 錯誤訊息和除錯資訊

## 配置檔案

### queries.yaml 結構

```yaml
from_year: 2020
default_cpcs: ["G05B", "G06F", "G06N"]

effects:
  - key: production_efficiency
    title: Production Efficiency
    keywords:
      include:
        - "production efficiency"
        - productivity
      ai:
        - "artificial intelligence"
        - "machine learning"
    cpcs: ["G05B", "G06F", "G06N"]
```

### 環境變數 (.env)

```bash
# PatentsView (可選)
PATENTSVIEW_API_KEY=your_api_key

# EPO OPS (可選)
EPO_OPS_KEY=your_key
EPO_OPS_SECRET=your_secret

# Lens.org (可選)
LENS_API_KEY=your_api_key
```

## 故障排除

### 常見問題

1. **配置檔案錯誤**
   ```bash
   python -m app validate
   ```

2. **API連線問題**
   ```bash
   python -m app test-provider --provider patentsview
   ```

3. **依賴套件問題**
   ```bash
   pip install -r requirements.txt
   ```

### 錯誤訊息

- `Configuration file not found`: 檢查 config/queries.yaml 是否存在
- `Provider is not available`: 檢查網路連線和API金鑰
- `Export failed`: 檢查輸出目錄權限

## 進階使用

### 自定義功效項目

編輯 `config/queries.yaml` 來新增或修改功效項目：

```yaml
effects:
  - key: your_effect
    title: Your Effect Title
    keywords:
      include:
        - "your keyword 1"
        - "your keyword 2"
      ai:
        - "artificial intelligence"
    cpcs: ["G05B", "G06F"]
```

### 新增資料提供者

1. 在 `app/providers/` 建立新的提供者類別
2. 繼承 `Provider` 抽象類別
3. 實作必要方法
4. 在 `app/config.py` 新增配置

### 批次處理

```bash
# 處理多個年份
for year in 2020 2021 2022; do
  python -m app run --from-year $year --out out/$year/
done
```

## 支援

- 查看 `README.md` 了解詳細功能
- 檢查 `logs/` 目錄的日誌檔案
- 執行 `python demo.py` 測試基本功能 