from django.urls import path
from django.contrib.auth import views as auth_views
from . import views


urlpatterns = [
    # ======================
    # 📊 DASHBOARD
    # ======================
    path("", views.dashboard, name="dashboard"),

    # ======================
    # 📦 BARANG CRUD + EXPORT
    # ======================
    path("barang/", views.daftar_barang, name="daftar_barang"),
    path("barang/tambah/", views.tambah_barang, name="tambah_barang"),
    path("barang/<int:pk>/edit/", views.edit_barang, name="edit_barang"),
    path("barang/<int:pk>/hapus/", views.hapus_barang, name="hapus_barang"),
    path("barang/export/", views.export_excel, name="export_excel"),

    # ======================
    # 🔄 TRANSAKSI
    # ======================
    path("transaksi/", views.transaksi_stok, name="transaksi_stok"),

    # ======================
    # 🔑 AUTH
    # ======================
    path(
        "login/",
        auth_views.LoginView.as_view(template_name="inventory/login.html"),
        name="login",
    ),
    path("logout/", views.user_logout, name="logout"),
]
