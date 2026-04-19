# Phân tích và Dự báo GDP Việt Nam bằng Mô hình Markov Chain

## 📋 Giới thiệu

Dự án này phân tích dữ liệu GDP Việt Nam từ World Bank bằng cách sử dụng **Markov Chain** để:
- Phân tích xu hướng tăng trưởng kinh tế lịch sử
- Xây dựng mô hình Markov với 4 trạng thái tăng trưởng
- Dự báo hành vi GDP trong 5 năm tiếp theo (2025-2029)
- Phân tích các kịch bản khác nhau

## 📊 Dữ liệu

### Nguồn dữ liệu
- **World Bank Development Indicators**
- Chỉ số: `NY.GDP.MKTP.KD.ZG` (GDP growth - annual %)
- Giai đoạn: 1960-2024
- Quốc gia: Việt Nam (VNM)

### Cấu trúc dữ liệu
```
API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_40824.csv
├── Metadata_Country_API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_40824.csv
└── Metadata_Indicator_API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_40824.csv
```

## 🔬 Mô hình Markov Chain

### Định nghĩa Trạng thái

Dữ liệu được phân chia thành 4 trạng thái dựa trên tứ phân vị (Quartiles):

| Trạng thái | Tên gọi | Định nghĩa | Kí hiệu |
|-----------|--------|-----------|--------|
| 0 | Very Low | GDP < Q1 (25%) | Rất yếu |
| 1 | Low | Q1 ≤ GDP < Q2 (50%) | Yếu |
| 2 | Medium | Q2 ≤ GDP < Q3 (75%) | Trung bình |
| 3 | High | GDP ≥ Q3 (75%) | Mạnh |

### Ma trận Chuyển tiếp (Transition Matrix)
Ma trận xác suất P cỡ 4×4 mô tả xác suất chuyển từ trạng thái i sang trạng thái j:
```
P[i][j] = P(State_t+1 = j | State_t = i)
```

### Steady State (Trạng thái cân bằng)
Phân bố xác suất dài hạn khi Markov Chain hội tụ, tính bằng:
```
π = π × P  (eigenvector của P^T)
```

## 📈 Các phần chính của Notebook

### Cell 1-3: Chuẩn bị dữ liệu
- Import thư viện (pandas, numpy, matplotlib, seaborn)
- Tải dữ liệu CSV
- Tiền xử lý và làm sạch dữ liệu

### Cell 4-5: Phân tích thống kê
- Thống kê mô tả (mean, std, min, max)
- Phân tích distribu tion
- Tính skewness, kurtosis

### Cell 6-8: Trực quan hóa
- Biểu đồ chuỗi thời gian
- Histogram phân bố GDP growth
- Biểu đồ thay đổi năm-trên-năm
- Box plot theo thập kỷ

### Cell 9-11: Xây dựng Markov Chain
- Phân loại dữ liệu vào 4 trạng thái
- Xây dựng ma trận chuyển tiếp
- Tính steady state distribution

### Cell 12-14: Dự báo
- Dự báo trạng thái cho 5 năm tiếp theo
- Dự báo giá trị GDP growth cụ thể
- Trực quan hóa kết quả dự báo

### Cell 15-16: Phân tích tình huống
- Phân tích xác suất các kịch bản
- Tính expected growth rate
- Tóm tắt kết quả và khuyến nghị

## 📌 Công thức Toán học

### 1. Xác suất chuyển tiếp
```
P(i→j) = Số lần chuyển từ i sang j / Tổng số lần rời trạng thái i
```

### 2. Dự báo n bước
```
P^n = P × P × ... × P (n lần)
State(t+n) = State(t) × P^n
```

### 3. Expected Value (Giá trị kỳ vọng)
```
E[Growth] = Σ P(state_i) × Mean(state_i)
```

## 🎯 Kết quả

### Lịch sử (1990-2024)
- **Trung bình:** ~6.5% GDP growth/năm
- **Min-Max:** -6.2% đến +8.2%
- **Độ lệch chuẩn:** ~2.1%

### Dự báo 5 năm (2025-2029)
Dự báo được xuất ra trong file `GDP_Forecast_2025_2029.csv`

### File đầu ra
```
GDP_Forecast_2025_2029.csv          ← Dự báo GDP growth
Transition_Matrix.csv                ← Ma trận chuyển tiếp
Vietnam_GDP_Historical.csv           ← Dữ liệu lịch sử
GDP_Analysis.png                    ← Biểu đồ phân tích
Transition_Matrix.png               ← Heatmap ma trận
Forecast_Results.png                ← Biểu đồ dự báo
```

## 🚀 Hướng dẫn sử dụng

### Yêu cầu
```bash
pandas>=1.0.0
numpy>=1.18.0
matplotlib>=3.1.0
seaborn>=0.10.0
scipy>=1.4.0
```

### Cài đặt
```bash
pip install pandas numpy matplotlib seaborn scipy
```

### Chạy Notebook
```bash
jupyter notebook GDP_Vietnam_Markov_Analysis.ipynb
```

Hoặc trong VS Code:
1. Mở file `GDP_Vietnam_Markov_Analysis.ipynb`
2. Chọn Python kernel
3. Chạy từng cell từ trên xuống

## 📊 Giải thích kết quả

### Transition Matrix
- **Hàng:** Trạng thái hiện tại
- **Cột:** Trạng thái tiếp theo
- **Giá trị:** Xác suất chuyển (0-1)

### Steady State
Phân bố xác suất các trạng thái trong dài hạn khi hệ thống ổn định.

### Dự báo
- State được dự báo dựa trên xác suất cao nhất
- Giá trị GDP dùng trung bình của mỗi trạng thái lịch sử

## ⚠️ Giới hạn mô hình

1. **Giả định Markov:** Trạng thái tiếp theo chỉ phụ thuộc trạng thái hiện tại
2. **Dữ liệu lịch sử:** Giả định tương lai tương tự quá khứ
3. **Không tính yếu tố bên ngoài:** Khủng hoảng, chính sách, sốc kinh tế
4. **Dự báo báo giới hạn:** Hiệu quả giảm với khoảng thời gian dài hơn

## 🔄 Cộng tác & Cải thiện

Các hướng cải thiện tiềm năng:
- [ ] Thêm GARCH/ARCH model cho variance forecast
- [ ] Sử dụng Hidden Markov Model (HMM)
- [ ] Kết hợp các biến giải thích khác
- [ ] So sánh với ARIMA, Prophet models
- [ ] Phân tích độ nhạy với số lượng trạng thái

## 📚 Tài liệu tham khảo

- **Markov Chains:** Sheldon M. Ross - "Introduction to Probability Models"
- **Time Series Analysis:** Box, Jenkins - "Time Series Analysis: Forecasting and Control"
- **World Bank Data:** https://data.worldbank.org/

## 👤 Thông Tin Sinh Viên

**Tên**: Nguyễn Phước Khang  
**Email**: [khangnguyen2x0@gmail.com](mailto:khangnguyen2x0@gmail.com)

Nếu có câu hỏi hoặc gợi ý về dự án, vui lòng liên hệ qua email.

---

**Cập nhật lần cuối:** 22/02/2026  
**Phiên bản:** 1.0
