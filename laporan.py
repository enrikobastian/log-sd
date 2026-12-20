"""laporan.py - susun laporan dari wallet.json + scan_cache.jsonl, tulis ke 4laporan/.

  python laporan.py              tulis README.md + STATUS.txt + laporan/faucetN.txt
  python laporan.py --cek        tampilkan rekap ke layar, tidak menulis
  python laporan.py --push       susun lalu commit + push ke repo log-sd

Sumber (semua lokal, tanpa jaringan):
  wallet.json         nama, alamat, kerja faucet/belanja, nomor 1..1000
  scan_cache.jsonl    hasil scan.py: saldo, nonce, channel, escrow
  proxy.txt           hanya dibaca kalau ada; tidak pernah dipakai di sini

Keluarannya:
  README.md           tabel 11 akun + total  (tampil di halaman GitHub)
  STATUS.txt          ringkas teks polos
  laporan/faucetN.txt rincian 1 akun: 1000 wallet bernomor + angka scan
"""
import json
import pathlib
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

ROOT = pathlib.Path(__file__).resolve().parent
WALLET = ROOT / 'wallet.json'
CACHE = ROOT / 'scan_cache.jsonl'
OUT = ROOT / 'laporan'


def baca_wallet():
    if not WALLET.exists():
        raise SystemExit(f'wallet.json tidak ada: {WALLET}')
    d = json.loads(WALLET.read_text(encoding='utf-8'))
    akun = sorted((k for k in d if k != 'info'), key=lambda k: int(k[6:]))
    return d.get('info', {}), akun, d


def baca_scan():
    ada = {}
    if not CACHE.exists():
        return ada
    for ln in CACHE.read_text(encoding='utf-8', errors='replace').splitlines():
        ln = ln.strip()
        if ln.startswith('{'):
            try:
                r = json.loads(ln)
                if r.get('alamat'):
                    ada[r['alamat']] = r
            except ValueError:
                pass
    return ada


def ringkas(w, s):
    """Satu wallet -> dict angka siap tulis."""
    f = w.get('faucet') or {}
    b = w.get('belanja') or {}
    return {
        'n': w.get('n', 0),
        'nama': w.get('nama', ''),
        'alamat': w.get('alamat', ''),
        'saldo': (s or {}).get('saldo', w.get('saldo', 0.0)),
        'nonce': (s or {}).get('nonce', '-'),
        'tx': (s or {}).get('tx', '-'),
        'dibuat': (s or {}).get('dibuat', '-'),
        'channel': (s or {}).get('channel', 0),
        'settled': (s or {}).get('settled', 0),
        'miner_paid': (s or {}).get('miner_paid', 0.0),
        'ok_f': f.get('ok', 0), 'gagal_f': f.get('gagal', 0),
        'claim_f': f.get('claim', 0), 't_f': f.get('t', '') or '-',
        'ok_b': b.get('ok', 0), 'gagal_b': b.get('gagal', 0),
        'spend_b': b.get('spend', 0), 'flop_b': b.get('flop', 0.0),
        't_b': b.get('t', '') or '-',
    }


def tulis_akun(nama, baris, scan_n):
    L = [f'{nama.upper()} | LAPORAN | {time.strftime("%Y-%m-%d %H:%M")}',
         f'wallet: {len(baris):,} | terscan: {scan_n:,} | '
         f'punya saldo >0: {sum(1 for r in baris if r["saldo"] > 0):,}',
         f'total saldo: {sum(r["saldo"] for r in baris):.4f} FLOP | '
         f'total ke miner: {sum(r["miner_paid"] for r in baris):.4f} FLOP',
         'kolom: ok/gagal faucet, spend/FLOP belanja, ch dari scan',
         '-' * 104,
         f'{"no":>4} {"wallet":22} {"alamat":12} {"saldo":>9} {"ok":>4} {"gagal":>5} '
         f'{"spend":>5} {"flop":>8} {"ch":>3}  terakhir']
    for r in baris:
        L.append(f'{r["n"]:>4} {r["nama"][:22]:22} {r["alamat"][:10]}.. '
                 f'{r["saldo"]:>9.4f} {r["ok_f"]:>4} {r["gagal_f"]:>5} '
                 f'{r["spend_b"]:>5} {r["flop_b"]:>8.2f} {r["channel"]:>3} '
                 f'  {max(r["t_f"], r["t_b"])[:16]}')
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f'{nama}.txt').write_text('\n'.join(L) + '\n', encoding='utf-8')


