# 6. Mã hóa dữ liệu AES (Advanced Encryption Standard)

## 6.1 Giới thiệu chung

### 6.1.1. Khái niệm

- AES (Advanced Encryption Standard) là tiêu chuẩn mã hóa dữ liệu đối xứng được sử dụng rộng rãi nhằm bảo vệ tính bí mật của thông tin.
- AES là thuật toán mã hóa khối (Block Cipher). Dữ liệu đầu vào được xử lý theo từng khối có kích thước cố định là 128 bit, tương đương 16 byte.
- AES sử dụng khóa đối xứng (Symmetric Key), nghĩa là cùng một khóa bí mật được sử dụng cho cả quá trình mã hóa và giải mã.
- AES được phát triển dựa trên thuật toán Rijndael do Joan Daemen và Vincent Rijmen đề xuất. Tiêu chuẩn AES được Viện Tiêu chuẩn và Công nghệ Quốc gia Hoa Kỳ (NIST) công bố.
- Khác với DES sử dụng cấu trúc Feistel, AES sử dụng cấu trúc mạng thay thế – hoán vị (Substitution-Permutation Network – SPN). Dữ liệu được biến đổi qua nhiều vòng bằng các phép thay thế và biến đổi tuyến tính.
- Trong phạm vi bài tập lớn này, chương trình tập trung triển khai phiên bản AES-128, sử dụng khối dữ liệu 128 bit và khóa mã hóa có độ dài 128 bit.

### 6.1.2. Đặc điểm:

| Đặc điểm               | Giá trị                                |
| ---------------------- | -------------------------------------- |
| Kiểu mã hóa            | Mã hóa khối                            |
| Loại mật mã            | Đối xứng                               |
| Cấu trúc               | Substitution-Permutation Network (SPN) |
| Kích thước khối        | 128 bit                                |
| Độ dài khóa            | 128, 192 hoặc 256 bit                  |
| Số vòng tương ứng      | 10, 12 hoặc 14                         |
| Phiên bản triển khai   | AES-128                                |
| Độ dài khóa triển khai | 128 bit                                |
| Số vòng triển khai     | 10                                     |
| Số khóa vòng AES-128   | 11                                     |

- AES có ba lựa chọn độ dài khóa là 128, 192 và 256 bit. Kích thước khối dữ liệu luôn cố định ở mức 128 bit, không phụ thuộc vào độ dài khóa.
- Số vòng xử lý phụ thuộc vào độ dài khóa:
  - AES-128: 10 vòng.
  - AES-192: 12 vòng.
  - AES-256: 14 vòng.
- Trong chương trình của bài tập lớn, thuật toán được triển khai ở phiên bản AES-128. Vì vậy, các phần trình bày về quy trình mã hóa, giải mã và sinh khóa vòng phía sau sẽ tập trung vào phiên bản này.

### 6.1.3. Cấu trúc dữ liệu State

- Trong AES, mỗi khối dữ liệu 128 bit được biểu diễn dưới dạng một ma trận gồm 4 hàng và 4 cột, mỗi phần tử là một byte. Ma trận này được gọi là State.
- Dữ liệu đầu vào gồm 16 byte được đưa vào State theo thứ tự cột. Cụ thể, bốn byte đầu tiên tạo thành cột thứ nhất, bốn byte tiếp theo tạo thành cột thứ hai và tiếp tục cho đến khi đủ 16 byte.
- Có thể biểu diễn State dưới dạng:

```math
State =
\begin{bmatrix}
s_{0,0} & s_{0,1} & s_{0,2} & s_{0,3}\\
s_{1,0} & s_{1,1} & s_{1,2} & s_{1,3}\\
s_{2,0} & s_{2,1} & s_{2,2} & s_{2,3}\\
s_{3,0} & s_{3,1} & s_{3,2} & s_{3,3}
\end{bmatrix}
```

- Mỗi phần tử của State có kích thước 8 bit. Do đó, tổng kích thước dữ liệu là:

```math
4 \times 4 \times 8 = 128 \text{ bit}
```

- Trong chương trình, việc chuyển đổi giữa dữ liệu dạng bytes và ma trận State được thực hiện thông qua hai hàm bytes_to_state() và state_to_bytes() trong module src/modern/aes.py.

- Việc sử dụng ma trận State giúp các phép biến đổi trong AES được thực hiện thống nhất trên từng byte, từng hàng hoặc từng cột của dữ liệu

### 6.1.4. Cấu trúc tổng quát của AES-128

- AES-128 thực hiện quá trình mã hóa thông qua một bước biến đổi ban đầu và 10 vòng xử lý.
- Các thành phần chính trong một vòng AES bao gồm:
  - SubBytes: Thay thế từng byte trong State thông qua bảng S-Box.
  - ShiftRows: Dịch vòng các byte trên từng hàng của State.
  - MixColumns: Biến đổi tuyến tính các byte trong từng cột của State.
  - AddRoundKey: Thực hiện phép XOR giữa State và khóa vòng tương ứng.
- Quy trình mã hóa AES-128 được chia thành ba giai đoạn:
  - Giai đoạn ban đầu: Thực hiện AddRoundKey với khóa vòng thứ 0.
  - Chín vòng chính: Mỗi vòng lần lượt thực hiện SubBytes, ShiftRows, MixColumns và AddRoundKey.
  - Vòng cuối: Thực hiện SubBytes, ShiftRows và AddRoundKey. Vòng cuối không thực hiện MixColumns.
  - Bên cạnh quá trình mã hóa, AES sử dụng thuật toán sinh khóa vòng (Key Expansion) để tạo ra các khóa con phục vụ cho từng vòng xử lý. Đối với AES-128, từ khóa ban đầu 128 bit, thuật toán tạo ra 11 khóa vòng, mỗi khóa có kích thước 128 bit.
- Nhờ cấu trúc thay thế – hoán vị cùng các phép biến đổi được lặp lại qua nhiều vòng, AES tạo ra sự khuếch tán và thay đổi phức tạp giữa bản rõ, khóa bí mật và bản mã.
