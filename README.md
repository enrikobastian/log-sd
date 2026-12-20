# Pusat log FLOP testnet

Satu tempat untuk melihat 11 akun faucet + 11 akun belanja.
Tiap akun menulis lognya sendiri; `g.py` mengumpulkan lalu menaruh salinannya di sini.

update: 2026-12-20 20:25:30

- faucet : 1,376 klaim OK / 3,334 gagal | FLOP masuk 6915.00
- belanja: 1 aksi sukses / 1 gagal | FLOP keluar 0.51
- saldo tercatat: 6914.49 FLOP

## Faucet

| akun | wallet | OK | gagal | FLOP | hari ini | update | log |
|---|---|---|---|---|---|---|---|
| faucet1 | 1,000 | 247 | 1,583 | 1270.00 | siap belanja | 18 mnt lalu | [buka](faucet/faucet1.txt) |
| faucet2 | 1,000 | 220 | 1,313 | 1100.00 | 0 OK | 12 mnt lalu | [buka](faucet/faucet2.txt) |
| faucet3 | 1,000 | 90 | 44 | 450.00 | 0 OK | 12 mnt lalu | [buka](faucet/faucet3.txt) |
| faucet4 | 1,000 | 101 | 58 | 505.00 | 0 OK | 12 mnt lalu | [buka](faucet/faucet4.txt) |
| faucet5 | 1,000 | 69 | 43 | 345.00 | 0 OK | 12 mnt lalu | [buka](faucet/faucet5.txt) |
| faucet6 | 1,000 | 351 | 173 | 1755.00 | 143 OK | 12 mnt lalu | [buka](faucet/faucet6.txt) |
| faucet7 | 1,000 | 18 | 11 | 90.00 | 0 OK | 12 mnt lalu | [buka](faucet/faucet7.txt) |
| faucet8 | 1,000 | 0 | 0 | 0.00 | 0 OK | 12 mnt lalu | [buka](faucet/faucet8.txt) |
| faucet9 | 1,000 | 0 | 0 | 0.00 | 0 OK | 12 mnt lalu | [buka](faucet/faucet9.txt) |
| faucet10 | 1,000 | 0 | 0 | 0.00 | 0 OK | 12 mnt lalu | [buka](faucet/faucet10.txt) |
| faucet11 | 1,000 | 280 | 109 | 1400.00 | 24 OK | 12 mnt lalu | [buka](faucet/faucet11.txt) |

sumber: [faucet-sd](https://github.com/enrikobastian/faucet-sd)

## Belanja

| akun | wallet | OK | gagal | FLOP | hari ini | update | log |
|---|---|---|---|---|---|---|---|
| belanja1 | 1,000 | 1 | 1 | 0.51 | 1 sukses | 2 jam lalu | [buka](belanja/belanja1.txt) |
| belanja2 | 1,000 | 0 | 0 | 0.00 | - | 2 jam lalu | [buka](belanja/belanja2.txt) |
| belanja3 | 1,000 | 0 | 0 | 0.00 | - | 2 jam lalu | [buka](belanja/belanja3.txt) |
| belanja4 | 1,000 | 0 | 0 | 0.00 | - | 2 jam lalu | [buka](belanja/belanja4.txt) |
| belanja5 | 1,000 | 0 | 0 | 0.00 | - | 2 jam lalu | [buka](belanja/belanja5.txt) |
| belanja6 | 1,000 | 0 | 0 | 0.00 | - | 2 jam lalu | [buka](belanja/belanja6.txt) |
| belanja7 | 1,000 | 0 | 0 | 0.00 | - | 2 jam lalu | [buka](belanja/belanja7.txt) |
| belanja8 | 1,000 | 0 | 0 | 0.00 | - | 2 jam lalu | [buka](belanja/belanja8.txt) |
| belanja9 | 1,000 | 0 | 0 | 0.00 | - | 2 jam lalu | [buka](belanja/belanja9.txt) |
| belanja10 | 1,000 | 0 | 0 | 0.00 | - | 2 jam lalu | [buka](belanja/belanja10.txt) |
| belanja11 | 1,000 | 0 | 0 | 0.00 | - | 2 jam lalu | [buka](belanja/belanja11.txt) |

sumber: [belanja-sd](https://github.com/enrikobastian/belanja-sd)

## Cara baca

```
faucet/faucetN.txt    klaim OK/gagal, FLOP masuk, 30 klaim terakhir
belanja/belanjaN.txt  aksi spend/claim, FLOP keluar, 30 aksi terakhir
STATUS.txt            ringkas semua akun, siapa diam / belum pernah
```

Alamat wallet dipendekkan; IP/proxy/seed tidak pernah ditulis.
