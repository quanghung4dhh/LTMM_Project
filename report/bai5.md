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

## 5.2 Hoán vị đầu IP và hoán vị cuối FP:

- DES sử dụng 2 phép hoán vị cố định là Initial Permutation (IP) và Final Permutation (FP)

### 5.2.1. Hoán vị đầu IP:

- IP được thực hiện ngay sau khi nhận khối bản rỗ 64 bit. Phép hoán vị thay đổi vị trí các bit theo một bảng hoán vị cố định, tạo ra khối dữ liệu đầu vào cho 16 vòng Feistel
- Sau khi thực hiện IP, kết quả được chia thành 2 nửa:
  - L0: Nửa trái 32 bit
  - R0: Nửa phải 32 bit

### 5.2.2. Hoán vị cuối FP:

- Sau khi honà thành 16 vòng Feistel và thực hiện hoán đổi hai nửa dữ liệu, DES sử dụng phép hoán vị cuối FP để tạo ra bản mã 64 bit

- IP và FP là hai phép hoán vị nghịch đảo của nhau. Do đó:

```math
FP = IP^{-1}
```

- Hai phép hoán vị này không trực tiếp tạo ra tính phi tuyến cho DES mà chỉ thực hiện việc sắp xếp lại vị trí các bit

## 5.3. Cấu trúc 16 vòng Feistel:

- Sau khi thực hiện xong hoán vị đầu IP, khối dữ liệu được chia thành hai nửa L0 và R0, DES thực hiện 16 vòng biến đổi Feistel liên tiếp
- Tại vòng thứ i, hai nửa dữ liệu được cập nhật theo công thức:

```math
\begin{aligned}
L_{i} &= R_{i-1}
\\
R_i &= L_{i-1} \oplus F(R_{i-1}, K_i)
\end{aligned}
```

- Trong đó, hàm F nhận đầu vào là nửa phải 32 bit và khóa con 48 bit, sau đó trả về kết quả 32 bit
- Sau khi hoàn thành vòng thứ 16, hai nửa dữ liệu được hoán đổi vị trí. Khối dữ liệu thu được là:

```math
R_{16} \parallel L_{16}
```

### 5.3.1 . Hàm Feistel F (Round Function)

- Hàm F là thành phần quan trọng trong cấu trúc Feistel của DES. Hàm nhận hai đầu vào:
  - Nửa phải R có kích thước 32 bit
  - Khóa con Ki có kích thước 48 bit
- Đầu ra hàm F có kích thước 32 bit
- Hàm F được thực hiện như sau:

1. Expansion P-box:

- Nửa phải R gồm 32 bit được mở rộng thành 48 bit thông qua bảng mở rộng E
- Quá trình này không chỉ tăng số lượng bit mà còn làm một số bit xuất hiện lặp lại. Kết quả 48 bit được chia thành 8 nhóm, mỗi nhóm 6 bit

2. XOR với khóa vòng

- Kết quả mở rộng được XOR với khóa con Ki:

```math
B = E(R) \oplus K_i
```

- Trong đó:
  - E(R): Kết quả mở rộng 32 bit thành 48 bit
  - Ki: khóa con 48 bit
  - B: Kết quả XOR

3. Thay thế S-box và hoán vị P:

- Kết quả XOR 48 bit được chia thành tám nhóm 6 bit. Mỗi nhóm được đưa vào một S-box tương ứng để chuyển đổi thành 4 bit
- Sau khi đi qua tám S-box, ta thu được:

```math
8 \times 4 = 32 \text{ bit}
```

- Cuối cùng, 32 bit này được đưa qua bảng hoán vị P để thay đổi vị trí các bit
- Do đó, hàm F có thể được biểu diễn như sau:

```math
F(R, K_i) = P(S(E(R) \oplus K_i))
```

### 5.3.2. S-box substitution:

