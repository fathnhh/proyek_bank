from sistem_bank import Nasabah

print("=== MEMULAI APLIKASI BANK ===")

budi = Nasabah(nama_lengkap="Budi Santoso", nik="32111", nomor_hp="0812-3456-7890")
budi.buka_rekening(nomor_rekening="777-888-999", pin="1234")

print(">> Budi melakukan setor tunai...")
hasil_setor = budi.akun.setor_tunai(500000)

budi.layanan_notif.kirim_sms(budi.nomor_hp, hasil_setor)

print(">> Budi melakukan tarik tunai...")
hasil_tarik = budi.akun.tarik_tunai(100000, "1234")
budi.layanan_notif.kirim_sms(budi.nomor_hp, hasil_tarik)