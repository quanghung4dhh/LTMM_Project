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

### 6.2.5 Vai trò của $GF(2^8)$ trong AES:

- Các phép toán trên trường hữu hạn $GF(2^8)$ là nền tảng cho nhiều thành phần quan trọng của AES:
  - S-Box: Sử dụng phép nghịch đảo nhân trong $GF(2^8)$, sau đó thực hiện biến đổi affine để tạo giá trị thay thế cho từng byte.
  - MixColumns: Sử dụng phép nhân và phép XOR trong $GF(2^8)$ để biến đổi từng cột của ma trận State.
  - InvMixColumns: Sử dụng các phép toán tương tự với ma trận nghịch đảo để khôi phục State trước bước MixColumns.
- Như vậy, việc triển khai chính xác các phép toán trên $GF(2^8)$ là điều kiện quan trọng để bảo đảm các bước biến đổi của AES hoạt động đúng theo tiêu chuẩn.

## 6.3 Các phép biến đổi trong AES:

- Trong quá trình mã hóa, AES sử dụng bốn phép biến đổi chính để xử lý ma trận State. Mỗi phép biến đổi đảm nhiệm một vai trò riêng, bao gồm thay thế byte, dịch chuyển vị trí byte, khuếch tán dữ liệu và kết hợp khóa vòng

### 6.3.1 Phép thay thế byte SubBytes

- SubBytes là phép biến đổi phi tuyến trong AES. Phép biến đổi này thay thế từng byte của ma trận State bằng một giá trị tương ứng trong bảng thay thế S-box (Substitution Box)
- Với mỗi byte đầu vào (a), giá trị đầu ra được xác định bởi:

```math
b = S(a)
```

- Trong đó:
  - a: Byte đầu vào
  - b: Byte sau khi thay thế
  - S: Bảng S-Box gồm 256 phần tử
- S-box AES được xây dựng thông qua 2 bước:

1. TÌm nghịch đảo nhân của byte đầu vào trong trường hữu hạn $GF(2^8)$. Với đầu vào bằng 0, giá trị nghịch đảo quy ước là 0
2. Thực hiện phép biến đổi affine trên kết quả nghịch đảo

- Phép biến đổi affine có thể biểu diễn bằng công thức:

```math
b_i = a_i' \oplus a_{(i+4)\bmod 8}\oplus
a_{(i+5)\bmod 8}\oplus
a_{(i+6)\bmod 8}\oplus
a_{(i+7)\bmod 8}\oplus c_i
```

- Trong đó:
  - $a_i'$: Bit thứ i của byte sau khi tìm nghịch đảo
  - $c_i$: Bit thứ i của hằng số 0x63
  - Các chỉ số được tính theo modulo 8
- Sau khi thwục hiện phép biến đổi ta thu được đầu ra của S-box
- Trong quá trình giải mã, AES sử dụng bảng nghịch đảo Inverse S-box để khôi phục giá trị ban đầu:

```math
a=S^{-1}(b)
```

- Trong chương trình, phép biến đổi này được triển khai thông qua các hàm:
  - sub_byte(): Thực hiện thay thế một byte
  - generate_sbox(): Sinh bảng S-Box
  - generate_inverse_sbox(): Sinh bảng nghịch đảo S-box
  - sub_bytes(): Thực hiện SubBytes trên toàn bộ ma trận State

### 6.3.2. Phép dịch hàng ShiftRows:

- ShiftRows là phép biến đổi thực hiện dịch vòng các byte trên từng hàng của ma trận State. Phép biến dổi này giúp thay đổi vị trí các byte, tạo sự phân tán dữ liệu giữa các cột
- Quy tắc dịch hàng được thực hiện:
  - Hàng thứ 0: Giữ nguyên
  - Hàng thứ 1: Dịch vòng sang trái 1 byte
  - Hàng thứ 2: Dịch vòng sang trái 2 byte
  - Hàng thứ 3: Dịch vòng sang trái 3 byte
- Có thể biểu diễn phép biến đổi như sau:

```math
s'_{r,c}=s_{r,(c+r)\bmod 4}
```

- Trong đó:
  - $s_{r,c}$: Phần tử tại hàng r, cột c trước khi biến đổi
  - $s'_{r,c}$: Phần tử tại hàng r, cột c sau khi biến đổi

- Phép dịch vòng không làm thay đổi giá trị của các byte mà chỉ thay đổi vị trí của chúng
- Trong quá trình giải mã, phép InvShiftRows thực hiện dịch vòng sang phải với số byte tương ứng:
  - Hàng thứ 0: Giữ nguyên
  - Hàng thứ 1: Dịch vòng phải 1 byte
  - Hàng thứ 2: Dịch vòng phải 2 byte
  - Hàng thứ 3: Dịch vòng phải 3 byte
- Trong chương trình, phép biến đổi được triển khai bằng:
  - shift_rows(): Thực hiện dịch vòng sang trái
  - inv_shift_rows(): Thực hiện dịch vòng sang phải

### 6.3.3 Phép trộn cột MixColumns

