# PHAN TICH

## 1. Vi sao largest([]) gay loi?

Ma cu chi co truong hop co so `len(transactions) == 1`. Voi danh sach rong, dieu kien nay sai. Chuong trinh tiep tuc truy cap `transactions[0]`, nhung danh sach rong khong co chi so 0 nen phat sinh `IndexError`.

Can them truong hop co so cho danh sach rong:

if len(transactions) == 0:
    return None

Truong hop danh sach co mot phan tu van duoc xu ly rieng:

if len(transactions) == 1:
    return transactions[0]


## 2. Cay loi goi cua ma hien tai

Ma cu goi `largest(transactions[1:])` hai lan trong moi tang, tru khi nhanh so sanh tra ve ngay.

### Voi list tang dan `[1, 2, 3]`

Vi phan tu dau nho hon gia tri lon nhat cua phan con lai, moi tang goi de quy lan thu nhat de so sanh, sau do goi lan thu hai de tra ket qua.

Tong so loi goi, tinh ca loi goi ban dau: 7.

### Voi list giam dan `[3, 2, 1]`

Tai moi tang, phan tu dau lon hon gia tri lon nhat cua phan con lai nen ham tra ve ngay, khong goi de quy lan thu hai.

Tong so loi goi: 3.

## 3. Dem loi goi voi list tang dan

Voi list tang dan, dieu kien `if` sai, do do loi goi de quy bi lap lai tai cau `return largest(transactions[1:])`. So loi goi tuan theo cong thuc:

`T(n) = 2T(n - 1) + 1`, voi `T(1) = 1`.

=> T(n) = 2^n - 1`.

Voi list giam dan, phep so sanh dung o moi tang va ham chi goi de quy mot lan moi tang. So loi goi la n, nen list giam dan chay nhanh hon nhieu.

## 4. Sua phan ghep va do phuc tap

Sau khi goi de quy mot lan, luu ket qua vao bien `largest_rest`, sau do dung bien nay de so sanh va tra ket qua. List dai n can n loi goi ham, tinh ca loi goi ban dau.

- Do phuc tap thoi gian cua phan de quy: O(n).
- Moi loi goi tao lat cat transactions[1:] co do dai lan luot n-1, n-2, ..., 1, 0.
- Tong so phan tu duoc sao chep: (n-1) + (n-2) + ... + 1 = n(n-1)/2, tuong ung O(n^2) chi phi sao chep.
- Khi n chi vai tram, chi phi sao chep nay thuong van chap nhan duoc trong bai tap. Neu du lieu lon hon, co the dung de quy voi chi so de tranh tao lat cat, nhung bai nay yeu cau giu cach de quy tren lat cat.