from django.contrib import admin
from .models import Barang, Kategori, TransaksiStok


class BarangAdmin(admin.ModelAdmin):
    list_display = (
        'kode_barang',
        'nama_barang',
        'kategori',
        'jumlah',
        'lokasi',
        'tanggal_masuk',
        'nama_tujuan_perusahaan',  # ✅ field terbaru
    )
    search_fields = (
        'kode_barang',
        'nama_barang',
        'kategori__nama',
        'lokasi',
        'nama_tujuan_perusahaan',  # ✅ ikut searchable
    )


class TransaksiStokAdmin(admin.ModelAdmin):
    list_display = ('barang', 'tipe', 'jumlah', 'tanggal', 'user')
    list_filter = ('tipe', 'tanggal')
    search_fields = ('barang__nama_barang',)


admin.site.register(Barang, BarangAdmin)
admin.site.register(Kategori)
admin.site.register(TransaksiStok, TransaksiStokAdmin)
