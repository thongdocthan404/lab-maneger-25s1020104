def xem_dang_muon():
    ds_dang_muon = [tb for tb in thiet_bi if tb["nguoi_muon"] is not None]
    for tb in ds_dang_muon:
        print(f"{tb['ma']} - {tb['ten']} - Người mượn: {tb['nguoi_muon']} - Số ngày: {tb['so_ngay']}")
    return len(ds_dang_muon)