def tulis_wallet(nama, baris, agent=''):
    """Satu file .env per akun. Tanpa private key, tanpa encoded, tanpa nama file keystore."""
    W = ROOT / 'wallet'
    W.mkdir(exist_ok=True)
    nomor = int(nama[6:])
    kunci = f'{nomor:02d}-{agent or nama}'  # urut angka, lalu nama agent wallet
    tot_saldo = sum(r['saldo'] for r in baris)
    L = [f'# {nama.upper()} - detail wallet FLOP testnet',
         f'# agent wallet: {agent or "-"}',
         f'# dibuat g.py/laporan.py {time.strftime("%Y-%m-%d %H:%M")}',
         '# private key TIDAK ada di file ini (repo publik). unduh: 5login/login.py',
         f'AKUN={nama}',
         f'AGENT_WALLET={agent}',
         f'JUMLAH_WALLET={len(baris)}',
         f'TERSCAN={sum(1 for r in baris if r["nonce"] != "-")}',
         f'TOTAL_SALDO_FLOP={tot_saldo:.4f}',
         f'TOTAL_KE_MINER_FLOP={sum(r["miner_paid"] for r in baris):.4f}',
         '']
    for r in baris:
        p = f'WALLET_{r["n"]:04d}'
        L.append(f'{p}_NAMA="{r["nama"]}"')
        L.append(f'{p}_ALAMAT={r["alamat"]}')
        L.append(f'{p}_SALDO={r["saldo"]:.4f}')
        L.append(f'{p}_NONCE={r["nonce"]}')
        L.append(f'{p}_TX={r["tx"]}')
        L.append(f'{p}_DIBUAT="{r["dibuat"]}"')
        L.append(f'{p}_CHANNEL={r["channel"]}')
        L.append(f'{p}_SETTLED={r["settled"]}')
        L.append(f'{p}_MINER_PAID={r["miner_paid"]:.4f}')
        L.append(f'{p}_OK_FAUCET={r["ok_f"]}')
        L.append(f'{p}_GAGAL_FAUCET={r["gagal_f"]}')
        L.append(f'{p}_SPEND_BELANJA={r["spend_b"]}')
        L.append(f'{p}_FLOP_BELANJA={r["flop_b"]:.4f}')
        L.append(f'{p}_TERAKHIR="{max(r["t_f"], r["t_b"])}"')
        L.append(f'{p}_SCAN=https://testnet.flopscan.io/account/{r["alamat"]}')
        L.append('')
    (W / f'{kunci}.env').write_text('\n'.join(L) + '\n', encoding='utf-8')
    return [{'n': r['n'], 'nama': r['nama'], 'alamat': r['alamat'],
             'saldo': r['saldo'], 'nonce': r['nonce'], 'tx': r['tx'],
             'dibuat': r['dibuat'], 'channel': r['channel'],
             'settled': r['settled'], 'miner_paid': r['miner_paid'],
             'ok_faucet': r['ok_f'], 'gagal_faucet': r['gagal_f'],
             'spend_belanja': r['spend_b'], 'flop_belanja': r['flop_b'],
             'terakhir': max(r['t_f'], r['t_b'])}
            for r in baris]


