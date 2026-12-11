# Cryptography Toolkit – Bài tập lớn Lý thuyết mật mã

## 1. Giới thiệu

**Cryptography Toolkit** là dự án bài tập lớn học phần **Lý thuyết mật mã**, được xây dựng bằng Python nhằm mô phỏng, triển khai và kiểm thử các thuật toán mật mã cổ điển, mật mã hiện đại và một số phương pháp phân tích mật mã.

Dự án tập trung vào việc tìm hiểu nguyên lý hoạt động của từng thuật toán, triển khai bằng mã nguồn Python, xây dựng các bộ kiểm thử và tích hợp các chức năng vào một chương trình giao diện dòng lệnh (CLI) thống nhất.

### Mục tiêu

- Củng cố kiến thức về số học modulo, ma trận và các phép toán toán học sử dụng trong mật mã.
- Triển khai các thuật toán mã hóa và giải mã cổ điển.
- Tìm hiểu cấu trúc và nguyên lý hoạt động của DES và AES-128.
- Thực hiện một số phương pháp phân tích và tấn công mật mã.
- Xây dựng hệ thống CLI cho phép người dùng lựa chọn và thực hiện các chức năng.
- Kiểm thử tính đúng đắn của các thuật toán và chức năng tích hợp.

## 2. Các chức năng chính

### 2.1. Toán học nền tảng

Triển khai các phép toán toán học phục vụ cho các thuật toán mật mã:

- Số học modulo.
- Thuật toán Euclid và Euclid mở rộng.
- Ước chung lớn nhất (GCD).
- Nghịch đảo nhân modulo.
- Tập hợp \(Z_n\) và \(Z_n^\*\).
- Các phép toán trên ma trận.
- Định thức và ma trận nghịch đảo modulo.
- Các phép hoán vị.

### 2.2. Mật mã cổ điển

**Mật mã thay thế (Substitution Ciphers):**

- Shift Cipher.
- Multiplicative Cipher.
- Affine Cipher.
- Vigenère Cipher.
- Autokey Cipher.
- Hill Cipher.

**Mật mã hoán vị (Transposition Ciphers):**

- Rail Fence Cipher.
- Columnar Transposition.
- Double Columnar Transposition.

Các thuật toán hỗ trợ mã hóa và giải mã theo chức năng tương ứng.

### 2.3. Mật mã hiện đại

**DES (Data Encryption Standard):**

- Triển khai quá trình mã hóa và giải mã DES.
- Cấu trúc Feistel và các vòng biến đổi.
- Sinh khóa con và các phép hoán vị.
- Hỗ trợ thực nghiệm DES với số vòng cấu hình được.

**AES-128 (Advanced Encryption Standard):**

- Sinh khóa con (Key Expansion).
- SubBytes.
- ShiftRows.
- MixColumns.
- AddRoundKey.
- Mã hóa và giải mã một khối dữ liệu AES-128.

### 2.4. Phân tích mật mã (Cryptanalysis)

Các chức năng phân tích và tấn công được triển khai:

- Brute Force Attack đối với Caesar Cipher.
- Brute Force Attack đối với Affine Cipher.
- Frequency Analysis.
- Kasiski Examination.
- Brute Force đối với DES rút gọn số vòng và giới hạn không gian khóa tìm kiếm.

### 2.5. Tích hợp hệ thống

Các chức năng được tích hợp vào chương trình CLI với các menu:

1. Substitution Ciphers.
2. Transposition Ciphers.
3. Modern Ciphers (DES / AES).
4. Cryptanalysis.
5. Exit.

## 3. Công nghệ sử dụng

| Thành phần         | Công nghệ                    |
| ------------------ | ---------------------------- |
| Ngôn ngữ lập trình | Python                       |
| Giao diện          | Command-Line Interface (CLI) |
| Kiểm thử           | Pytest                       |
| Quản lý mã nguồn   | Git và GitHub                |

Dự án chủ yếu sử dụng các thư viện có sẵn của Python cho phần triển khai thuật toán. Pytest được sử dụng để thực hiện kiểm thử tự động.

## 4. Cấu trúc thư mục

