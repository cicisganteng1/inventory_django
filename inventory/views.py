from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.contrib import messages
from django.db.models import Sum, Q
from django.http import HttpResponse
import datetime

from io import BytesIO
from openpyxl import Workbook

from .models import Barang, TransaksiStok
from .forms import BarangForm, TransaksiStokForm


# ======================
# 🔑 AUTH
# ======================
def user_logout(request):
    logout(request)
    messages.info(request, "Anda sudah logout 👋")
    return render(request, "inventory/logged_out.html")


# ======================
# 📊 DASHBOARD
# ======================
@login_required
def dashboard(request):
    total_barang = Barang.objects.count()
    total_stock = Barang.objects.aggregate(total=Sum('jumlah'))['total'] or 0
    low_stock = Barang.objects.filter(jumlah__lte=5).count()
    recent_transactions = TransaksiStok.objects.order_by('-tanggal')[:5]

    return render(request, "inventory/dashboard.html", {
        "total_barang": total_barang,
        "total_stock": total_stock,
        "low_stock": low_stock,
        "recent_transactions": recent_transactions,
    })


# ======================
# 📦 BARANG CRUD + SEARCH
# ======================
@login_required
def daftar_barang(request):
    q = request.GET.get('q', '').strip()
    barang_qs = Barang.objects.all().order_by('nama_barang')

    if q:
        barang_qs = barang_qs.filter(
            Q(kode_barang__icontains=q) |
            Q(nama_barang__icontains=q) |
            Q(kategori__nama__icontains=q) |
            Q(lokasi__icontains=q) |
            Q(nama_tujuan_perusahaan__icontains=q)
        )

    return render(request, "inventory/daftar_barang.html", {
        "barangs": barang_qs,
        "q": q,
    })


@login_required
def tambah_barang(request):
    if request.method == "POST":
        form = BarangForm(request.POST)
        if form.is_valid():
            barang = form.save(commit=False)
            if not barang.tanggal_masuk:
                barang.tanggal_masuk = datetime.date.today()
            barang.save()
            messages.success(request, "Barang berhasil ditambahkan ✅")
            return redirect("daftar_barang")
    else:
        form = BarangForm()
    return render(request, "inventory/tambah_barang.html", {"form": form})


@login_required
def edit_barang(request, pk):
    barang = get_object_or_404(Barang, pk=pk)
    if request.method == "POST":
        form = BarangForm(request.POST, instance=barang)
        if form.is_valid():
            form.save()
            messages.success(request, "Barang berhasil diperbarui ✨")
            return redirect("daftar_barang")
    else:
        form = BarangForm(instance=barang)
    return render(request, "inventory/tambah_barang.html", {"form": form, "edit": True})


@login_required
def hapus_barang(request, pk):
    barang = get_object_or_404(Barang, pk=pk)
    if request.method == "POST":
        barang.delete()
        messages.success(request, "Barang berhasil dihapus 🗑️")
        return redirect("daftar_barang")
    return render(request, "inventory/hapus_barang.html", {"barang": barang})


# ======================
# 📑 EXPORT EXCEL
# ======================
@login_required
def export_excel(request):
    wb = Workbook()
    ws = wb.active
    ws.title = "Data Barang"

    # Header
    ws.append([
        "Kode Barang",
        "Nama Barang",
        "Kategori",
        "Jumlah",
        "Lokasi",
        "Tanggal Masuk",
        "Nama Tujuan Perusahaan"
    ])

    # Data
    for barang in Barang.objects.all():
        ws.append([
            barang.kode_barang,
            barang.nama_barang,
            str(barang.kategori),
            barang.jumlah,
            barang.lokasi,
            barang.tanggal_masuk.strftime("%d-%m-%Y") if barang.tanggal_masuk else "-",
            barang.nama_tujuan_perusahaan or "-"
        ])

    # Simpan ke memory (BytesIO)
    output = BytesIO()
    wb.save(output)
    output.seek(0)

    response = HttpResponse(
        output,
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    response["Content-Disposition"] = 'attachment; filename=Data_Barang.xlsx'
    return response


# ======================
# 🔄 TRANSAKSI STOK
# ======================
@login_required
def transaksi_stok(request):
    if request.method == "POST":
        form = TransaksiStokForm(request.POST)
        if form.is_valid():
            transaksi = form.save(commit=False)
            transaksi.tanggal = datetime.date.today()

            # update stok barang
            if transaksi.tipe == "masuk":
                transaksi.barang.jumlah += transaksi.jumlah
            elif transaksi.tipe == "keluar":
                if transaksi.barang.jumlah >= transaksi.jumlah:
                    transaksi.barang.jumlah -= transaksi.jumlah
                else:
                    messages.error(request, "Stok tidak mencukupi ❌")
                    return redirect("transaksi_stok")

            transaksi.barang.save()
            transaksi.save()
            messages.success(request, "Transaksi berhasil disimpan ✅")
            return redirect("transaksi_stok")
    else:
        form = TransaksiStokForm()

    transaksi_list = TransaksiStok.objects.order_by("-tanggal")
    return render(request, "inventory/transaksi_stok.html", {
        "form": form,
        "transaksi_list": transaksi_list,
    })
