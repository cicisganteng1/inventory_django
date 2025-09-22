from django import forms
from .models import Barang, TransaksiStok
from django.forms.widgets import DateInput

class BarangForm(forms.ModelForm):
    tanggal_masuk = forms.DateField(
        required=False,
        widget=DateInput(attrs={'type': 'date'})
    )

    class Meta:
        model = Barang
        fields = [
            'kode_barang',
            'nama_barang',
            'kategori',
            'jumlah',
            'lokasi',
            'tanggal_masuk',
            'nama_tujuan_perusahaan',  # ✅ hanya ini
        ]


class TransaksiStokForm(forms.ModelForm):
    class Meta:
        model = TransaksiStok
        fields = ['barang', 'tipe', 'jumlah']
