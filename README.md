# ETL Project - Countries by GDP

## Mô tả dự án

Dự án ETL (Extract, Transform, Load) này thu thập dữ liệu GDP của các quốc gia từ Wikipedia (snapshot archive), xử lý và lưu trữ vào cơ sở dữ liệu SQLite. Pipeline cũng ghi log từng bước và lưu dữ liệu trung gian ra CSV.

## Tính năng chính

- **Extract (Trích xuất)**: Web scraping bảng GDP từ Wikipedia bằng BeautifulSoup
- **Transform (Chuyển đổi)**: Chuyển GDP từ triệu USD sang tỷ USD và làm tròn 2 chữ số
- **Validate (Xác thực)**: Kiểm tra null, giá trị dương, và trùng quốc gia
- **Load (Tải)**: Lưu dữ liệu vào CSV và SQLite
- **Logging**: Ghi log theo timestamp cho toàn bộ pipeline

## Cấu trúc dự án

```
project_gdp/
├── config.py
├── extract.py
├── transform.py
├── validate.py
├── load.py
├── utils.py
├── main.py
├── README.md
├── requiremets.txt
├── data/
│   ├── raw/
│   │   └── gdp_raw.csv
│   └── processed/
│       └── gdp_cleaned.csv
└── logs/
	└── etl_log.txt
```

## Công nghệ sử dụng

- **Python 3.x**
- **pandas**: Xử lý dữ liệu
- **requests**: Gửi HTTP requests
- **BeautifulSoup4**: Web scraping
- **numpy**: Tính toán số học
- **sqlite3**: Quản lý cơ sở dữ liệu

## Cài đặt

### Yêu cầu hệ thống

- Python 3.7 trở lên

### Cài đặt thư viện

Nếu dùng file requirements (lưu ý tên file là `requiremets.txt`):

```bash
pip install -r requiremets.txt
```

Hoặc cài thủ công:

```bash
pip install pandas requests beautifulsoup4 numpy
```

## Sử dụng

### Chạy pipeline

```bash
python main.py
```

### Output

Sau khi chạy, chương trình sẽ tạo/cập nhật:

1. `data/raw/gdp_raw.csv`: Dữ liệu thô từ Wikipedia
2. `data/processed/gdp_cleaned.csv`: Dữ liệu đã xử lý
3. `World_Economies.db`: Database SQLite với bảng `Countries_by_GDP`
4. `logs/etl_log.txt`: Log quá trình ETL

## Chi tiết quy trình ETL

### 1. Extract

- Truy cập URL archive của Wikipedia
- Parse HTML và lấy bảng GDP (triệu USD)
- Chuẩn hóa về 2 cột: `Country`, `GDP_USD_millions`

### 2. Transform

- Loại bỏ dấu phẩy trong số liệu GDP
- Chuyển từ triệu USD sang tỷ USD
- Làm tròn đến 2 chữ số thập phân
- Đổi tên cột thành `GDP_USD_billions`

### 3. Validate

- Không có giá trị null
- GDP phải dương
- Quốc gia không trùng lặp

### 4. Load

- Lưu CSV ở `data/processed/gdp_cleaned.csv`
- Ghi vào SQLite (`World_Economies.db`, bảng `Countries_by_GDP`)

### 5. Logging

- Ghi log theo định dạng `YYYY-MM-DD HH:MM:SS`
- Lưu tại `logs/etl_log.txt`

## Truy vấn dữ liệu (ví dụ)

```python
import sqlite3
import pandas as pd

conn = sqlite3.connect('World_Economies.db')
query = "SELECT * FROM Countries_by_GDP WHERE GDP_USD_billions >= 100"
df = pd.read_sql(query, conn)
print(df)
conn.close()
```

## Nguồn dữ liệu

- URL: https://web.archive.org/web/20230902185326/https://en.wikipedia.org/wiki/List_of_countries_by_GDP_%28nominal%29
