class AkunBank:
    def __init__(self, nomor_rekening, pin_awal, saldo_awal=0):
        self.nomor_rekening = nomor_rekening
        self.__pin = pin_awal            
        self.__saldo = saldo_awal       

    def setor_tunai(self, jumlah):
        self.__saldo += jumlah
        return f"Berhasil setor Rp{jumlah}. Saldo: Rp{self.__saldo}"

    def tarik_tunai(self, jumlah, pin_input):
        if pin_input != self.__pin:
            return "Gagal: PIN Salah!"
        if jumlah > self.__saldo:
            return "Gagal: Saldo tidak cukup!"
        
        self.__saldo -= jumlah
        return f"Berhasil tarik tunai Rp{jumlah}. Sisa Saldo: Rp{self.__saldo}"