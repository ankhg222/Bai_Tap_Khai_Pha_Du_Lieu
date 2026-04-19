# Bai Tap Khai Pha Du Lieu

## Tong quan
Thu muc nay tong hop cac bai tap Khai pha Du lieu, gom 2 huong chinh:
- Phan tich benh than man tinh (CKD) voi nhieu mo hinh hoc may va khai pha du lieu.
- Phan tich va du bao tang truong GDP (Decision Tree, Markov Chain).

Du an duoc to chuc chu yeu bang Jupyter Notebook, kem theo du lieu ARFF/CSV va mot so script Python.

## Cau truc thu muc

```text
baitap/
|-- .venv/
|-- bayes_classification_ckd.ipynb
|-- BIRCH_CKD.ipynb
|-- Chronic_Kidney_Disease_ANN.ipynb
|-- ckd_apriori_fpgrowth.ipynb
|-- CKD_Preprocessing_PCA_Embedding.ipynb
|-- ckd_random_forest_local.ipynb
|-- DIANA_CURE_CKD.ipynb
|-- kmeans_Pam_ckd_notebook.ipynb
|-- OPTICS_DBSCAN_CKD.ipynb
|-- SVM_SVR_CKD_Analysis.ipynb
|-- Chronic_Kidney_Disease/
|   |-- chronic_kidney_disease.arff
|   |-- chronic_kidney_disease_full.arff
|   `-- chronic_kidney_disease.info.txt
|-- cay_quyet_dinh/
|   |-- decision_tree_gdp.ipynb
|   |-- decision_tree_gdp.py
|   |-- README.md
|   |-- requirements.txt
|   `-- cac file du lieu World Bank + metadata
`-- Markov/
    |-- GDP_Vietnam_Markov_Analysis.ipynb
    |-- README.md
    |-- Transition_Matrix.csv
    |-- GDP_Forecast_2025_2029.csv
    `-- cac file du lieu World Bank + anh ket qua
```

## Mo ta nhanh tung notebook CKD (thu muc goc)

1. `bayes_classification_ckd.ipynb`
- Muc tieu: Phan loai CKD bang Naive Bayes.
- Ky thuat: GaussianNB, CategoricalNB, MultinomialNB, danh gia ROC-AUC, confusion matrix.
- Du lieu chinh: `Chronic_Kidney_Disease/chronic_kidney_disease.arff`.

2. `BIRCH_CKD.ipynb`
- Muc tieu: Phan cum CKD bang BIRCH.
- Ky thuat: Birch clustering, silhouette score, PCA de truc quan.
- Du lieu chinh: `Chronic_Kidney_Disease/chronic_kidney_disease_full.arff`.

3. `Chronic_Kidney_Disease_ANN.ipynb`
- Muc tieu: Phan loai CKD bang mang neuron nhan tao.
- Ky thuat: Keras/TensorFlow (Dense, Dropout, EarlyStopping, ReduceLROnPlateau).
- Du lieu chinh: `Chronic_Kidney_Disease/chronic_kidney_disease_full.arff`.

4. `ckd_apriori_fpgrowth.ipynb`
- Muc tieu: Khai pha luat ket hop cho CKD.
- Ky thuat: Apriori, FP-Growth, association rules (mlxtend).
- Du lieu chinh: `Chronic_Kidney_Disease/chronic_kidney_disease.arff`.

5. `CKD_Preprocessing_PCA_Embedding.ipynb`
- Muc tieu: Tien xu ly va giam chieu du lieu CKD.
- Ky thuat: PCA, t-SNE, UMAP, chuan hoa va ma hoa.
- Luu y: Notebook nay co the dung duong dan tuyet doi khac so voi cac notebook con lai.

6. `ckd_random_forest_local.ipynb`
- Muc tieu: Phan loai CKD bang Random Forest.
- Ky thuat: RandomForestClassifier, pipeline (imputer + one-hot encoding), feature importance.
- Du lieu chinh: tu thu muc `Chronic_Kidney_Disease/`.