- S-box (Substitution box) là thành phần tạo ra tính phi tuyến thật trong thuật toán DES. DES sử dụng 8 S-box, S1 đến S8
- Mỗi S-box nhận đầu vào 6 bit và tạo ra đầu ra 4 bit
- Với nhóm 6 bit: $b_1b_2b_3b_4b_5b_6$
  - Hai bit ngoài cùng xác định hàng:

  ```math
  Row = (b_1b_6)_2
  ```

  - Bốn bit ở giữa xác định cột:

  ```math
  Column = (b_2b_3b_4b_5)_2
  ```

- Giá trị hàng và cột tương ứng trong bảng S-box được chuyển thành số nhị phân 4 bit
- 8 S-box được áp dụng độc lập cho tám nhóm đầu vào 6 bit. Kết quả của chung ghép lại thành chuỗi 32 bit
- S-box giúp tạo tính phi tuyến, giúp tạo độ phức tạp cho mối quan hệ bản rõ, khóa và bản mã

### 5.3.3. Thuật toán sinh khóa vòng

- DES sử dụng 16 khóa con, mỗi khóa có độ dài 48 bit. Các khóa con này được tạo ra từ khóa ban đầu thông qua quá trình sinh khóa vòng (key schedule)

1.  Hoán vị PC-1

- Khóa đầu vào có độ dài 64 bit được đưa qua bảng hoán vị PC-1. Tám bit kiểm tra chẵn lẻ bị loại bỏ, tạo thành khóa hiệu dụng 56 bit

2. Chia khóa thành 2 nửa

- Khóa 56 bit được chia thành 2 nửa:

```math
C_0, D_0
```

- Trong đó mỗi nửa có kích thước 28 bit.

3. Dịch vòng trái:

- Tại mỗi vòng, hai nửa C và D được dịch vòng trái theo số vị trí quy định.
- Số bit dịch vòng của 16 vòng lần lượt là:

```math
1,1,2,2,2,2,2,2,1,2,2,2,2,2,2,1
```

- Sau khi địch vòng, ta thu được 2 nửa khóa mới $C_i$$ và $D_i$

4. Hoán vị PC-2:

- Hai nửa khóa được ghép lại thành chuỗi 56 bit

```math
C_i \parallel D_i
```

- Sau đó, chuỗi này được đưa qua bảng PC-2 để chọn và hoán vị 48 bit, tạo thành khóa con Ki

- Quá trình trên được thực hiện 16 lần để tạo ra 16 khóa con

```math
K_1,K_2,\ldots,K_{16}
```

- Mỗi khóa con có kích thước 48 bit và được sử dụng tương ứng trong một vòng mã hóa DES.

## 5.4. Thiết kế và triển khai thuật toán

### 5.4.1. Cấu trúc module:

- Các chức năng được tổ chức trong module `src/modern/des.py`, bao gồm các phép hoán vị, thuật toán sinh khóa vòng, hàm F và quá trình mã hóa, giải mã.
- Các nhóm chức năng chính:

| Nhóm chức năng    | Các thành phần                                                                                                |
| ----------------- | ------------------------------------------------------------------------------------------------------------- |
| Hoán vị bit       | `permute()`, `initial_permutation()`, `final_permutation()`                                                   |
| Sinh khóa vòng    | `permuted_choice_1()`, `split_key()`, `left_circular_shift()`, `permuted_choice_2()`, `generate_round_keys()` |
| Hàm F             | `expand_right_half()`, `substitute()`, `permutation_p()`, `feistel_function()`                                |
| Mã hóa và giải mã | `_crypt_block()`, `encrypt_block()`, `decrypt_block()`                                                        |
| DES rút gọn       | `encrypt_block_rounds()`, `decrypt_block_rounds()`                                                            |

- Việc chia chương trình thành các hàm độc lập giúp dễ dàng kiểm thử từng thành phần, thuận tiện cho việc phát hiện lỗi và bảo trì mã nguồn.

### 5.4.2. Xây dựng hàm hoán vị

- Trong DES, nhiều thao tác được thực hiện bằng cách lựa chọn và thay đổi vị trí các bit theo những bảng cố định. Để tránh lặp lại cùng một đoạn mã, chương trình xây dựng hàm tổng quát `permute()`.
- Hàm nhận ba tham số:
  - `value`: Giá trị đầu vào cần hoán vị.
  - `table`: Bảng xác định thứ tự các bit đầu ra.
  - `input_width`: Số bit của dữ liệu đầu vào.
