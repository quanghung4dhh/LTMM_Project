# 5. Mã hóa dữ liệu DES (Data Encryption Standard)

## 5.1. Giới thiệu chung

### 5.1.1. Khái niệm

- DES là một trong những thuật toán mã hóa khối đối xứng cổ điển phổ biến nhất
- Mã hóa khối (Block Cipher): DES không mã hóa từng chữ cái một mà chia văn bản thành các khối dữ liệu có kích thước cố định là 64-bit (tương đương 8 ký tụe ASCII) để xử lý cùng lúc
- Khóa đối xứng (Symmetric Key): Bên gửi và bên nhận dùng chung một khóa bí mật. Khóa của DES có độ dài 64 bit, nhưng thực chất chỉ có 56-bit được dùng làm khóa thật, 8-bit còn lại được dùng để kiểm tra lỗi/parity
- Mạng Feistel (Feistel Structure) & 16 vòng: DES lặp đi lặp lại một chuỗi thao tác xáo trộn và thay thế qua 16 vòng (rounds) liên tiếp để làm nhiễu thông tin. Mỗi vòng sử dụng một khóa con 48 bit được sinh ra từ khóa ban đầu thông qua thuật toán khóa vòng

### 5.1.2 Đặc điểm:

| Đặc điểm                 | Giá trị         |
| ------------------------ | --------------- |
| Loại thuật toán          | Mã hóa đối xứng |
| Kiểu mã hóa              | Mã hóa khối     |
| Kích thước khối          | 64 bit          |
| Độ dài khóa đầu vào      | 64 bit          |
| Độ dài khóa thực tế      | 56 bit          |
| Số vòng mã hóa           | 16              |
| Độ dài khóa con mỗi vòng | 48 bit          |
| Cấu trúc                 | Feistel Network |

- DES có cấu trúc tương đối đơn giản, quá trình mã hóa và giải mã có thể sử dụng chung một cấu trúc xử lý. Tuy nhiên, do độ dài khóa thực tế chỉ có 56 bit, tức không gian khóa có $2^{56}$ phần tử, hiện tại nó đã không còn an toàn trước khả năng tấn công vét cạn bằng năng lực tính toán của máy tính hiện đại

### 5.1.3. Cấu trúc Feistel:

- Cấu trúc Feistel là mô hình thiết kế được sử dụng trong nhiều thuật toán mã hóa khối. Ý tưởng là chia khối dữ liệu ban đầu thanh hai nửa bằng nhau, sau đó thực hiện các phép biến đổi lặp lại qua nhiều vòng
- Đối với DES, khối dữ liệu 64 bit được chia thành 2 nửa:
  - Nửa trái (L): Có kích thước 32 bit
  - Nửa phải (R): Có kích thước 32 bit
- Tại vòng thứ i hai nửa dữ liệu được cập nhật theo công thức

```math
\begin{aligned}
L_{i} &= R_{i-1}
\\
R_i &= L_{i-1} \oplus F(R_{i-1}, K_i)
\end{aligned}
```

- Trong đó:
  - $L_i, R_i$: hai nửa dữ liệu sau vòng thứ i
  - $K_i$: khóa con 48 bit của vòng thứ i
  - $F()$: Hàm biến dổi Feistel
  - $\oplus$: Phép XOR

### 5.1.4 Nguyên lý và quy trình mã hóa, giải mã:

1. Thực hiện hoán vị đầu IP trên khối dữ liệu 64 bit
2. Chia kết quả thành 2 nửa L0 và R0, mỗi nữa 32 bit
3. Thực hiện 16 vòng Feistel, sử dụng lần lượt các khóa con K1 đến K16
4. Đổi vị trí hai nửa dữ liệu sau vòng cuối
5. Thực hiện hoán vị cuối FP để thu được bản mã 64 bit

- Quá trình giải mã có cấu trúc tương tự quá trình mã hóa. Điêm khác là các khóa con được sử dụng theo thứ tự ngược lại, từ K16 đến K1
- Do đó, DES có thể sử dụng chung cấu trúc xử lý cho cả mã hóa và giải mã <br>
  ![DES](../assets/des_progress.png)<br>