- MixColumns là phép biến đổi tuyến tính, thực hiện trên từng cột của ma trận State. Mỗi cột gồm bốn byte được xem như một vector và được nhân với một ma trận cố định trong $GF(2^8)$.

- Ma trận sử dụng trong phép MixColumns:

```math
M =
\begin{bmatrix}
02 & 03 & 01 & 01\\
01 & 02 & 03 & 01\\
01 & 01 & 02 & 03\\
03 & 01 & 01 & 02\\
\end{bmatrix}
```

- Với một cột đầu vào:

```math
A=
\begin{bmatrix}
a_0\\
a_1\\
a_2\\
a_3
\end{bmatrix}
```

- Kết quả sau khi thực hiện MixColumns được xác định bởi:

```math
M
\begin{bmatrix}
a_0\\
a_1\\
a_2\\
a_3\\
\end{bmatrix}
```

- Các phép nhân và phép cộng trong công thức trên đều được thực hiện trong $GF(2^8)$
- Cụ thể:

```math
b_0=02\cdot a_0\oplus03\cdot a_1\oplus a_2\oplus a_3\\
b_1=a_0\oplus02\cdot a_1\oplus03\cdot a_2\oplus a_3\\
b_2=a_0\oplus a_1\oplus02\cdot a_2\oplus03\cdot a_3\\
b_3=03\cdot a_0\oplus a_1\oplus a_2\oplus02\cdot a_3\\
```

- Phép biến đổi này làm cho mỗi byte đầu ra phụ thuộc vào cả bốn byte đầu vào trong cùng một cột, qua đó làm tăng tính khuếch tán
- Trong quá trình giải mã, AES sử dụng phép InvMixColumns với ma trận nghịch đảo:

```math
\begin{bmatrix}
0E & 0B & 0D & 09\\
09 & 0E & 0B & 0D\\
0D & 09 & 0E & 0B\\
0B & 0D & 09 & 0E
\end{bmatrix}
```

- Các phần tử của ma trận được biểu diễn ở hệ thập lục phân và các phép toán vẫn được thực hiện trong trường $GF(2^8)$

- Trong chương trình, phép biến đổi được triển khai bằng:
  - mix_columns(): Thực hiện phép trộn cột
  - inv_mix_columns(): Thực hiện trộn cột nghịch đảo

### 6.3.4. Phép cộng khóa vòng AddRoundKey

- AddRoundKey là phép biến đổi kết hợp dữ liệu State với khóa vòng tương ứng. Phép biến đổi này thực hiện XOR giữa từng byte của State và byte tương ứng trong khóa vòng
- Với State S và khóa vòng K, kết quả được xác định bởi:

```math
S'=S\oplus K
```

- Trong đó, State và khóa vòng đều có kích thước 128 bit, được biểu diễn dưới dạng ma trận 4x4 byte
- Phép XOR có tính chất:

```math
A\oplus B\oplus B = A
```

- Do đó, khi thực hiện XOR với cùng một khóa vòng lần thứ hai, dữ liệu ban đầu sẽ được khôi phục
- Trong AES-128, AddRoundKey được thực hiện tại các vị trí sau:
  - Trước vòng mã hóa thứ nhất: Sử dụng khóa vòng thứ 0
  - Sau mỗi vòng chính: Sử dụng khóa vòng tương ứng từ 1 đến 9
  - Sau vòng cuối: Sử dụng khóa vòng thứ 10
- Như vật, AES-128 sử dụng tổng cộng 11 khóa vòng trong quá trình mã hóa
- Trong chương trình, phép biến đổi được triển khai thông qua hàm add_round_key(state, round_key)

### 6.3.5 Tổng kết các phép biến đổi

- Mật mã AES sử dụng 4 phép biến đổi trên để mã hóa dữ liệu:

  | Phép biến đổi | Chức năng chính              | Hàm dùng trong chương trình |
  | ------------- | ---------------------------- | --------------------------- |
  | SubBytes      | Thay thế Byte bằng S-box     | sub_bytes()                 |
  | ShiftRows     | Dịch vòng các hàng của State | shift_rows()                |
  | MixColumns    | Trộn dữ liệu trong từng cột  | mix_columns()               |
  | AddRoundKey   | XOR State với khóa vòng      | add_round_key()             |

- Trong quá trình giải mã, AES sử dụng các phép biến đổi nghịch đảo tương ứng, gồm InvSubBytes, InvShiftRows và InvMixColumns. Riêng AddRoundKey vẫn sử dụng phép XOR với khóa vòng, nhưng các khóa được áp dụng theo thứ tự ngược lại
- Sự phối hợp giữa các phép biến đổi thay thế, dịch chuyển, trộn cột và kết hợp khóa giúp AES tạo ra quá trình mã hóa có tính phi tuyến và khuếch tán dữ liệu.

## 6.4 Thuật toán sinh khóa vòng (Key Expansion)

### 6.4.1. Mục đích của thuật toán sinh khóa