- Các vị trí trong bảng hoán vị được đánh số từ 1, tính từ bit có trọng số lớn nhất (MSB).
- Thuật toán thực hiện lần lượt:

1. Kiểm tra kiểu dữ liệu và kích thước đầu vào.
2. Kiểm tra tính hợp lệ của bảng hoán vị.
3. Duyệt qua từng vị trí trong bảng.
4. Trích xuất bit tương ứng từ dữ liệu đầu vào.
5. Ghép các bit thu được để tạo kết quả đầu ra.

- Lưu đồ thuật toán:<br>
  ![Permute DES](../assets/permute_des.png)
  <br>
- Từ hàm tổng quát này, chương trình triển khai các phép hoán vị đặc trưng của DES như IP, FP, PC-1, PC-2, E và P.
- Việc sử dụng một hàm hoán vị chung giúp chương trình ngắn gọn, nhất quán và hạn chế lỗi khi xử lý các bảng bit.

### 5.4.3. Xây dựng thuật toán sinh khóa vòng:

- Chức năng sinh khóa vòng được triển khai trong hàm `generate_round_keys()`.
- Đầu vào của hàm là khóa DES có kích thước 64 bit. Kết quả trả về là một tập gồm 16 khóa con, mỗi khóa có kích thước 48 bit.
- Quá trình thực hiện gồm các bước:

1. Sử dụng hàm `permuted_choice_1()` để thực hiện PC-1, tạo khóa hiệu dụng 56 bit.
2. Sử dụng hàm `split_key()` để chia khóa thành hai nửa C0 và D0, mỗi nửa 28 bit.
3. Dựa trên bảng `SHIFT_SCHEDULE`, thực hiện dịch vòng trái hai nửa khóa theo số bit tương ứng của từng vòng.
4. Ghép hai nửa khóa thành chuỗi 56 bit.
5. Sử dụng hàm `permuted_choice_2()` để thực hiện PC-2 và thu được khóa con 48 bit.
6. Lặp lại quá trình trên 16 lần để tạo đủ 16 khóa con.

- Các khóa con được lưu trong một tuple theo thứ tự từ K1 đến K16. Kết quả này được sử dụng trong quá trình mã hóa và giải mã DES.
- Lưu đồ thuật toán: <br>
  ![Round Key DES](../assets/round_keys_des.png)
  <br>

### 5.4.4 Xây dựng hàm F và S-box

- Hàm F được triển khai trong `feistel_function()`. Hàm nhận nửa phải 32 bit và khóa con 48 bit, sau đó trả về kết quả 32 bit.
- Quá trình xử lý được chia thành các bước:

**Bước 1: Mở rộng dữ liệu**

- Hàm `expand_right_half()` sử dụng bảng E để mở rộng dữ liệu từ 32 bit lên 48 bit.

**Bước 2: XOR với khóa con**

- Kết quả mở rộng được thực hiện phép XOR với khóa con tương ứng của vòng hiện tại.

**Bước 3: Thay thế qua S-box**

- Hàm `substitute()` thực hiện phép thay thế thông qua tám S-box.
- Chương trình lần lượt lấy tám nhóm 6 bit từ đầu vào 48 bit. Với mỗi nhóm:
  - Hai bit ngoài cùng xác định hàng trong bảng S-box.
  - Bốn bit ở giữa xác định cột trong bảng S-box.
  - Giá trị tại vị trí tương ứng được chuyển thành 4 bit đầu ra.
- Sau khi xử lý đủ tám nhóm, chương trình thu được kết quả 32 bit.

**Bước 4: Hoán vị P**

- Hàm `permutation_p()` sử dụng bảng P để thay đổi vị trí các bit của kết quả S-box.
- Cuối cùng, hàm F trả về kết quả 32 bit để sử dụng trong phép XOR của vòng Feistel.
- Lưu đồ thuật toán: <br>
  ![F Funtion](../assets/f_function_des.png)
  <br>

