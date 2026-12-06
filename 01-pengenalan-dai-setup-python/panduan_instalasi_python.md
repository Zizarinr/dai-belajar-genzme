# Panduan Lengkap Instalasi Python untuk Development Lancar

Dokumen ini berisi panduan langkah demi langkah untuk menginstal dan mengonfigurasi lingkungan Python di berbagai Sistem Operasi (**Windows, macOS, dan Linux**) menggunakan jalur terbaik: **Version Manager & Virtual Environment**.

---

## Bagian 1: Panduan untuk Windows (Menggunakan `pyenv-win`)

Jalur terbaik di Windows adalah menggunakan `pyenv-win` agar Anda bisa berpindah versi Python dengan mudah tanpa merusak *Environment Variables* sistem.

### 1. Instalasi `pyenv-win` via PowerShell
Buka PowerShell sebagai Administrator, lalu jalankan perintah berikut:
```powershell
Invoke-WebRequest -UseBasicParsing -Uri "https://raw.githubusercontent.com/pyenv-win/pyenv-win/master/pyenv-win/install-pyenv-win.ps1" | Invoke-Expression
```

### 2. Konfigurasi Environment Variables
Tutup dan buka kembali PowerShell, lalu daftarkan `pyenv` ke sistem:
```powershell
[System.Environment]::SetEnvironmentVariable('PYENV', "$env:USERPROFILE\.pyenv\pyenv-win\", 'User')
[System.Environment]::SetEnvironmentVariable('PYENV_HOME', "$env:USERPROFILE\.pyenv\pyenv-win\", 'User')
[System.Environment]::SetEnvironmentVariable('path', [System.Environment]::GetEnvironmentVariable('path', 'User') + ";$env:USERPROFILE\.pyenv\pyenv-win\bin;$env:USERPROFILE\.pyenv\pyenv-win\shims", 'User')
```
*Pastikan untuk me-restart komputer atau me-restart terminal setelah langkah ini.*

### 3. Memasang & Mengaktifkan Python
```powershell
# Cek daftar versi yang tersedia
pyenv install --list

# Instal versi stabil (contoh: 3.12.0)
pyenv install 3.12.0

# Tetapkan sebagai versi global sistem
pyenv global 3.12.0

# Verifikasi hasil instalasi
python --version
```

---

## Bagian 2: Panduan untuk macOS (Menggunakan `Homebrew` + `pyenv`)

Di macOS, jangan pernah menyentuh Python bawaan sistem Xcode. Gunakan kombinasi `Homebrew` dan `pyenv`.

### 1. Instal Homebrew & Dependency (Jika Belum Ada)
Buka Terminal dan jalankan:
```bash
# Instal Homebrew
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Instal dependensi kompilasi
brew install openssl readline sqlite3 xz zlib tcl-tk
```

### 2. Instal `pyenv`
```bash
brew install pyenv
```

### 3. Konfigurasi Shell (Zsh - Default macOS)
Tambahkan konfigurasi berikut ke file `~/.zshrc`:
```bash
echo 'export PYENV_ROOT="$HOME/.pyenv"' >> ~/.zshrc
echo '[[ -d $PYENV_ROOT/bin ]] && export PATH="$PYENV_ROOT/bin:$PATH"' >> ~/.zshrc
echo 'eval "$(pyenv init -)"' >> ~/.zshrc
source ~/.zshrc
```

### 4. Memasang Python
```bash
pyenv install 3.12.0
pyenv global 3.12.0
python --version
```

---

## Bagian 3: Panduan untuk Linux (Ubuntu/Debian Berbasis `apt`)

Di Linux, Python sangat terintegrasi dengan OS. Mengubah Python bawaan secara ceroboh bisa merusak sistem operasi. Oleh karena itu, wajib menggunakan `pyenv`.

### 1. Instal Dependensi Prasyarat
Buka Terminal dan jalankan pembaruan serta instalasi *tools* kompilasi:
```bash
sudo apt update
sudo apt install -y make build-essential libssl-dev zlib1g-dev \
libbz2-dev libreadline-dev libsqlite3-dev wget curl llvm \
libncursesw5-dev libxz-dev tk-dev libxml2-dev libxmlsec1-dev \
libffi-dev liblzma-dev git
```

### 2. Instal `pyenv` via Installer Otomatis
```bash
curl https://pyenv.run | bash
```

### 3. Konfigurasi Shell Profile (`~/.bashrc` atau `~/.zshrc`)
Tambahkan baris berikut di bagian paling bawah file konfigurasi shell Anda:
```bash
export PYENV_ROOT="$HOME/.pyenv"
[[ -d $PYENV_ROOT/bin ]] && export PATH="$PYENV_ROOT/bin:$PATH"
eval "$(pyenv init -)"
```
Terapkan perubahan dengan perintah: `source ~/.bashrc` (atau `source ~/.zshrc`).

### 4. Memasang Python
```bash
pyenv install 3.12.0
pyenv global 3.12.0
python --version
```

---

## Bagian 4: Workflow Proyek Bebas Konflik (Wajib untuk Semua OS)

Setelah Python terpasang di sistem melalui `pyenv`, ikuti prosedur ini setiap kali Anda membuat proyek baru.

### 1. Masuk ke Folder Proyek
```bash
mkdir proyek-keren-anda
cd proyek-keren-anda
```

### 2. Buat Virtual Environment Terisolasi (`venv`)
Perintah ini akan membuat folder `.venv` di dalam proyek Anda yang mengisolasi semua *library*.
```bash
python -m venv .venv
```

### 3. Aktifkan Virtual Environment
* **Windows (PowerShell):**
  ```powershell
  .\.venv\Scripts\Activate.ps1
  ```
* **macOS / Linux (Terminal):**
  ```bash
  source .venv/bin/activate
  ```
Indikator `(.venv)` akan muncul di sebelah kiri nama terminal Anda.

### 4. Perbarui Pip & Instal Library
Sekarang Anda bebas menginstal *package* tanpa takut merusak proyek lain atau sistem operasi.
```bash
pip install --upgrade pip
pip install fastapi uvicorn pandas  # Contoh library
```

### 5. Keluar dari Environment (Jika Selesai)
Jika ingin menyudahi sesi kerja, cukup ketik:
```bash
deactivate
```
