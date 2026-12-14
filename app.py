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