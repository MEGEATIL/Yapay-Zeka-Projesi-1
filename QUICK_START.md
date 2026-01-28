#  GROQ ENTEGRASYONU - HIZLI BAŞLAMA

##  TAMAMLANANLAR

-  Groq LLM modülü oluşturuldu (groq_llm.py)
-  Context Memory sistemi eklendi
-  mainyapayzeka1.py Groq'a çeviridi
-  .env dosyası hazırlandı
-  requirements.txt güncellendi
-  Test script'i oluşturuldu

##  3 ADIM KURULUM

### 1. Groq API Anahtarı (1 dakika)
\\\
https://console.groq.com
 Sign Up (Ücretsiz)
 API Keys
 Create New API Key
 Kopyala: gsk_xxxxx...
\\\

### 2. .env Dosyasını Düzenle
\\\ash
# .env dosyasını aç ve şunu ekle:
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxx
\\\

### 3. Test Et
\\\ash
python test_groq.py
\\\

##  ÖZELLİKLER

| Özellik | Açıklama |
|---------|----------|
|  Hız | 50+ tokens/sec |
|  Fiyat | **TAMAMEN ÜCRETSİZ** |
|  Model | LLaMA 3.3 70B |
|  Dil | Türkçe full support |
|  Bellek | Context memory ile uzun konuşmalar |
|  Güvenlik | .env ile API key koruması |

##  DOSYALAR

- **groq_llm.py**: Profesyonel LLM sınıfı
- **test_groq.py**: Test script'i
- **.env**: API anahtarları
- **GROQ_SETUP.md**: Detaylı rehber
- **konusma_hafizasi.json**: Otomatik bellek

##  KOD ÖRNEĞI

\\\python
from groq_llm import GroqLLM

llm = GroqLLM()
yanit = llm.chat("Merhaba! Nasılsın?")
print(yanit)

# Belleği temizle
llm.clear_memory()
\\\

##  İLERİ AYARLAR

\\\python
# Sistem prompt özelleştir
reply = llm.chat(
    "Soru bla bla",
    system_prompt="Sen doktor asistanısın..."
)

# Bellek istatistikleri
stats = llm.get_memory_stats()
print(stats)
\\\

---

**Hazırlandı**: Groq API ile profesyonel yapay zeka
**Hız**: Ultrafast 
**Fiyat**: Free 
**Dil**: Türkçe 