```text
LTMM_Project/
│
├── docs/                   # Đề bài tập lớn
│
├── report/                 # Báo cáo các bài tập
│   ├── bai1.md
│   ├── bai2.md
│   ├── bai3.md
│   ├── bai4.md
│   ├── bai5.md
│   ├── bai6.md
│   └── draft.md
│
├── scripts/                # Các chương trình hỗ trợ
│   └── benchmark_des_bruteforce.py
│
├── src/
│   ├── mathematics/        # Các phép toán toán học
│   │   ├── matrix.py
│   │   ├── modular.py
│   │   └── permutation.py
│   │
│   ├── classical/          # Mật mã cổ điển
│   │   ├── common.py
│   │   ├── substitution.py
│   │   ├── vigenere.py
│   │   ├── autokey.py
│   │   ├── hill.py
│   │   └── transposition.py
│   │
│   ├── modern/             # Mật mã hiện đại
│   │   ├── des.py
│   │   └── aes.py
│   │
│   ├── cryptanalysis/      # Phân tích mật mã
│   │   ├── brute_force.py
│   │   ├── frequency.py
│   │   └── kasiski.py
│   │
│   └── cli.py              # Giao diện dòng lệnh
│
├── tests/                  # Các bộ kiểm thử
│
├── main.py                 # Điểm khởi chạy chương trình
├── requirements.txt        # Các thư viện phụ thuộc
└── README.md
```

## 5. Cài đặt và chạy chương trình

### 5.1. Yêu cầu môi trường

- Python 3.10 trở lên.
- Git.
- Terminal hoặc Command Prompt.

### 5.2. Clone repository

```bash
git clone https://github.com/quanghung4dhh/LTMM_Project.git

cd LTMM_Project
```

### 5.3. Tạo môi trường ảo

Trên Ubuntu/Linux:

```bash
python3 -m venv .venv

source .venv/bin/activate
```

Trên Windows:

```powershell
python -m venv .venv

.venv\Scripts\activate
```

### 5.4. Cài đặt thư viện

```bash
python -m pip install -r requirements.txt
```

### 5.5. Khởi chạy chương trình

```bash
python main.py
```

Sau khi khởi chạy, chương trình hiển thị menu chính. Người dùng nhập lựa chọn tương ứng để truy cập các nhóm chức năng.

## 6. Kiểm thử

Dự án sử dụng Pytest để kiểm tra tính đúng đắn của các thuật toán và chức năng tích hợp.

Chạy toàn bộ kiểm thử:

```bash
python -m pytest -v
```

Chạy riêng kiểm thử một nhóm chức năng:

```bash
python -m pytest tests/test_aes.py -v

python -m pytest tests/test_des.py -v

python -m pytest tests/test_kasiski.py -v

python -m pytest tests/test_cli_integration.py -v
```

Các bộ kiểm thử bao gồm:

- Kiểm thử các phép toán toán học.
- Kiểm thử mã hóa và giải mã mật mã cổ điển.
- Kiểm thử DES và AES.
- Kiểm thử các phương pháp phân tích mật mã.
- Kiểm thử tích hợp các chức năng thông qua CLI.

## 7. Benchmark DES Brute Force

Dự án cung cấp chương trình benchmark để khảo sát thời gian thực hiện tấn công Brute Force đối với DES rút gọn.

Chạy chương trình:

```bash
python -m scripts.benchmark_des_bruteforce
```

Chương trình khảo sát các không gian khóa có kích thước 8, 10, 12 và 14 bit, sử dụng DES 4 vòng. Mỗi cấu hình được thực hiện nhiều lần và lấy thời gian trung vị để so sánh.

Kết quả benchmark phụ thuộc vào phần cứng và môi trường thực thi.

## 8. Giới hạn và lưu ý

- Đây là dự án phục vụ mục đích học tập, nghiên cứu và minh họa nguyên lý hoạt động của các thuật toán mật mã; không được thiết kế để sử dụng trực tiếp trong các hệ thống bảo mật thực tế.
- DES là thuật toán đã lỗi thời và không còn được khuyến nghị để bảo vệ dữ liệu thực tế.
- Các hàm DES và AES trong dự án xử lý từng khối dữ liệu, không phải một hệ thống mã hóa dữ liệu hoàn chỉnh có chế độ hoạt động, padding và xác thực dữ liệu.
- Chức năng DES Brute Force chỉ tìm kiếm trong không gian khóa giới hạn theo số bit được cấu hình và số vòng DES được chọn. Các bit khóa hiệu dụng còn lại được cố định bằng 0. Vì vậy, kết quả không thể được xem là khả năng phá khóa DES đầy đủ 56 bit.
- Kasiski Examination đưa ra các ứng viên độ dài khóa dựa trên mẫu lặp và ước chung; kết quả cần được phân tích thêm, không đảm bảo luôn xác định chính xác khóa.

## 9. Tác giả và repository

**GitHub Repository:**  
https://github.com/quanghung4dhh/LTMM_Project

**Học phần:** Lý thuyết mật mã

**Mục đích:** Bài tập lớn học phần – triển khai, mô phỏng và kiểm thử các thuật toán mật mã.
