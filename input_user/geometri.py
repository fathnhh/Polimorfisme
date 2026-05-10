import math

class BangunRuang:
  def __init__(self, nama, warna="putih"):
    self.nama = nama
    self.warna = warna
  
  def deskripsi(self):
    return f"Ini adalah {self.nama} berwarna {self.warna}"
  
  def volume(self):
    return "Belum bisa menghitung volume!"
  
  def luas_permukaan(self):
    return "Belum bisa menghitung luas permukaan!"

class Kubus(BangunRuang):
  def __init__(self, sisi, warna="Merah"):
    super().__init__("Kubus", warna)
    self.sisi = sisi
  
  def volume(self):
    return self.sisi ** 3
  
  def luas_permukaan(self):
    return 6 * (self.sisi ** 2)

class Bola(BangunRuang):
  def __init__(self, r, warna="Biru"):
    super().__init__("Bola", warna)
    self.r = r

  def volume(self):
    return (4/3) * math.pi * (self.r ** 3)

  def luas_permukaan(self):
    return 4 * math.pi * (self.r ** 2)

def info(bangun_ruang: BangunRuang):
  print(f"{bangun_ruang.nama.upper()}")
  print(f"Info: {bangun_ruang.deskripsi()}")
  print(f"Volume: {bangun_ruang.volume():.2f}")