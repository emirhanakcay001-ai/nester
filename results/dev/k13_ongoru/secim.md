# K13: yayılmayı ne belirliyor? Öngörücünün parçaları tek tek

Betik: `analysis/k13_ongoru.py secim`. Tersini öğreten düzeltmelerde, sondaki yanlış oranı değişimi; her model ailesi sırayla dışarıda. Hata puan; fark önceliğe göre, aile kümeli yüzde 95 aralıkla.

| Bakılan bilgi | Hata | Aynı kural | Başka kurallar | Önceliğe göre kazanç |
|---|---|---|---|---|
| hiçbir şey değişmez | **22,0** | 61,2 | 4,9 | −18,0 [−27,7; −9,8] |
| yalnız kuralın türü (öncelik) | **9,3** | 21,1 | 4,2 | +0,0 [+0,0; +0,0] |
| yalnız grubun özgün durumu, tür yok | **20,9** | 44,8 | 10,5 | −13,7 [−20,9; −6,2] |
| tür + kırılganlık | **6,6** | 13,9 | 3,5 | +6,9 [+3,1; +11,6] |
| tür + bugünkü yanlış oranı ve J | **7,4** | 16,4 | 3,5 | +4,3 [+2,0; +7,5] |
| sıfır adım (hepsi) | **6,2** | 13,3 | 3,2 | +5,8 [+3,4; +8,7] |
| prova, tür yok | **5,6** | 11,9 | 2,9 | +6,5 [+3,6; +9,9] |
| prova (hepsi) | **5,0** | 10,7 | 2,6 | +8,4 [+5,1; +12,6] |
| sıfır adım, kendi kendine ayarlanan sürüm | **6,5** | 13,7 | 3,3 | +5,2 [+3,1; +7,7] |
| prova, kendi kendine ayarlanan sürüm | **5,1** | 11,0 | 2,6 | +8,3 [+4,8; +12,7] |

*Kırılganlık:* grubun puanları, kendi sınıf ayrımının yarısı ya da tamamı kadar itilse kaç cümle yanlışa dönerdi; yalnız özgün modelden hesaplanır. *Kendi kendine ayarlanan sürüm:* aynı süreç, her özniteliğin ölçeğini eğitim verisinden bulur; yeni ailelerde daha iyi çıkmadığı için sade olanı seçtim.
