# Phân tích Cây Quyết Định - GDP Growth Data
# Decision Tree Analysis for GDP Growth

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.preprocessing import LabelEncoder
import warnings
warnings.filterwarnings('ignore')

# Thiết lập font tiếng Việt cho matplotlib
plt.rcParams['font.sans-serif'] = ['Arial Unicode MS', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

print("="*70)
print("PHÂN TÍCH CÂY QUYẾT ĐỊNH - GDP GROWTH DATA")
print("Decision Tree Analysis - GDP Growth Rates")
print("="*70)

# 1. ĐỌC DỮ LIỆU / LOAD DATA
print("\n[1] Đang đọc dữ liệu...")
gdp_data = pd.read_csv('API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_40824.csv', skiprows=4)
metadata = pd.read_csv('Metadata_Country_API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_40824.csv')

print(f"   - Số lượng quốc gia/vùng: {len(gdp_data)}")
print(f"   - Các năm dữ liệu: {gdp_data.columns[4]:s} đến {gdp_data.columns[-1]:s}")

# 2. TIỀN XỬ LÝ DỮ LIỆU / DATA PREPROCESSING
print("\n[2] Tiền xử lý dữ liệu...")

# Merge với metadata để có thêm thông tin Region và IncomeGroup
gdp_data = gdp_data.merge(metadata[['Country Code', 'Region', 'IncomeGroup']], 
                          on='Country Code', how='left')

# Lọc các quốc gia có đủ dữ liệu (loại bỏ các vùng tổng hợp)
gdp_data = gdp_data[gdp_data['Region'].notna() & (gdp_data['Region'] != '')]

print(f"   - Số quốc gia sau khi lọc: {len(gdp_data)}")

# Lấy dữ liệu 10 năm gần nhất
recent_years = [str(year) for year in range(2015, 2025)]
available_years = [year for year in recent_years if year in gdp_data.columns]

print(f"   - Phân tích dữ liệu từ năm: {', '.join(available_years)}")

# 3. TẠO FEATURES CHO MÔ HÌNH / CREATE FEATURES
print("\n[3] Tạo đặc trưng cho mô hình...")

# Tính toán các đặc trưng thống kê
features_data = []

for idx, row in gdp_data.iterrows():
    country_name = row['Country Name']
    country_code = row['Country Code']
    region = row['Region']
    income_group = row['IncomeGroup']
    
    # Lấy giá trị GDP growth cho các năm có sẵn
    gdp_values = [row[year] for year in available_years if pd.notna(row[year])]
    
    if len(gdp_values) >= 5:  # Chỉ lấy các quốc gia có ít nhất 5 năm dữ liệu
        features_data.append({
            'Country': country_name,
            'Code': country_code,
            'Region': region,
            'IncomeGroup': income_group,
            'Avg_Growth': np.mean(gdp_values),
            'Std_Growth': np.std(gdp_values),
            'Min_Growth': np.min(gdp_values),
            'Max_Growth': np.max(gdp_values),
            'Median_Growth': np.median(gdp_values),
            'Recent_Growth': gdp_values[-1] if len(gdp_values) > 0 else np.nan
        })

df_features = pd.DataFrame(features_data)
print(f"   - Số quốc gia với đủ dữ liệu: {len(df_features)}")

# 4. PHÂN LOẠI MỨC TĂNG TRƯỞNG / CLASSIFY GROWTH LEVELS
print("\n[4] Phân loại mức tăng trưởng...")

# Tạo nhãn dựa trên mức tăng trưởng trung bình
def classify_growth(avg_growth):
    if avg_growth < 0:
        return 'Suy giảm'  # Negative
    elif avg_growth < 2:
        return 'Chậm'  # Slow
    elif avg_growth < 4:
        return 'Trung bình'  # Moderate
    else:
        return 'Cao'  # High

df_features['Growth_Level'] = df_features['Avg_Growth'].apply(classify_growth)

print("\n   Phân bố nhãn:")
print(df_features['Growth_Level'].value_counts())

# 5. CHUẨN BỊ DỮ LIỆU CHO MÔ HÌNH / PREPARE DATA FOR MODEL
print("\n[5] Chuẩn bị dữ liệu cho mô hình...")

# Encode categorical variables
le_region = LabelEncoder()
le_income = LabelEncoder()

df_features['Region_Encoded'] = le_region.fit_transform(df_features['Region'])
df_features['Income_Encoded'] = le_income.fit_transform(df_features['IncomeGroup'].fillna('Unknown'))

# Chọn features cho model
feature_columns = ['Avg_Growth', 'Std_Growth', 'Min_Growth', 'Max_Growth', 
                   'Median_Growth', 'Region_Encoded', 'Income_Encoded']

X = df_features[feature_columns]
y = df_features['Growth_Level']

# Chia dữ liệu train/test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

print(f"   - Tập train: {len(X_train)} mẫu")
print(f"   - Tập test: {len(X_test)} mẫu")

# 6. XÂY DỰNG MÔ HÌNH CÂY QUYẾT ĐỊNH / BUILD DECISION TREE
print("\n[6] Xây dựng mô hình Cây Quyết Định...")

dt_classifier = DecisionTreeClassifier(
    max_depth=4,
    min_samples_split=5,
    min_samples_leaf=2,
    random_state=42
)

dt_classifier.fit(X_train, y_train)
print("   ✓ Huấn luyện hoàn tất!")

# 7. ĐÁNH GIÁ MÔ HÌNH / EVALUATE MODEL
print("\n[7] Đánh giá mô hình...")

y_pred = dt_classifier.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print(f"\n   Độ chính xác (Accuracy): {accuracy:.2%}")
print("\n   Báo cáo phân loại:")
print(classification_report(y_test, y_pred))

# 8. HIỂN THỊ FEATURE IMPORTANCE / FEATURE IMPORTANCE
print("\n[8] Mức độ quan trọng của đặc trưng:")
feature_importance = pd.DataFrame({
    'Feature': feature_columns,
    'Importance': dt_classifier.feature_importances_
}).sort_values('Importance', ascending=False)

print(feature_importance.to_string(index=False))

# 9. VẼ BIỂU ĐỒ / VISUALIZATION
print("\n[9] Tạo biểu đồ trực quan...")

# Figure 1: Decision Tree
plt.figure(figsize=(20, 10))
plot_tree(dt_classifier, 
          feature_names=feature_columns,
          class_names=dt_classifier.classes_,
          filled=True,
          fontsize=10,
          rounded=True)
plt.title('Cây Quyết Định - Phân loại Tăng trưởng GDP\nDecision Tree - GDP Growth Classification', 
          fontsize=16, pad=20)
plt.tight_layout()
plt.savefig('decision_tree_visualization.png', dpi=300, bbox_inches='tight')
print("   ✓ Đã lưu: decision_tree_visualization.png")

# Figure 2: Feature Importance
plt.figure(figsize=(10, 6))
plt.barh(feature_importance['Feature'], feature_importance['Importance'], color='steelblue')
plt.xlabel('Mức độ quan trọng / Importance', fontsize=12)
plt.ylabel('Đặc trưng / Feature', fontsize=12)
plt.title('Mức độ quan trọng của các đặc trưng\nFeature Importance', fontsize=14)
plt.tight_layout()
plt.savefig('feature_importance.png', dpi=300, bbox_inches='tight')
print("   ✓ Đã lưu: feature_importance.png")

# Figure 3: Confusion Matrix
plt.figure(figsize=(8, 6))
cm = confusion_matrix(y_test, y_pred, labels=dt_classifier.classes_)
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
            xticklabels=dt_classifier.classes_,
            yticklabels=dt_classifier.classes_)