### 5.4.5 Xây dựng hàm mã hóa và giải mã:

- Quá trình mã hóa và giải mã một khối dữ liệu được tổ chức trong hàm `_crypt_block()`.
- Hàm nhận các tham số:
  - `block`: Khối dữ liệu đầu vào 64 bit.
  - `key`: Khóa DES 64 bit.
  - `rounds`: Số vòng Feistel cần thực hiện.
  - `decrypt`: Xác định chế độ mã hóa hoặc giải mã.

- Quá trình xử lý:

1. Sinh 16 khóa con từ khóa đầu vào bằng `generate_round_keys()`.
2. Lựa chọn số lượng khóa con tương ứng với số vòng cần thực hiện.
3. Nếu ở chế độ giải mã, đảo ngược thứ tự các khóa con.
4. Thực hiện hoán vị đầu IP.
5. Chia khối dữ liệu thành hai nửa trái và phải, mỗi nửa 32 bit.
6. Lặp qua các khóa con và thực hiện biến đổi Feistel:

```math
\begin{aligned}
L_i &= R_{i-1}
\\
R_i &= L_{i-1} \oplus F(R_{i-1},K_i)
\end{aligned}

```

7. Sau vòng cuối, hoán đổi hai nửa dữ liệu.
8. Thực hiện hoán vị cuối FP để thu được kết quả 64 bit.

- Hai hàm `encrypt_block()` và `decrypt_block()` lần lượt gọi bộ xử lý chung với 16 vòng Feistel. Nhờ đặc điểm của cấu trúc Feistel, quá trình giải mã chỉ cần sử dụng các khóa con theo thứ tự ngược lại.
- Lưu đồ thuật toán mã hóa: <br>
  ![DES encryption](../assets/DES_encrypt.png)
  <br>
- Lưu đồ thuật toán giải mã: <br>
  ![DES decryption](../assets/DES_decrypt.png)
  <br>

### 5.4.6 Triển khai DES rút gọn

- Để phục vụ yêu cầu phân tích mật mã bằng phương pháp vét cạn, chương trình bổ sung khả năng thực hiện DES với số vòng nhỏ hơn 16.
- Hai hàm được sử dụng là:
- `encrypt_block_rounds()`: Mã hóa một khối dữ liệu với số vòng tùy chọn.
- `decrypt_block_rounds()`: Giải mã một khối dữ liệu với số vòng tùy chọn.
- Cả hai hàm sử dụng chung bộ xử lý `_crypt_block()`, trong đó tham số `rounds` quyết định số vòng Feistel được thực hiện.
- Trong phạm vi chương trình, DES rút gọn sử dụng các khóa con đầu tiên được sinh từ lịch khóa DES tiêu chuẩn. Khi giải mã, thứ tự các khóa con được đảo ngược.
- Cách triển khai này cho phép thử nghiệm thuật toán với số vòng từ 1 đến 16, đồng thời tạo cơ sở để xây dựng chương trình tấn công vét cạn trên một không gian khóa được giới hạn.

## 5.5 Phân tích mật mã bằng Brute Force

### 5.5.1. Nguyên lý tấn công Brute Force cho mật mã DES

- Đối với thuật toán DES, khóa đầu vào có kích thước 64 bit, nhưng sau khi thực hiện phép hoán vị PC-1, chỉ còn 56 bit khóa hiệu dụng. Do đó, không gian khóa của DES tiêu chuẩn có kích thước:

```math
N = 2^{56}

```

- Nếu thực hiện tấn công vét cạn trên toàn bộ không gian khóa, chương trình phải kiểm tra tối đa $2^{56}$ khóa ứng viên.
- Đối với mỗi khóa ứng viên, chương trình thực hiện giải mã hoặc mã hóa dữ liệu bằng khóa đó, sau đó so sánh kết quả với dữ liệu đã biết.
- Nếu kết quả trùng khớp, khóa ứng viên được xem là một khóa phù hợp với cặp bản rõ và bản mã đang xét.
- Trong phạm vi bài tập lớn, chương trình sử dụng phương pháp vét cạn trên phiên bản DES rút gọn nhằm giảm không gian tìm kiếm, giúp quá trình thử nghiệm có thể thực hiện được trong thời gian hợp lý.

