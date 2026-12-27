# PyroGuard AI — TA-08 Artificial Neural Network (ANN)

Studi kasus anti-mainstream dari Kaggle: **Smoke Detection Dataset (IoT)** (`https://www.kaggle.com/datasets/deepcontractor/smoke-detection-dataset`).

## Fitur Proyek
- **Notebook Jupyter (`.ipynb`)**: `TA11_ANN_SmokeGuard_301240037.ipynb` lengkap dengan TensorFlow/Keras (Sequential, ReLU, Dropout, Sigmoid, EarlyStopping).
- **Website Dark-Mode Aesthetic**: Flask dashboard dengan glassmorphism, neon cyan/magenta accents, right-side sidebar, simulasi prediksi real-time, kurva loss/accuracy, dan confusion matrix.
- **Siap Deploy ke Vercel**: `app.py` di root menggunakan pure-NumPy forward propagation dari bobot `model_weights.json` sehingga ukuran deployment sangat ringan dan cepat (bebas limit bundle TensorFlow).

## Cara Menjalankan Lokal
```bash
pip install -r requirements.txt
python app.py
```
Buka `http://127.0.0.1:5000`

## Cara Deploy ke Vercel
1. Push folder ini ke repository GitHub.
2. Import repository di Vercel Dashboard.
3. Klik **Deploy** (otomatis terbaca via `vercel.json`).