7. `DIANA_CURE_CKD.ipynb`
- Muc tieu: Phan cum phan cap cho CKD.
- Ky thuat: DIANA (tu cai dat), CURE (pyclustering), silhouette score, PCA visualization.
- Du lieu chinh: `Chronic_Kidney_Disease/chronic_kidney_disease_full.arff`.

8. `kmeans_Pam_ckd_notebook.ipynb`
- Muc tieu: So sanh phan cum K-Means/PAM tren du lieu CKD.
- Ky thuat: KMeans, Elbow method, silhouette score, ARI, PCA.
- Luu y: Ten file co PAM, can kiem tra trong notebook de xac nhan muc do trien khai PAM.

9. `OPTICS_DBSCAN_CKD.ipynb`
- Muc tieu: Phan cum theo mat do tren CKD.
- Ky thuat: DBSCAN, OPTICS, NMI/ARI/silhouette, reachability plot.
- Du lieu chinh: `Chronic_Kidney_Disease/chronic_kidney_disease.arff`.

10. `SVM_SVR_CKD_Analysis.ipynb`
- Muc tieu: Vua phan loai (SVM) vua hoi quy (SVR) tren CKD.
- Ky thuat: SVC/SVR, GridSearchCV, StandardScaler, StratifiedKFold.
- Luu y: Co kha nang dung duong dan tuyet doi den dataset o thu muc khac.

## Cac thu muc con quan trong

### 1) `Chronic_Kidney_Disease/`
Thu muc du lieu goc cho nhom bai toan CKD:
- `chronic_kidney_disease.arff`
- `chronic_kidney_disease_full.arff`
- `chronic_kidney_disease.info.txt`

### 2) `cay_quyet_dinh/`
Bai toan phan loai quoc gia theo tang truong GDP (World Bank):
- Notebook: `decision_tree_gdp.ipynb`
- Script: `decision_tree_gdp.py`
- Tai lieu chi tiet: `cay_quyet_dinh/README.md`
- Thu vien: xem `cay_quyet_dinh/requirements.txt`

### 3) `Markov/`
Bai toan phan tich va du bao GDP Viet Nam bang Markov Chain:
- Notebook: `GDP_Vietnam_Markov_Analysis.ipynb`
- Dau ra mau: `Transition_Matrix.csv`, `GDP_Forecast_2025_2029.csv`
- Tai lieu chi tiet: `Markov/README.md`

## Huong dan chay nhanh

## 1. Tao moi truong
Khuyen nghi su dung virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

## 2. Cai dat thu vien
Neu chay nhieu notebook CKD, co the cai bo thu vien tong hop:

```bash
pip install pandas numpy scipy matplotlib seaborn scikit-learn jupyter mlxtend pyclustering liac-arff umap-learn tensorflow
```

Neu chi lam bai cay quyet dinh GDP:

```bash
pip install -r cay_quyet_dinh/requirements.txt
```

## 3. Mo notebook

```bash
jupyter notebook
```

Sau do mo notebook mong muon trong thu muc goc, `cay_quyet_dinh/` hoac `Markov/`.

## Luu y quan trong
- Mot so notebook dang dung duong dan tuyet doi (vi du o o dia `E:` voi thu muc khac). Neu gap loi khong tim thay file, hay doi ve duong dan tuong doi trong workspace hien tai.
- Cac notebook co the co su khac nhau nho trong cach doc ARFF va xu ly gia tri thieu.
- Neu can ket qua tai lap, nen dat random seed nhat quan va chay notebook theo thu tu tu tren xuong.

## Muc tieu hoc tap
Bo bai tap nay phu hop de:
- So sanh nhieu thuat toan phan loai/phan cum tren cung bo du lieu CKD.
- Ren luyen quy trinh du lieu: tien xu ly -> mo hinh -> danh gia -> truc quan.
- Mo rong sang bai toan chuoi thoi gian va du bao (GDP voi Markov).


## Tac gia
- Ho ten: Nguyen Nuoc Khang
- Email: khangnguyen2x0@gmail.com
