# Human-Centered Explainable Anomaly Detection for Smart Manufacturing in Industry 5.0: Theories, Applications and Case Studies

[English](README.md) · [Français](README.fr.md) · [Nederlands](README.nl.md) · **Tiếng Việt**

Chủ biên · Kim Phuc Tran  
Springer · 2026 · Springer Series in Reliability Engineering

[Sách tại Springer](https://link.springer.com/book/10.1007/978-3-032-13657-2) · [Mở thí nghiệm](https://kimphuctran.github.io/explainable-anomaly-detection/?lang=vi) · [Mô hình Python](lab.py) · [Bài tập](EXERCISES.md) · [BibTeX](book.bib)

## Động cơ bị hỏng hay chỉ đang chịu tải cao hơn?

Nhiệt độ và độ rung đều phụ thuộc vào tải của động cơ. Chấm điểm từng phép đo theo mốc cố định, sau đó xét tải thực tế. Bình phương của mỗi phần dư đóng góp vào điểm cảnh báo.

[![Thí nghiệm với các thông số ban đầu](preview.webp)](https://kimphuctran.github.io/explainable-anomaly-detection/?lang=vi)

Khi tính đến tải thực tế, điểm cảnh báo của trường hợp tải cao giảm từ 60,56 xuống 0,10. Với trường hợp hỗn hợp, điểm tăng từ 2,44 lên 10,25.

So sánh trường hợp tải cao với trường hợp hỗn hợp. Xác định kênh đóng góp nhiều điểm nhất. Quan sát bổ sung nào sẽ giúp bạn chẩn đoán nguyên nhân?

## Tái lập ví dụ

[Tải bài thực hành](https://github.com/kimphuctran/explainable-anomaly-detection/archive/refs/heads/master.zip), giải nén rồi mở cửa sổ dòng lệnh trong thư mục chứa `lab.py`. Dùng Python 3.10 trở lên. Mô hình chỉ sử dụng thư viện chuẩn.

```sh
python lab.py
python lab.py --csv results.csv
python -m unittest -v
python lab.py --help
```

Mở `index.html` để thực hành ngoại tuyến. Chọn **Ghim để so sánh**, di chuyển thanh trượt rồi so sánh các cột mới với vạch đen. Mục **Tái hiện cấu hình này bằng Python** cho biết lệnh tương ứng với thông số đã chọn. Tệp CSV giữ nguyên các kết quả chưa làm tròn.

Để tính lại mọi cấu hình và tạo lại `index.html`, chạy `python tools/build.py` tại thư mục gốc của kho mã. Chương trình đọc [thông tin sách](book.json) rồi chạy `lab.py` cho từng cấu hình.

## Thông tin sách

ISBN bản in 978-3-032-13656-5 · ISBN bản điện tử 978-3-032-13657-2 · [DOI 10.1007/978-3-032-13657-2](https://doi.org/10.1007/978-3-032-13657-2)

Tên tác giả hoặc chủ biên ở trên thuộc về cuốn sách. Bài thực hành độc lập này dùng dữ liệu mô phỏng, không trích nội dung hay kết quả nghiên cứu từ các chương sách.

[Tất cả bài thực hành](https://kimphuctran.github.io/book-labs/?lang=vi) · [Sách và kỷ yếu hội nghị](https://sites.google.com/view/kim-phuc-tran#h.xxx9knt3r6xg)
