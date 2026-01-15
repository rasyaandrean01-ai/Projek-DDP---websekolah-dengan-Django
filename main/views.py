from django.shortcuts import render
from django.conf import settings

def home(request):
    return render(request, 'main/home.html')

def profile(request):
    return render(request, 'main/profile.html')

def lokasi(request):
    return render(request, 'main/lokasi.html')

def galeri(request):
    return render(request, 'main/galeri.html')

def ppdb(request):
    if request.method == "POST":
        nama = request.POST.get("nama")
        jk = request.POST.get("jk")
        tempat = request.POST.get("tempat")
        tgl = request.POST.get("tgl")
        jurusan = request.POST.get("jurusan")
        alamat = request.POST.get("alamat")

        wali = request.POST.get("wali")
        hp = request.POST.get("hp")
        pekerjaan = request.POST.get("pekerjaan")
        alamat_wali = request.POST.get("alamat_wali")

        return render(request, "main/hasil_ppdb.html", {
            "nama": nama,
            "jk": jk,
            "tempat": tempat,
            "tgl": tgl,
            "jurusan": jurusan,
            "alamat": alamat,
            "wali": wali,
            "hp": hp,
            "pekerjaan": pekerjaan,
            "alamat_wali": alamat_wali
        })

    return render(request, "main/ppdb.html")


def hasil_ppdb(request):
    return render(request, "main/hasil_ppdb.html")

