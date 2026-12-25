import random
print("****************************")
print("*     Sayı Tahmin Oyunu    *")
print("****************************")
rastgele = random.randint(1,50)
print("Rastgele bir sayı tuttum.Bulmak için 5 hakkın var.")
hak=5
tahmin=0

while hak > 0:
    giris = int(input("Tahminini gir:"))
    if giris < 1 or giris > 50:
        print("Tahminin 1-50 arasında olmalı.")
        print("Hakkını kaybetmedin.")
        continue
    tahmin += 1 
    hak -= 1
    if giris == rastgele:
        print(f"Tebrikler. Sayıyı {tahmin}. denemende  buldun")
        break
    elif giris > rastgele:
        print(f"Daha küçük bir sayı gir. {hak} hakkın kaldı.")
    else:
        print(f"Daha büyük bir sayı gir. {hak} hakkın kaldı.")
if hak == 0 and giris != rastgele:
    print(f"Tüm hakların bitti.Tuttuğum sayı {rastgele} idi.")
print("GAME OVER")
    
    
        
