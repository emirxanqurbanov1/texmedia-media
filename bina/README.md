# Bina: sakinlər üçün mesajlaşma sistemi

Binanın bütün blokları və sakinləri bir yerdə görünür. Sakinlər qeydiyyatdan keçir, öz blokuna, istənilən bloka, **bina idarəsinə (üst blok)** və ya birbaşa başqa sakinə yaza bilir. Mesajlar canlı gəlir və səhifəni yeniləmək lazım deyil. Telefonda da işləyir.

Bu, Claude-dan asılı olmayan, tamamilə müstəqil veb tətbiqdir.

## İmkanlar

- **Qeydiyyat:** ad, telefon, blok, mənzil, şifrə. Yeni sakini admin təsdiqləyir.
- **İlk qeydiyyatdan keçən şəxs avtomatik admin olur.** Ona görə də sistemi qurandan sonra ilk qeydiyyatı özünüz edin.
- **Bloklar:** "Bina idarəsi" (üst blok), A, B və C bloklar. Admin yeni blok əlavə edə bilər.
- **Blok çatları:** hər blokun öz çatı var, bütün sakinlər hamısını görür və yaza bilir.
- **Şəxsi mesajlar:** sakin sakinə yaza bilir, bunu yalnız ikisi görür.
- **Admin paneli:** qeydiyyatları təsdiqləmək və ya rədd etmək, bina adını dəyişmək, blok əlavə etmək, başqasını admin etmək.
- **Oxunmamış mesaj sayğacları.**

## Öz kompüterinizdə işə salmaq

Node.js 22.13 və ya daha yeni versiya lazımdır (https://nodejs.org).

```bash
cd bina
npm install
npm start
```

Sonra brauzerdə http://localhost:3000 ünvanını açın.

## İnternetə çıxarmaq (hamı istifadə etsin deyə)

Ən sadə yol: **Render.com** və ya **Railway.app**.
1. Bu repozitoriyanı onlara qoşun və qovluq (Root Directory) olaraq `bina` seçin.
2. Build əmri `npm install`, start əmri `npm start` olsun.
3. **Disk (Persistent Disk / Volume)** əlavə edin, məs. `/data`, və `DATA_DIR=/data` mühit dəyişənini yazın. Disk olmasa, hər yenidən başlamada mesajlar silinə bilər.

Öz serveriniz (VPS) varsa, Docker ilə:
```bash
docker build -t bina .
docker run -d -p 80:3000 -v bina-data:/data --restart unless-stopped bina
```

## Ayarlar (mühit dəyişənləri)

| Dəyişən | Mənası | Standart |
|---|---|---|
| `PORT` | Port | `3000` |
| `DATA_DIR` | Baza faylının yeri | `./data` |
| `JWT_SECRET` | Giriş tokenləri üçün gizli açar | avtomatik yaradılır və `DATA_DIR`-də saxlanılır |

Bütün məlumatlar bir fayldadır: `DATA_DIR/bina.db` (SQLite). Ehtiyat nüsxə üçün bu qovluğu köçürmək kifayətdir.