- Trong AES, mỗi vòng mã hóa sử dụng một khóa vòng (Round Key) để thực hiện phép biến đổi AddRoundKey
- Thay vì sử dụng trực tiếp khóa bí mật ban đầu cho tất cả các vòng, AES sử dụng thuật toán sinh khóa vòng (Key Expansion) để tạo ra các khóa con từ khóa đầu vào
- Đối với AES-128, khóa đầu vào có kích thước 128 bit, tương đương 16 byte. Thuật toán Key Expansion giúp tạo ra 44 từ, mỗi từ kích thước 32 bit, tương đương 4 byte
- Cứ bốn từ liên tiếp được ghép lại thành một khóa vòng có kích thước 128 bit. Do đó, AES-128 tạo ra tổng cộng 11 kháo vòng, bao gồm khóa ban đầu và 10 khóa sử dụng trong các vòng mã hóa

### 6.4.2 Cấu trúc các từ khóa

- Khóa đầu vào 128 bit được chia thành 4 từ ban đầu

```math
w_0, w_1, w_2, w_3
```

- Mỗi từ có kích thước 4 byte. Các từ tiếp theo được tính toán lần lượt cho đến $w_{43}$
- Mỗi khóa vòng được tạo thành bốn từ liên tiếp:

```math
K_r = w_{4r}\parallel w_{4r+1}\parallel w_{4r+2}\parallel w_{4r+3}
```

- Trong đó:
  - $K_r$: Khóa vòng thứ r
  - $w_i$: Từ thứ i trong dãy khóa mở rộng
- Với AES-128, chỉ số vòng r chạy từ 0 đến 10

### 6.4.3 Các phép toán sử dụng trong Key Expansion

- 3 thành phần chính:

#### 6.4.3.1 RotWord

- RotWord thực hiện dịch vòng trái 1 byte đối với một từ gồm 4 byte
- Nếu từ đầu vào là:

```math
a_0,a_1,a_2,a_3
```

- Sau khi thực hiện RotWord, kết quả là:

```math
a_1,a_2,a_3,a_0
```

- Trong chương trình, phép biến đổi này được triển khai bằng hàm rot_word()

#### 6.4.3.2 SubWord

- SubWord thực hiện phép thay thế S-Box đối với từng byte trong một từ 4 byte.
- Mỗi byte được thay thế bằng giá trị tương ứng trong bảng S-Box của AES
- Phép biến đổi này tạo ra tính phi tuyến cho quá trình sinh khóa
- Trong chương trình, hàm sub_word() đảm nhiệm chức năng này

#### 6.4.3.2 Rcon (Round Constant)

- Rcon là dãy hằng số vòng được sử dụng trong quá trình sinh khóa
- Mỗi hằng số Rcon có kích thước 4 byte, trong đó byte đầu tiên mang giá trị hằng số vòng, ba byte còn lại bằng 0
- Với AES-128, các giá trị byte đầu tiên của Rcon từ vòng 1 đến vòng 10 lần lượt là:

```math
01,02,04,08,10,20,40,80,1B,36
```

- Các hằng số này được sử dụng để tạo sự khác biệt giữa các nhóm khóa trong quá trình mở rộng khóa
- Trong chương trình, dãy hằng số được lưu trong biến RCON

### 6.4.4 Quy tắc sinh các từ khóa

- Sau khi có bốn từ khóa ban đầu $w_0,w_1,w_2,w_3$, các từ khóa $w_i$ tiếp theo được tính theo hai trường hợp

1. Trường hợp 1: Khi i chia hết cho 4

- Thực hiện lần lượt RotWord, SubWord và XOR với hằng số Rcon:

```math
temp=SubWord(RotWord(w_{i-1}))\oplus Rcon_{i/4}
```

- Sau đó tính từ khóa mới:

```math
w_i=w_{i-4}\oplus temp
```

2. Trường hợp 2: Khi i không chia hết cho 4

- Không cần thực hiện RotWord, SubWord và XOR với Rcon
- Từ mới được xác định trực tiếp:

```math
w_i = w_{i-4}\oplus w_{i-1}
```

- Hai quy tắc trên được lặp lại cho đến khi tạo đủ 44 từ, từ $w_0$ đến $w_{43}$

### 6.4.5. Triển khai thuật toán trong chương trình

- Trong dự án, thuật toán Key Expansion được triển khai thông qua các phần
  - rot_word(): Thực hiện dịch vòng trái 1 byte đối với từ 4 byte
  - sub_word(): Thay thế từng byte bằng giá trị tương ứng trong S-box
  - RCON: Lưu trữ các hằng số vòng
  - expand_key(): Thực hiện toàn bộ quá trình mở rộng khóa và tạo ra 11 khóa vòng
- Hàm expand_key() nhận khóa đầu vào 16 byte, chia thành bốn từ ban đầu, sau đó tính toán lần lượt các từ còn lại theo quy tắc Key Expansion
- Sau khi tạo đủ 44 từ, chương trình ghép từng nhóm bốn từ thành một khóa vòng 16 byte và trả về danh sách gồm 11 khóa vòng
- Sau đó, 11 khóa vòng này sẽ được sử dụng để mã hóa và giải mã AES-128
