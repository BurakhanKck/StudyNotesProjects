# study-notes-rag

# KANGAI · Ders Notu Asistanı

> KANGAI uygulaması her bir öğrencinin derslerinin pdf ve notlarını araştıran ve
> öğrencinin sorularına cevap vererek konuyu daha iyi öğrenmelerini sağlayan bir Yapay Zeka Uygulaması
> 
> Bu ürünü geliştirirkenki amacım kendimi bir yapay zeka projesi yaparak eğitmek

## Özellikler
- PDF ve PPTX ders notlarını yükleme
- Birden fazla ders ve kaynak desteği
- Notlara dayalı, sayfa numaralı cevaplar
- Düşünme düzeyi seçimi
- Gemini (bulut) veya Ollama (yerel) ile cevap üretme

## Nasıl çalışır?
>  Önce sorulan soru kaynak dosyalarda var mı inceleniyor ( MiniLm + Chroma ) sonrasında bulunan parçalarla cevap üretiliyor.
>  Buna RAG deniyor.

## Kurulum
1. Depoyu indir:
```
git clone https://github.com/BurakhanKck/study-notes-rag.git
cd study-notes-rag
```
2. Sanal ortam oluştur ve paketleri kur:
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```
3. Proje klasöründe `.env` adında bir dosya oluştur ve Gemini API anahtarını ekle:
```
GEMINI_API_KEY=senin-anahtarin
```
4. (İsteğe bağlı) Yerel model için Ollama'yı kur ve modeli indir:
```
ollama pull qwen3:1.7b
```
"Modeli src/rag.py içindeki PROVIDER değişkeninden seçebilirsin."
5. Uygulamayı başlat:
```
streamlit run src/app.py
```

## Model karşılaştırması

Soru: "Fonksiyonlarda one to one nedir anlamadım" (Orta düzey, 5 parça)

| | Gemini 3.5 Flash | Ollama qwen3:1.7b (yerel) |
|---|---|---|
| Doğruluk | Doğru | Temel bilgi doğru, bazı yorumlar hatalı |
| Sayfa gösterme | Her maddede var | Yok |
| Türkçe terim | "birebir" (doğru) | "birbirine tek bir şekilde" (hatalı) |
| Talimata uyma | İyi | Zayıf, kuralı madde başlığı yaptı |
| Maliyet | Ücretsiz kota, internet gerekli | Tamamen ücretsiz, internetsiz |

**Sonuç:** Küçük yerel model hızlı ve bedava ama talimatlara uymakta zorlanıyor. Büyük bulut modeli çok daha tutarlı.

## Geliştirme süreci
| Tarih | Ne yapıldı |
|---|---|
| 4 Aralık | Proje başladı: PDF okuma, parçalama, embedding ve vektör arama |
| 5 Aralık | Gemini 3.5 Flash-Lite ile ilk RAG cevapları |
| 6 Aralık | Web arayüzü ve PDF indeksleme |
| 7 Aralık | Düşünme düzeyi, PPTX desteği |
| 9 Aralık | Yeni arayüz, çoklu kaynak ve çoklu ders |
| 13 Aralık | Ollama ile yerel model desteği (qwen3:1.7b) |