### 5.5.2. Giới hạn không gian khóa

- Để giảm thời gian thực hiện tấn công, chương trình giới hạn không gian khóa bằng tham số `key_bits`.
- Khóa DES hiệu dụng có kích thước 56 bit. Trong chương trình, chỉ `key_bits` bit đầu tiên được phép thay đổi, các bit còn lại được cố định bằng 0.
- Gọi:
  - $k$: Số bit khóa được phép thay đổi.
  - $j$: Giá trị khóa ứng viên, với $0 \leq j < 2^k$.
  - $K_{\text{eff}}$: Khóa hiệu dụng 56 bit.
- Khóa hiệu dụng của mỗi ứng viên được tạo theo công thức:

```math
K_{\text{eff}} = j \times 2^{56-k}
```

- Do đó, số lượng khóa cần thử là:

```math
N = 2^k
```

- Trong trường hợp này, 8 bit đầu của khóa hiệu dụng được thay đổi, còn 48 bit phía sau được cố định bằng 0.
- Sau khi tạo khóa hiệu dụng 56 bit, chương trình chuyển đổi nó thành khóa DES 64 bit bằng cách đặt các vị trí tương ứng theo bảng PC-1. Tám bit parity được đặt bằng 0.
- Cần lưu ý rằng đây là phương pháp tìm kiếm trên một tập con của không gian khóa DES, không phải vét cạn toàn bộ $2^{56}$ khóa của DES tiêu chuẩn.

### 5.5.3. Quy trình tấn công Brute Force

- Chương trình thực hiện tấn công vét cạn DES rút gọn thông qua hàm `brute_force_des_reduced()` trong module `src/cryptanalysis/brute_force.py`.
- Đầu vào của hàm gồm:
  - `plaintext`: Khối bản rõ có kích thước 64 bit.
  - `ciphertext`: Khối bản mã có kích thước 64 bit.
  - `rounds`: Số vòng Feistel được sử dụng trong DES rút gọn.
  - `key_bits`: Số bit đầu của khóa hiệu dụng được phép thay đổi.
- Quá trình thực hiện:

1. Kiểm tra tính hợp lệ của bản rõ, bản mã, số vòng và số bit khóa.
2. Khởi tạo danh sách lưu các khóa ứng viên phù hợp.
3. Sinh lần lượt các giá trị ứng viên từ 0 đến $2^{key\_bits}-1$.
4. Dịch trái giá trị ứng viên để tạo khóa hiệu dụng 56 bit.
5. Chuyển khóa hiệu dụng thành khóa DES 64 bit.
6. Sử dụng khóa ứng viên để mã hóa bản rõ bằng DES rút gọn.
7. So sánh kết quả mã hóa với bản mã đầu vào.
8. Nếu hai giá trị trùng khớp, lưu khóa ứng viên vào danh sách kết quả.
9. Tiếp tục kiểm tra cho đến khi toàn bộ không gian khóa đã được duyệt.
10. Trả về danh sách các khóa phù hợp.

- Chương trình duyệt toàn bộ không gian khóa đã giới hạn thay vì dừng ngay khi tìm thấy kết quả đầu tiên. Vì vậy, kết quả trả về có thể chứa nhiều khóa phù hợp nếu có sự trùng khớp đầu ra.

- Lưu đồ thuật toán: <br>
  ![Brute Force DES](../assets/brute_force_des.png)

- Bảng kết quả thực nghiệm:

| Số bit khóa (key_bits) | Số khóa cần thử | Thời gian trung vị (giây) | Tìm thấy khóa |
| ---------------------- | --------------- | ------------------------- | ------------- |
| 8                      | 256             | 0.049807                  | Có            |
| 10                     | 1,024           | 0.205518                  | Có            |
| 12                     | 4,096           | 0.820439                  | Có            |
| 14                     | 16,384          | 3.296661                  | Có            |

