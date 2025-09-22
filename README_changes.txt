
Perubahan yang saya lakukan:
- Menambahkan field `tanggal_masuk` ke model Barang (nullable).
- Form tambah/edit sekarang menerima tanggal_masuk (input type=date).
- Daftar barang: pencarian, filter tanggal, pagination, tombol hapus langsung, export Excel.
- Export Excel menggunakan openpyxl.
- Dashboard ringkas ditambahkan di /dashboard (total jenis barang, total stock, low-stock count, recent transactions).
- Login/logout routes diperbaiki (login di /login).

Catatan untuk menjalankan:
1. Install dependencies: pip install -r requirements.txt (tambahkan openpyxl jika perlu)
2. Jalankan makemigrations & migrate:
   python manage.py makemigrations inventory
   python manage.py migrate
3. Buat superuser bila perlu: python manage.py createsuperuser
4. Jalankan server: python manage.py runserver

File penting yang diubah: inventory/models.py, inventory/forms.py, inventory/views.py, inventory/urls.py, templates (base, daftar_barang, hapus_barang, dashboard).