def main(argv):
    info, akun, data = baca_wallet()
    scan = baca_scan()
    semua = {}
    for k in akun:
        semua[k] = [ringkas(w, scan.get(w['alamat'])) for w in data[k]]

    tot_w = sum(len(v) for v in semua.values())
    tot_saldo = sum(r['saldo'] for v in semua.values() for r in v)
    tot_ok = sum(r['ok_f'] for v in semua.values() for r in v)
    tot_g = sum(r['gagal_f'] for v in semua.values() for r in v)
    tot_spend = sum(r['spend_b'] for v in semua.values() for r in v)
    tot_flop = sum(r['flop_b'] for v in semua.values() for r in v)
    terscan = sum(1 for v in semua.values() for r in v if r['nonce'] != '-')

    if '--cek' in argv:
        print(f'{"akun":10} {"wallet":>7} {"terscan":>8} {"saldo":>11} '
              f'{"ok":>5} {"gagal":>6} {"spend":>6} {"flop":>9}')
        for k in akun:
            v = semua[k]
            print(f'{k:10} {len(v):>7} {sum(1 for r in v if r["nonce"] != "-"):>8} '
                  f'{sum(r["saldo"] for r in v):>11.4f} {sum(r["ok_f"] for r in v):>5} '
                  f'{sum(r["gagal_f"] for r in v):>6} {sum(r["spend_b"] for r in v):>6} '
                  f'{sum(r["flop_b"] for r in v):>9.2f}')
        print(f'\ntotal: {tot_w:,} wallet | terscan {terscan:,} | '
              f'saldo {tot_saldo:.4f} FLOP')
        return 0

    for k in akun:
        tulis_akun(k, semua[k], sum(1 for r in semua[k] if r['nonce'] != '-'))
    idx = {'info': {'dibuat': time.strftime('%Y-%m-%d %H:%M:%S'),
                    'sumber': 'wallet.json + scan_cache.jsonl',
                    'akun': len(akun), 'total_wallet': tot_w,
                    'catatan': ('hanya alamat + statistik; private key TIDAK ada '
                                'di repo ini (repo publik)')}}
    for k in akun:
        idx[k] = tulis_wallet(k, semua[k], data[k][0].get('nama', '') if data[k] else '')
    (ROOT / 'wallet' / 'index.json').write_text(
        json.dumps(idx, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')

    L = ['# Pusat laporan FLOP testnet', '',
         f'update: {time.strftime("%Y-%m-%d %H:%M:%S")}', '',
         f'- akun        : {len(akun)}',
         f'- wallet      : {tot_w:,} (unik, faucet & belanja memakai wallet sama)',
         f'- terscan     : {terscan:,} wallet punya data on-chain',
         f'- saldo total : {tot_saldo:.4f} FLOP',
         f'- klaim faucet: {tot_ok:,} OK / {tot_g:,} gagal',
         f'- belanja     : {tot_spend:,} spend | {tot_flop:.2f} FLOP ke miner', '',
         '| akun | wallet | terscan | saldo FLOP | OK | gagal | spend | ke miner | log |',
         '|---|---|---|---|---|---|---|---|---|']
    for k in akun:
        v = semua[k]
        L.append(f'| {k} | {len(v):,} | {sum(1 for r in v if r["nonce"] != "-"):,} | '
                 f'{sum(r["saldo"] for r in v):.4f} | {sum(r["ok_f"] for r in v):,} | '
                 f'{sum(r["gagal_f"] for r in v):,} | {sum(r["spend_b"] for r in v):,} | '
                 f'{sum(r["flop_b"] for r in v):.2f} | [buka](laporan/{k}.txt) |')
    L.append(f'| **TOTAL** | **{tot_w:,}** | **{terscan:,}** | '
             f'**{tot_saldo:.4f}** | **{tot_ok:,}** | **{tot_g:,}** | '
             f'**{tot_spend:,}** | **{tot_flop:.2f}** | '
             f'[semua](laporan/) |')
    L += ['', '## Cara baca', '',
          '```',
          'laporan/faucetN.txt  1000 wallet bernomor + saldo + kerja',
          'wallet/faucetNN.env  detail 1000 wallet, format .env (tanpa key)',
          'wallet/index.json    mesin baca: alamat, saldo, statistik (tanpa key)',
          'scan_cache.jsonl     hasil scan.py (saldo, nonce, channel)', '```', '',
          'Alamat dipendekkan. Private key, seed, dan proxy tidak pernah masuk repo.',
          '',
          'Catatan: `/api/escrows` dan `/api/transactions` di scan mengabaikan',
          'parameter `account` (alamat acak pun dapat data global), jadi tidak dipakai.']
    (ROOT / 'README.md').write_text('\n'.join(L) + '\n', encoding='utf-8')

    S = [f'STATUS LAPORAN | {time.strftime("%Y-%m-%d %H:%M:%S")}',
         f'{len(akun)} akun | {tot_w:,} wallet | terscan {terscan:,} | '
         f'saldo {tot_saldo:.4f} FLOP', '',
         f'{"akun":10} {"wallet":>7} {"terscan":>8} {"saldo":>11} {"ok":>5} '
         f'{"gagal":>6} {"spend":>6} {"flop":>9}']
    for k in akun:
        v = semua[k]
        S.append(f'{k:10} {len(v):>7} {sum(1 for r in v if r["nonce"] != "-"):>8} '
                 f'{sum(r["saldo"] for r in v):>11.4f} {sum(r["ok_f"] for r in v):>5} '
                 f'{sum(r["gagal_f"] for r in v):>6} {sum(r["spend_b"] for r in v):>6} '
                 f'{sum(r["flop_b"] for r in v):>9.2f}')
    S.append(f'{"TOTAL":10} {tot_w:>7,} {terscan:>8,} '
             f'{tot_saldo:>11.4f} {tot_ok:>5,} {tot_g:>6,} {tot_spend:>6,} '
             f'{tot_flop:>9.2f}')
    (ROOT / 'STATUS.txt').write_text('\n'.join(S) + '\n', encoding='utf-8')
    print(f'  tulis README.md + STATUS.txt + {len(akun)} berkas laporan/ '
          f'| {tot_w:,} wallet | terscan {terscan:,} | saldo {tot_saldo:.4f} FLOP')

    if '--push' not in argv:
        return 0
    for cmd, batas in ((['git', 'add', '-A', '--', '.'], 90),
                       (['git', 'commit', '-m',
                         f'laporan: {time.strftime("%Y-%m-%d %H:%M")}'], 60),
                       (['git', 'push', 'origin', 'HEAD:main'], 120)):
        r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True,
                           encoding='utf-8', errors='replace', timeout=batas)
        if r.returncode != 0:
            k = (r.stderr or r.stdout or '').strip()
            if any(x in k.lower() for x in ('nothing to commit', 'up-to-date',
                                            'everything up-to-date')):
                print('  push: tidak ada perubahan')
                return 0
            print(f'  push GAGAL: {k[-200:]}')
            return 1
    print('  push: OK')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
