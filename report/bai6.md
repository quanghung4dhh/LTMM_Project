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

## 6.2 Phép toán trên trường hữu hạn $GF(2^8)$

### 6.2.1. Khái niệm trường hữu hạn $GF(2^8)$

- Trong AES, các phép toán trên từng byte không được thực hiện theo phép cộng và phép nhân số nguyên thông thường. Thay vào đó, AES sử dụng trường hữu hạn GF(2⁸) (Galois Field), còn gọi là trường có (2^8 = 256) phần tử.
- Mỗi phần tử trong GF(2⁸) được biểu diễn bằng một byte gồm 8 bit. Có thể xem một byte là một đa thức nhị phân có bậc không quá 7:

```math
a(x)=a_7x^7+a_6x^6+\cdots+a_1x+a_0
```

- Trong đó, các hệ số $a_i$ chỉ nhận giá trị 0 hoặc 1.
- Việc sử dụng GF(2⁸) giúp AES thực hiện các phép biến đổi trên byte một cách thống nhất, đồng thời bảo đảm các phép toán cần thiết trong thuật toán có phần tử nghịch đảo.

### 6.2.2. Phép cộng trong $GF(2^8)$

- Phép cộng trong GF(2⁸) được thực hiện bằng phép XOR từng bit tương ứng giữa hai byte.
- Các quy tắc cơ bản:

```math
0 \oplus 0 = 0
\\
0 \oplus 1 = 1
\\
1 \oplus 0 = 1
\\
1 \oplus 1 = 0
```

- Do đó, phép cộng không tạo ra bit nhớ như phép cộng số nguyên thông thường.

### 6.2.3. Phép nhân trong $GF(2^8)$

- Phép nhân trong GF(2⁸) được thực hiện theo phép nhân đa thức nhị phân, sau đó lấy phần dư khi chia cho đa thức bất khả quy của AES:

```math
m(x)=x^8+x^4+x^3+x+1
```

- Đa thức này có biểu diễn thập lục phân là 0x11B.
- Với hai phần tử $a(x)$ và $b(x)$, phép nhân trong $GF(2^8)$ được xác định bởi:

```math
c(x)=a(x)b(x)\bmod m(x)
```

- Trong chương trình, phép nhân được triển khai bằng thuật toán dịch bit kết hợp XOR:
  - Kiểm tra bit thấp nhất của toán hạng thứ hai. Nếu bit này bằng 1, thực hiện XOR toán hạng thứ nhất vào kết quả.
  - Dịch trái toán hạng thứ nhất một bit, tương đương với phép nhân đa thức cho (x).
  - Nếu bit cao nhất ban đầu bằng 1, thực hiện XOR với 0x1B để rút gọn theo đa thức bất khả quy.
  - Dịch phải toán hạng thứ hai một bit.
  - Lặp lại quá trình 8 lần để xử lý đủ 8 bit.
- Giá trị 0x1B được sử dụng trong bước rút gọn vì đây là phần thấp của đa thức 0x11B sau khi bỏ thành phần $x^8$, vốn đã được loại bỏ khi giới hạn kết quả về 8 bit.

### 6.2.4. Phép lũy thừa và nghịch đảotrong $GF(2^8)$

- Phép lũy thừa trong $GF(2^8)$ được xây dựng dựa trên phép nhân trong trường hữu hạn. Với phần tử a và số nguyên không âm n:

```math
a^n=\underbrace{a\times a\times\cdots\times a}_{n\text{ lần}}
```

- Trong chương trình, hàm gf_power(a, exponent) sử dụng phương pháp bình phương và nhân (Exponentiation by Squaring) để tính lũy thừa hiệu quả hơn so với việc nhân lặp lại từng lần.
- Đối với phần tử khác 0 trong GF(2⁸), nghịch đảo nhân được xác định bởi:

```math
a^{-1}=a^{254},\quad a\ne 0
```

- Công thức này xuất phát từ tính chất của trường hữu hạn: nhóm các phần tử khác 0 có 255 phần tử. Vì vậy:

```math
a^{255}=1
```

- Suy ra:

```math
a\times a^{254}=1
```

- Riêng phần tử 0 không có nghịch đảo nhân. Tuy nhiên, trong quá trình xây dựng S-Box AES, giá trị đầu vào 0 được quy ước ánh xạ thành 0 ở bước tìm nghịch đảo trước khi thực hiện biến đổi affine.

### 6.2.5 Vai trò của $GF(2^8)$ tròn AES:

- Các phép toán trên trường hữu hạn GF(2⁸) là nền tảng cho nhiều thành phần quan trọng của AES:
  - S-Box: Sử dụng phép nghịch đảo nhân trong GF(2⁸), sau đó thực hiện biến đổi affine để tạo giá trị thay thế cho từng byte.
  - MixColumns: Sử dụng phép nhân và phép XOR trong GF(2⁸) để biến đổi từng cột của ma trận State.
  - InvMixColumns: Sử dụng các phép toán tương tự với ma trận nghịch đảo để khôi phục State trước bước MixColumns.
- Như vậy, việc triển khai chính xác các phép toán trên GF(2⁸) là điều kiện quan trọng để bảo đảm các bước biến đổi của AES hoạt động đúng theo tiêu chuẩn.
