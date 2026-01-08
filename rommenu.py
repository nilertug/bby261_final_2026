def menuyu_calistir(secenekler_listesi):
    
    
    
    while True:
        
        
        print("\n--- HACETTEPE BİLGİ SİSTEMİ ---")
        
        for sira, (isim, fonksiyon) in enumerate(secenekler_listesi, 1):
            print(f"[{sira}] {isim}")
            
        cikis_no = len(secenekler_listesi) + 1
        print(f"[{cikis_no}] Uygulamayı Kapat")
        
        secim = input("Seçiminiz: ").strip()

        if secim.isdigit():
            secim_no = int(secim)
            
            if secim_no == cikis_no:
                print("Çıkış yapılıyor. İyi günler!")
                break
            
            elif 1 <= secim_no < cikis_no:
                secilen_fonksiyon = secenekler_listesi[secim_no - 1][1]
                print(f"\n--- {secenekler_listesi[secim_no - 1][0]} ---")
                secilen_fonksiyon()
                input("\nAna menüye dönmek için Enter'a basın...")
            else:
                print("Geçersiz numara, tekrar deneyin.")
        else:
            print("Lütfen sadece sayı girin!")