plt.title('Ma trận nhầm lẫn / Confusion Matrix', fontsize=14)
plt.ylabel('Nhãn thực tế / Actual', fontsize=12)
plt.xlabel('Nhãn dự đoán / Predicted', fontsize=12)
plt.tight_layout()
plt.savefig('confusion_matrix.png', dpi=300, bbox_inches='tight')
print("   ✓ Đã lưu: confusion_matrix.png")

# Figure 4: Growth Distribution by Region
plt.figure(figsize=(12, 6))
df_features.boxplot(column='Avg_Growth', by='Region', figsize=(12, 6))
plt.title('Phân bố Tăng trưởng GDP theo Khu vực\nGDP Growth Distribution by Region')
plt.suptitle('')
plt.xlabel('Khu vực / Region', fontsize=12)
plt.ylabel('Tăng trưởng TB (%) / Avg Growth (%)', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('growth_by_region.png', dpi=300, bbox_inches='tight')
print("   ✓ Đã lưu: growth_by_region.png")

# 10. DỰ ĐOÁN VÀ PHÂN TÍCH / PREDICTION & ANALYSIS
print("\n[10] Một số ví dụ dự đoán:")
sample_indices = df_features.sample(5).index

for idx in sample_indices:
    country = df_features.loc[idx, 'Country']
    region = df_features.loc[idx, 'Region']
    actual = df_features.loc[idx, 'Growth_Level']
    features = X.loc[idx].values.reshape(1, -1)
    predicted = dt_classifier.predict(features)[0]
    
    print(f"\n   • {country} ({region})")
    print(f"     Thực tế: {actual} | Dự đoán: {predicted}")
    print(f"     Tăng trưởng TB: {df_features.loc[idx, 'Avg_Growth']:.2f}%")

print("\n" + "="*70)
print("HOÀN THÀNH PHÂN TÍCH!")
print("="*70)
print("\nCác file đã tạo:")
print("  1. decision_tree_visualization.png - Sơ đồ cây quyết định")
print("  2. feature_importance.png - Mức độ quan trọng đặc trưng")
print("  3. confusion_matrix.png - Ma trận nhầm lẫn")
print("  4. growth_by_region.png - Phân bố tăng trưởng theo khu vực")
print("\n")
