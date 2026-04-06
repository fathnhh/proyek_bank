from sistem_bank.akun import AkunBank
from notifikasi.pesan import LayananPesan 

class Nasabah:
    def __init__(self, nama_lengkap, nik, nomor_hp):
        self.nama = nama_lengkap
        self.__nik = nik               
        self.nomor_hp = nomor_hp       
        self.akun = None
        self.layanan_notif = LayananPesan()

    def buka_rekening(self, nomor_rekening, pin):
        self.akun = AkunBank(nomor_rekening, pin)
        
        pesan_selamat = f"Yth. {self.nama}, rekening {nomor_rekening} Anda berhasil aktif!"
        self.layanan_notif.kirim_sms(self.nomor_hp, pesan_selamat)
        
        return "Proses pembukaan rekening selesai."