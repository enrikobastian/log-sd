# Pusat laporan FLOP testnet

update: 2026-12-20 21:12:37

- akun        : 11
- wallet      : 11,000 (unik, faucet & belanja memakai wallet sama)
- terscan     : 2 wallet punya data on-chain
- saldo total : 5016.4037 FLOP
- klaim faucet: 676 OK / 3,314 gagal
- belanja     : 43 spend | 286.54 FLOP ke miner

| akun | wallet | terscan | saldo FLOP | OK | gagal | spend | ke miner | log |
|---|---|---|---|---|---|---|---|---|
| faucet1 | 1,000 | 2 | 31.4037 | 72 | 1,578 | 43 | 286.54 | [buka](laporan/faucet1.txt) |
| faucet2 | 1,000 | 0 | 15.0000 | 45 | 1,308 | 0 | 0.00 | [buka](laporan/faucet2.txt) |
| faucet3 | 1,000 | 0 | 4925.0000 | 90 | 44 | 0 | 0.00 | [buka](laporan/faucet3.txt) |
| faucet4 | 1,000 | 0 | 0.0000 | 101 | 58 | 0 | 0.00 | [buka](laporan/faucet4.txt) |
| faucet5 | 1,000 | 0 | 15.0000 | 69 | 43 | 0 | 0.00 | [buka](laporan/faucet5.txt) |
| faucet6 | 1,000 | 0 | 0.0000 | 176 | 168 | 0 | 0.00 | [buka](laporan/faucet6.txt) |
| faucet7 | 1,000 | 0 | 0.0000 | 18 | 11 | 0 | 0.00 | [buka](laporan/faucet7.txt) |
| faucet8 | 1,000 | 0 | 0.0000 | 0 | 0 | 0 | 0.00 | [buka](laporan/faucet8.txt) |
| faucet9 | 1,000 | 0 | 0.0000 | 0 | 0 | 0 | 0.00 | [buka](laporan/faucet9.txt) |
| faucet10 | 1,000 | 0 | 0.0000 | 0 | 0 | 0 | 0.00 | [buka](laporan/faucet10.txt) |
| faucet11 | 1,000 | 0 | 30.0000 | 105 | 104 | 0 | 0.00 | [buka](laporan/faucet11.txt) |
| **TOTAL** | **11,000** | **2** | **5016.4037** | **676** | **3,314** | **43** | **286.54** | [semua](laporan/) |

## Cara baca

```
laporan/faucetN.txt  1000 wallet bernomor + saldo + kerja
wallet/faucetNN.env  detail 1000 wallet, format .env (tanpa key)
wallet/index.json    mesin baca: alamat, saldo, statistik (tanpa key)
scan_cache.jsonl     hasil scan.py (saldo, nonce, channel)
```

Alamat dipendekkan. Private key, seed, dan proxy tidak pernah masuk repo.

Catatan: `/api/escrows` dan `/api/transactions` di scan mengabaikan
parameter `account` (alamat acak pun dapat data global), jadi tidak dipakai.
