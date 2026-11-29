# Video: "Panik 9 Detik Sebelum Gembok Turun"

9 detik, vertikal 1080x1920, 30 fps, H.264 + AAC. Dibuat 100% dengan ffmpeg
(drawtext/drawbox prosedural, tanpa footage orang), di sesi ini.

## Kenapa konsep ini

Penonton X berhenti scroll kalau detik pertama langsung terasa genting: angka
raksasa yang bergetar + strip peringatan kuning. Lalu rasa "lomba kursi
terakhir" (perebutan #50) bikin orang nonton sampai kunci jatuh — dan end card
press pack menutup video seperti yang diminta bounty.

## Shot by shot

| Detik | Layar |
|---|---|
| 0.0–2.5 | HOOK. Strip kuning "KONTES TUTUP 9 DETIK LAGI". Timer raksasa merah `00:09`→`00:07` bergetar di tengah. Teks "SEBELUM LEADERBOARD KUNCI". Entri `@ngantuk_dev`, `@kebut_semalam`, `@copy_paste_bro` berdatangan dari bawah. |
| 2.5–4.5 | LEADERBOARD. Papan Top 50, baris #48–#52. #50 `@kebut_semalam` (971) disorot magenta. Judul "TOP 50 · KURSI #50 REBUTAN!". |
| 4.0–6.5 | Pop-up: "Render nyangkut 99... bentar bang". |
| 4.5–6.5 | #50 direbut `@ngantuk_dev` (973), `@kebut_semalam` turun ke #51. Timer jalan ke `00:01`. |
| 6.5–9.0 | KUNCI. Flash putih, timer `00:00`, gembok jatuh, "LEADERBOARD LOCKED", baris membeku abu-abu. End card referral make.fun (press pack, file apa adanya) menutup 2,5 detik terakhir, kode referral `5c2wyg2x` terketik di field-nya. |

Audio: detak tiap detik hitungan mundur + bunyi kunci di 6,5 dtk.

## Cara render

```sh
bash video/build-video.sh   # render video/nine-seconds.mp4 (9 dtk)
```

Langkahnya: (1) render klip konten 9 detik dari filter ffmpeg
(`video/filter-content.txt`), (2) timpa end card transparan press pack
(`endcard-9x16.webm`, sha256 terverifikasi sama dengan manifest) di 2,5 detik
terakhir dengan blur + desaturasi sesuai panduan press pack, lalu ketik kode
referral `5c2wyg2x` di field-nya (JetBrains Mono Bold 62 px, tinta #191419).

End card: https://make.fun/press/referral-card/9x16/makefun-card-9x16-transparent.webm
(manifest https://make.fun/press/manifest.json, panduan https://make.fun/press/llms.txt).
