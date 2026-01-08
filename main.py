import requests
from bs4 import BeautifulSoup
import rommenu
import urllib3


urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def icerikleri_yazdir(soup):
    
    
    
    
    sayac = 0
    gosterilenler = []

    
    for metin in soup.stripped_strings:
        
        
        if len(metin) > 25:
            
            
            if metin in gosterilenler:
                continue
            
            print(f"- {metin}")
            gosterilenler.append(metin)
            sayac += 1
        
        
        if sayac >= 15:
            break

    if sayac == 0:
        print("! Veri çekilemedi.")

def etkinlikleri_listele():
    url = "https://etkinlikler.hacettepe.edu.tr/"
    print(f"\n--- ETKİNLİKLER YÜKLENİYOR ---")
    try:
        
        cevap = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'}, verify=False)
        soup = BeautifulSoup(cevap.content, 'html.parser')
        icerikleri_yazdir(soup)
    except Exception as e:
        print(f"Hata: {e}")

def haberleri_listele():
    url = "https://gazete.hacettepe.edu.tr/"
    print(f"\n--- HABERLER YÜKLENİYOR ---")
    try:
        cevap = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'}, verify=False)
        soup = BeautifulSoup(cevap.content, 'html.parser')
        icerikleri_yazdir(soup)
    except Exception as e:
        print(f"Hata: {e}")

if __name__ == "__main__":
    secenekler = [
        ("Etkinlikleri Listele", etkinlikleri_listele),
        ("Haberleri Listele", haberleri_listele)
    ]
    rommenu.menuyu_calistir(secenekler)