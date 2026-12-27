// Penerima donate Mancing Bae (Cloudflare Worker).
// Saweria manggil https://ALAMAT-WORKER/KUNCI tiap ada donate. Kuncinya dibikin di panel admin game.
// Di sini nggak ada rahasia: benar atau nggaknya kunci dicek sama aturan database game.
const DB = 'https://kail-rahasia-default-rtdb.asia-southeast1.firebasedatabase.app';
const teks = (x, n) => typeof x === 'string' ? [...x.replace(/[\u0000-\u001f\u007f]/g, ' ').trim()].slice(0, n).join('') : '';
const jawab = (s, c = 200) => new Response(s, { status: c, headers: { 'content-type': 'text/plain; charset=utf-8' } });

export default {
  async fetch(req, env = {}) {
    const url = new URL(req.url), kunci = url.pathname.slice(1);
    if (req.method !== 'POST') return jawab('Penerima donate Mancing Bae nyala.');
    if (!/^[a-z0-9]{32}$/.test(kunci)) return jawab('Kunci salah', 403);
    const isi = await req.text();
    if (isi.length > 20000) return jawab('Kepanjangan', 413);
    let d;
    try { d = JSON.parse(isi); } catch { return jawab('Bukan JSON', 400); }
    const jumlah = Math.round(Number(d && d.amount_raw));
    if (!d || d.type && d.type !== 'donation' || !(jumlah > 0 && jumlah < 1e10)) return jawab('Bukan donate, dilewat');
    // satu donate cuma masuk sekali. Donate tes dari Saweria id-nya nol semua, jadi dikasih id acak
    let id = String(d.id || '').toLowerCase().replace(/[^a-z0-9]/g, '').slice(0, 40);
    if (id.length < 6 || /^0+$/.test(id)) id = crypto.randomUUID().replace(/-/g, '');
    // email donatur sengaja nggak diterusin
    const j = JSON.stringify({ n: teks(d.donator_name, 30), a: jumlah, x: teks(d.message, 200) });
    const r = await fetch((env.DB || DB) + '/.json' + (env.NS ? '?ns=' + env.NS : ''), {
      method: 'PATCH', headers: { 'content-type': 'application/json' },
      body: JSON.stringify({ ['donasi/' + id]: { j, t: { '.sv': 'timestamp' } }, ['donasiK/' + id]: kunci }),
    });
    if (r.ok) return jawab('Masuk ke game');
    if (r.status === 401 || r.status === 403) return jawab('Ditolak: kunci salah, atau donate ini sudah pernah masuk', 403);
    return jawab('Database game lagi gangguan', 502);
  },
};
