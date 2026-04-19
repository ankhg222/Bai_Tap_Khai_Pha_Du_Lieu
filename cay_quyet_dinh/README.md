# 🌳 Phân tích Cây Quyết Định - GDP Growth Data
# Decision Tree Analysis - GDP Growth Rates

Dự án phân tích và phân loại các quốc gia dựa trên mức tăng trưởng GDP sử dụng thuật toán **Cây Quyết Định (Decision Tree)**.

---

## 📋 Mục lục / Table of Contents

- [Giới thiệu](#giới-thiệu)
- [Dữ liệu](#dữ-liệu)
- [Cài đặt](#cài-đặt)
- [Sử dụng](#sử-dụng)
- [Kết quả](#kết-quả)
- [Cấu trúc dự án](#cấu-trúc-dự-án)
- [Phương pháp](#phương-pháp)
- [Yêu cầu hệ thống](#yêu-cầu-hệ-thống)

---

## 🎯 Giới thiệu

Dự án này sử dụng **Machine Learning** với thuật toán **Decision Tree Classifier** để:
- Phân loại các quốc gia theo mức tăng trưởng GDP
- Xác định các yếu tố quan trọng ảnh hưởng đến tăng trưởng kinh tế
- Trực quan hóa quy trình ra quyết định của mô hình
- So sánh tăng trưởng giữa các khu vực địa lý và nhóm thu nhập

### Mục tiêu phân tích:
✅ Phân loại quốc gia vào 4 nhóm: **Suy giảm**, **Chậm**, **Trung bình**, **Cao**  
✅ Đạt độ chính xác **>95%** trong phân loại  
✅ Trực quan hóa cây quyết định và các kết quả phân tích

---

## 📊 Dữ liệu

### Nguồn dữ liệu
- **Tên**: World Development Indicators - GDP Growth (annual %)
- **Nguồn**: World Bank
- **Chỉ số**: NY.GDP.MKTP.KD.ZG
- **Thời gian**: 1960 - 2024
- **Phạm vi phân tích**: 2015 - 2024 (10 năm gần nhất)

### Files dữ liệu
```
📁 cay_quyet_dinh/
├── API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_40824.csv
├── Metadata_Country_API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_40824.csv
└── Metadata_Indicator_API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_40824.csv
```

### Thông tin dữ liệu
- **Số lượng quốc gia**: 210+ quốc gia có đủ dữ liệu
- **Các đặc trưng**: Region, Income Group, GDP Growth Statistics
- **Nhãn phân loại**: 4 mức tăng trưởng

---

## 🛠️ Cài đặt

### 1. Clone hoặc tải dự án
```bash
cd E:\KhaiPhaDuLieu\cay_quyet_dinh
```

### 2. Cài đặt các thư viện cần thiết
```bash
pip install pandas numpy matplotlib seaborn scikit-learn jupyter
```

Hoặc sử dụng file requirements.txt:
```bash
pip install -r requirements.txt
```

### 3. Kiểm tra cài đặt
```bash
python -c "import pandas, sklearn, matplotlib; print('✓ Cài đặt thành công!')"
```

---

## 🚀 Sử dụng

### Chạy script Python
```bash
python decision_tree_gdp.py
```

**Output:**
- 4 file biểu đồ PNG
- Kết quả phân tích in ra console
- Độ chính xác và các metrics đánh giá

### Chạy Jupyter Notebook
```bash
jupyter notebook decision_tree_gdp.ipynb
```

**Notebook bao gồm:**
- 14 cells chia theo từng bước phân tích
- Markdown giải thích chi tiết
- Trực quan hóa tương tác
- Kết quả có thể chỉnh sửa và thử nghiệm

---

## 📈 Kết quả

### Hiệu suất mô hình
```
✓ Độ chính xác (Accuracy): 96.83%
✓ Precision: 0.97
✓ Recall: 0.97
✓ F1-Score: 0.97
```

### Phân loại tăng trưởng
| Mức tăng trưởng | Tiêu chí | Số lượng quốc gia |
|-----------------|----------|-------------------|
| 🔴 **Suy giảm** | < 0% | ~18 quốc gia |
| 🟡 **Chậm** | 0% - 2% | ~62 quốc gia |
| 🟢 **Trung bình** | 2% - 4% | ~80 quốc gia |
| 🔵 **Cao** | > 4% | ~50 quốc gia |

### Feature Importance
1. **Avg_Growth** (100%) - Tăng trưởng trung bình
2. Std_Growth, Min_Growth, Max_Growth, Median_Growth
3. Region_Encoded, Income_Encoded

### Biểu đồ tạo ra
1. `decision_tree_visualization.png` - Sơ đồ cây quyết định
2. `feature_importance.png` - Mức độ quan trọng đặc trưng
3. `confusion_matrix.png` - Ma trận nhầm lẫn
4. `growth_by_region.png` - Phân bố tăng trưởng theo khu vực

---

## 📁 Cấu trúc dự án

```
cay_quyet_dinh/
│
├── 📄 README.md                          # File này
├── 📓 decision_tree_gdp.ipynb           # Jupyter Notebook
├── 🐍 decision_tree_gdp.py              # Script Python
│
├── 📊 Dữ liệu CSV
│   ├── API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_40824.csv
│   ├── Metadata_Country_API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_40824.csv
│   └── Metadata_Indicator_API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_40824.csv
│
└── 📈 Kết quả (sau khi chạy)
    ├── decision_tree_visualization.png
    ├── feature_importance.png
    ├── confusion_matrix.png
    └── growth_by_region.png
```

---

## 🔬 Phương pháp

### 1. Thu thập và tiền xử lý
- Đọc dữ liệu GDP từ World Bank
- Lọc các quốc gia có đủ dữ liệu (≥5 năm)
- Merge với metadata (Region, Income Group)
- Lấy dữ liệu 10 năm gần nhất (2015-2024)

### 2. Feature Engineering
Tạo các đặc trưng thống kê:
- **Avg_Growth**: Tăng trưởng trung bình
- **Std_Growth**: Độ lệch chuẩn
- **Min_Growth**: Tăng trưởng thấp nhất
- **Max_Growth**: Tăng trưởng cao nhất
- **Median_Growth**: Trung vị tăng trưởng
- **Region_Encoded**: Mã hóa khu vực
- **Income_Encoded**: Mã hóa nhóm thu nhập

### 3. Phân loại
Tạo nhãn dựa trên tăng trưởng trung bình:
```python
if avg_growth < 0: 'Suy giảm'
elif avg_growth < 2: 'Chậm'
elif avg_growth < 4: 'Trung bình'
else: 'Cao'
```

### 4. Huấn luyện mô hình
- **Thuật toán**: Decision Tree Classifier
- **Train/Test Split**: 70% / 30%
- **Hyperparameters**:
  - max_depth = 4
  - min_samples_split = 5
  - min_samples_leaf = 2
  - random_state = 42

### 5. Đánh giá và Trực quan hóa
- Classification Report
- Confusion Matrix
- Feature Importance
- Decision Tree Visualization
- Regional Analysis

---

## 💻 Yêu cầu hệ thống

### Phần mềm
- Python 3.8+
- Jupyter Notebook (tùy chọn)

### Thư viện Python
```txt
pandas >= 1.3.0
numpy >= 1.21.0
matplotlib >= 3.4.0
seaborn >= 0.11.0
scikit-learn >= 1.0.0
```

### Phần cứng
- RAM: ≥ 4GB
- Disk: ≥ 100MB trống
- Processor: Bất kỳ CPU hiện đại

---

## 📝 Ghi chú

### Ưu điểm của Decision Tree
✅ Dễ hiểu và giải thích  
✅ Trực quan hóa được quy trình ra quyết định  
✅ Không cần chuẩn hóa dữ liệu  
✅ Xử lý tốt dữ liệu phi tuyến tính  
✅ Xác định được feature quan trọng

### Hạn chế
⚠️ Dễ overfitting nếu không kiểm soát độ sâu  
⚠️ Không ổn định với dữ liệu thay đổi nhỏ  
⚠️ Thiên vị với các class không cân bằng

### Cải tiến có thể thực hiện
- Sử dụng Random Forest để tăng độ ổn định
- Thử nghiệm với các ngưỡng phân loại khác
- Thêm các features từ dữ liệu kinh tế khác
- Cross-validation để đánh giá tốt hơn
- Grid Search để tối ưu hyperparameters

---

## 📚 Tham khảo

- [World Bank Open Data](https://data.worldbank.org/)
- [Scikit-learn Documentation](https://scikit-learn.org/stable/)
- [Decision Trees - Scikit-learn](https://scikit-learn.org/stable/modules/tree.html)

---

## 👨‍💻 Tác giả

Dự án học tập về **Khai phá Dữ liệu** - Phân tích Cây Quyết Định

---

## 📄 License

Dự án này được tạo ra cho mục đích học tập và nghiên cứu.

---

**🌟 Chúc bạn phân tích thành công!**

*Last updated: February 22, 2026*
