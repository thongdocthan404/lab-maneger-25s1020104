<<<<<<< HEAD

def tra_thiet_bi(ma_tb, so_ngay_giu):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            if tb["nguoi_muon"] is None:
                return -1
            so_ngay_muon = tb["so_ngay"]
            tb["nguoi_muon"] = None
            tb["so_ngay"] = 0
            if so_ngay_giu > so_ngay_muon:
                return (so_ngay_giu - so_ngay_muon) * MUC_PHAT
            return 0
    return -1


def xem_dang_muon():
    ds_dang_muon = [tb for tb in thiet_bi if tb["nguoi_muon"] is not None]
    for tb in ds_dang_muon:
        print(f"{tb['ma']} - {tb['ten']} - Người mượn: {tb['nguoi_muon']} - Số ngày: {tb['so_ngay']}")
    return len(ds_dang_muon)

=======
MUC_PHAT = 5000

thiet_bi = [
    {"ma": "TB01", "ten": "Máy chiếu", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB02", "ten": "Arduino Kit", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB03", "ten": "Webcam", "nguoi_muon": None, "so_ngay": 0},
]


>>>>>>> a56621e (Cập nhật thông tin mã nguồn)
def muon_thiet_bi(ma_tb, ma_sv, so_ngay):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            if tb["nguoi_muon"] is not None:
                return False
            tb["nguoi_muon"] = ma_sv
            tb["so_ngay"] = so_ngay
            return True
<<<<<<< HEAD
    return False


=======
    return False
>>>>>>> a56621e (Cập nhật thông tin mã nguồn)
