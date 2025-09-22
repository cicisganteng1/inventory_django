from django.db import models

class Kategori(models.Model):
    nama = models.CharField(max_length=100)

    def __str__(self):
        return self.nama


class Barang(models.Model):
    kode_barang = models.CharField(max_length=50, unique=True)
    nama_barang = models.CharField(max_length=100)
    kategori = models.ForeignKey(Kategori, on_delete=models.CASCADE)
    jumlah = models.IntegerField()
    lokasi = models.CharField(max_length=100)
    tanggal_masuk = models.DateField(null=True, blank=True)

    # ✅ hanya ini yang dipakai untuk tujuan
    nama_tujuan_perusahaan = models.CharField(max_length=150, blank=True, null=True)

    def __str__(self):
        return f"{self.kode_barang} - {self.nama_barang}"


class TransaksiStok(models.Model):
    TIPE_CHOICES = (
        ('masuk', 'Masuk'),
        ('keluar', 'Keluar'),
    )
    barang = models.ForeignKey(Barang, on_delete=models.CASCADE)
    tipe = models.CharField(max_length=10, choices=TIPE_CHOICES)
    jumlah = models.IntegerField()
    tanggal = models.DateField(auto_now_add=True)
    user = models.ForeignKey("auth.User", on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return f"{self.barang.nama_barang} - {self.tipe} ({self.jumlah})"
