

"""Bankamatik Uygulamasi
Kullaniciya kullanici adi ve sifre sorar ve kontrolunu gerceklestirir.
Kullanicinin Bankamatikten kart islermleri gerceklersirmek istediginde  
Kullanıcıların para yatırmasına, para çekmesine ve bakiye sorgulamasına olanak tanır.
Kullanicinin dil tercihine gore islemler gerceklesir.
Desteklenen diller: Türkçe, English, Nederlands
Ayni zamanda temel kontroller icerir (ornegin yetersiz bakiye gibi)
Gercek bir bankamatik dusunulerek kullanicinin eksi deger veya string deger giremeyecegini varsaydim.
Cunku gercek bankamatiklerde sadece rakamlar bulunuyor
ama uygulamada bu kontrolu yapmadim.Her kullanicinin bakiyesi ayni olarak belirledim.
Listede farkli bakiyeler olabilirdi
"""

defKullanicilar=[{"kullaniciAdi":"Ingbank1","sifre":1234,"bakiye":3500},{"kullaniciAdi":"Ingbank2","sifre":5678,"bakiye":2500},
                 {"kullaniciAdi":"Ingbank3","sifre":9101,"bakiye":6700},{"kullaniciAdi":"Ingbank4","sifre":1121,"bakiye":5000}]

kullaniciAdi=input("Kullanici Adinizi Giriniz:/Enter Your Username:/Voer uw gebruikersnaam in:")
kullaniciSifre=int(input("Sifrenizi Giriniz:/Enter Your Password:/Voer uw wachtwoord in:"))
import time


aktifKullanici=None
while True:
    for kullanici in defKullanicilar:
        if kullaniciAdi==kullanici["kullaniciAdi"] and kullaniciSifre==kullanici["sifre"]:
           aktifKullanici=float(kullanici["bakiye"])
           print("Giris Basarili.../Login Successful.../Inloggen geslaagd...")
           break
    else:
        print("Kullanici Adi veya Sifre Hatali.../Incorrect Username or Password.../Onjuiste gebruikersnaam of wachtwoord...")
        kullaniciAdi=input("Kullanici Adinizi Giriniz:/Enter Your Username:/Voer uw gebruikersnaam in:")
        kullaniciSifre=int(input("Sifrenizi Giriniz:/Enter Your Password:/Voer uw wachtwoord in:"))
        continue
    break
d=time.strftime("%d/%m/%Y")
t=time.strftime("%H:%M:%S") 
print(
    f"\nTARIH-SAAT/DATE-HOUR/DATUM-UUR:\n{d}\n"
    f"{t}\n\n"
    "     ---Welcome to the ATM Application---\n"
    "     ---Bankamatik Uygulamasina Hosgeldiniz---\n"
    "     ---Welkom bij de ATM-toepassing---\n"
)
kullaniciBakiyesi=aktifKullanici

while True:
    dil=int(input(
      "Lutfen Dil Seçiniz:\n"
      "Please Select Your Language:\n"
      "Alstublieft Kies U Taal:\n"))
    if dil==1:    
        while True:
            print("Mevcut Bakiyeniz:",kullaniciBakiyesi,"\n"
                "Yapmak istediğiniz işlemi seçiniz:\n"
                "1. Para Yatırma\n"
                "2. Para Çekme\n"
                "3. Bakiye Sorgulama\n"
                "4. Çıkış")

            islem=int(input("islem numarasi giriniz:\n"))
            if islem==1:
                gelenTutar=float(input("Yatırmak istediğiniz tutarı giriniz:"))
                kullaniciBakiyesi+=gelenTutar
                print("Yeni Bakiyeniz:",kullaniciBakiyesi)
            elif islem==2:
                gidenTutar=float(input("Çekmek istediğiniz tutarı giriniz:"))
                if gidenTutar>kullaniciBakiyesi:
                    print('Yetersiz Bakiye...!')
                else:
                    kullaniciBakiyesi-=gidenTutar
                    print("Yeni Bakiyeniz:",kullaniciBakiyesi)
            elif islem==3:
                    print("Mevcut Bakiyeniz:",kullaniciBakiyesi)
            elif islem==4:
                    print("Iyi Günler.../Goodbye.../Tot ziens...",t,"\n",d) 
                    break           
            else:
                print("Gecersiz islem numarasi girildi.")
                continue          
    elif dil==2:
         while True:
            print( "Your Current Balance:",kullaniciBakiyesi,"\n"
            "Select the transaction you want to make:\n"
            "1. Deposit Money\n"
            "2. Withdraw Money\n"
            "3. Balance Inquiry\n"
            "4. Exit")

            islem=int(input("Enter transaction number:\n"))
            if islem==1:
                gelenTutar=float(input("Enter the amount you want to deposit:"))
                kullaniciBakiyesi+=gelenTutar
                print("Your New Balance:",kullaniciBakiyesi)
            elif islem==2:
                gidenTutar=float(input("Enter the amount you want to withdraw:"))
                if gidenTutar>kullaniciBakiyesi:
                    print('Insufficient Balance...!')
                else:
                    kullaniciBakiyesi-=gidenTutar
                    print("Your New Balance:",kullaniciBakiyesi)
            elif islem==3:
                print("Your Current Balance:",kullaniciBakiyesi)
            elif islem==4:
                print("Iyi Günler.../Goodbye.../Tot ziens...",t,"\n",d) 
                break 
            else:
                print("Invalid transaction number entered.")
                continue
        
    elif dil==3:
        while True:
            print("Uw huidige saldo:",kullaniciBakiyesi,"\n"
            "Selecteer de transactie die u wilt uitvoeren:\n"
            "1. Geld storten\n"
            "2. Geld opnemen\n"
            "3. Saldo opvragen\n"
            "4. Afsluiten")
            islem=int(input("Voer het transactienummer in:\n"))
            if islem==1:
                gelenTutar=float(input("Voer het bedrag in dat u wilt storten:"))
                kullaniciBakiyesi+=gelenTutar
                print("Uw nieuwe saldo:",kullaniciBakiyesi)
            elif islem==2:
                gidenTutar=float(input("Voer het bedrag in dat u wilt opnemen:"))
                if gidenTutar>kullaniciBakiyesi:
                    print('Onvoldoende saldo...!')
                else:
                    kullaniciBakiyesi-=gidenTutar
                    print("Uw nieuwe saldo:",kullaniciBakiyesi)
            elif islem==3:
                print("Uw huidige saldo:",kullaniciBakiyesi)
            elif islem==4:
                 print("Iyi Günler.../Goodbye.../Tot ziens...",t,"\n",d) 
                 break    
            else:
               print("Ongeldig transactienummer ingevoerd.")
               continue
    else:
        print("Gecersiz dil secimi yapildi./Invalid language selection made./Ongeldige taalkeuze gemaakt.")
        continue
    break