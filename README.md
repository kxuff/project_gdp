# ETL Project - Countries by GDP

## Mô tả dự án

Dự án ETL (Extract, Transform, Load) này thu thập dữ liệu GDP của các quốc gia từ Wikipedia, xử lý và lưu trữ vào cơ sở dữ liệu SQLite. Dự án thực hiện việc web scraping, chuyển đổi dữ liệu và lưu trữ kết quả dưới dạng CSV và database.

## Tính năng chính

- **Extract (Trích xuất)**: Thu thập dữ liệu GDP của các quốc gia từ Wikipedia sử dụng BeautifulSoup
- **Transform (Chuyển đổi)**: Chuyển đổi GDP từ triệu USD sang tỷ USD
- **Load (Tải)**: Lưu dữ liệu vào file CSV và cơ sở dữ liệu SQLite
- **Logging**: Ghi log chi tiết cho từng bước trong quy trình ETL
- **Query**: Truy vấn dữ liệu các quốc gia có GDP >= 100 tỷ USD

## Cấu trúc dự án

```
project_gdp/
│
├── etl_gdp.py              # File chính chứa mã nguồn ETL
├── Countries_by_GDP.csv    # File CSV output chứa dữ liệu đã xử lý
├── World_Economies.db      # Cơ sở dữ liệu SQLite
├── etl_project_log.txt     # File log ghi lại quá trình thực thi
└── README.md               # File tài liệu này
```

## Công nghệ sử dụng

- **Python 3.x**
- **pandas**: Xử lý và phân tích dữ liệu
- **requests**: Gửi HTTP requests
- **BeautifulSoup4**: Web scraping
- **numpy**: Tính toán số học
- **sqlite3**: Quản lý cơ sở dữ liệu

## Cài đặt

### Yêu cầu hệ thống

- Python 3.7 trở lên

### Cài đặt các thư viện cần thiết

```bash
pip install pandas requests beautifulsoup4 numpy
```

Hoặc sử dụng file requirements.txt (nếu có):

```bash
pip install -r requirements.txt
```

## Sử dụng

### Chạy chương trình

```bash
python etl_gdp.py
```

### Output

Sau khi chạy, chương trình sẽ tạo ra:

1. **Countries_by_GDP.csv**: File CSV chứa dữ liệu GDP của các quốc gia
2. **World_Economies.db**: Database SQLite với bảng `Countries_by_GDP`
3. **etl_project_log.txt**: File log ghi lại các bước thực thi

## Chi tiết quy trình ETL

### 1. Extract (Trích xuất)

- Truy cập URL Wikipedia Archive về danh sách GDP các quốc gia
- Parse HTML sử dụng BeautifulSoup
- Trích xuất tên quốc gia và GDP (triệu USD)

### 2. Transform (Chuyển đổi)

- Loại bỏ dấu phẩy trong số liệu GDP
- Chuyển đổi từ triệu USD sang tỷ USD
- Làm tròn đến 2 chữ số thập phân
- Đổi tên cột từ `GDP_USD_millions` sang `GDP_USD_billions`

### 3. Load (Tải)

- Lưu DataFrame vào file CSV
- Tạo kết nối SQLite
- Lưu dữ liệu vào bảng `Countries_by_GDP`
- Thực thi query mẫu: Lọc các quốc gia có GDP >= 100 tỷ USD

### 4. Logging

Mỗi bước trong quy trình được ghi log với timestamp theo định dạng: `YYYY-Mon-DD-HH:MM:SS`

## Ví dụ dữ liệu

| Country       | GDP_USD_billions |
| ------------- | ---------------- |
| United States | 26854.6          |
| China         | 19373.59         |
| Japan         | 4409.74          |
| Germany       | 4308.85          |
| India         | 3736.88          |

## Truy vấn dữ liệu

Để truy vấn dữ liệu từ database, bạn có thể sử dụng SQLite hoặc Python:

```python
import sqlite3
import pandas as pd

conn = sqlite3.connect('World_Economies.db')
query = "SELECT * FROM Countries_by_GDP WHERE GDP_USD_billions >= 100"
df = pd.read_sql(query, conn)
print(df)
conn.close()
```

## Log file

File `etl_project_log.txt` ghi lại toàn bộ quá trình ETL với các mốc thời gian:

- Khởi tạo quá trình ETL
- Hoàn thành extraction
- Hoàn thành transformation
- Lưu vào CSV
- Khởi tạo kết nối SQL
- Load vào database
- Hoàn thành quá trình

## Nguồn dữ liệu

Dữ liệu được trích xuất từ:

- **URL**: [Wikipedia Archive - List of countries by GDP (nominal)](https://web.archive.org/web/20230902185326/https://en.wikipedia.org/wiki/List_of_countries_by_GDP_%28nominal%29)
- **Ngày snapshot**: September 2, 2023
