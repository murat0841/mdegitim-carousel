"""Telegram onay köprüsü. Anahtarlar yalnızca GitHub Secrets'tan okunur.
posts/<ad>/post.json {"buffer_post_id": "...", "caption": "..."} -> Telegram'a gönderilir.
stories/<ad>/story.json {"buffer_post_id": "..."} + story.png -> hikaye olarak gönderilir.
Yanıt "onay" / "red" -> state/<ad>.json (hikayede state/stories/<ad>.json) içine yazılır."""
import json, os, sys, time, pathlib, requests

TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN', '').strip()
CHAT = os.environ.get('TELEGRAM_CHAT_ID', '').strip()
ROOT = pathlib.Path('.')

def api(method, data=None, files=None):
    try:
        r = requests.post(f'https://api.telegram.org/bot{TOKEN}/{method}', data=data, files=files, timeout=60)
        j = r.json()
    except Exception as e:  # hata metni anahtarlı adresi içerebilir, yazdırma
        sys.exit(f'Telegram {method}: bağlantı hatası ({type(e).__name__})')
    if not j.get('ok'):
        sys.exit(f"Telegram {method}: {j.get('error_code')} {j.get('description')}")
    return j['result']

def say(text, chat=None):
    api('sendMessage', {'chat_id': chat or CHAT, 'text': text})

def save(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

def setup():
    """Chat ID yoksa bota yazan kişiye kendi numarasını gönderir; varsa test mesajı atar."""
    if CHAT:
        say('✅ Bağlantı testi başarılı. Carousel onayları bu sohbete gelecek.')
        return print('Test mesajı gönderildi.')
    chats = {u['message']['chat']['id'] for u in api('getUpdates') if 'message' in u}
    if not chats:
        sys.exit('Önce bota Telegram\'dan "merhaba" yazın, sonra yeniden çalıştırın.')
    for c in chats:
        say(f'Chat ID: {c}\nBunu GitHub\'da TELEGRAM_CHAT_ID adıyla ekleyin.', c)
    print('Chat ID Telegram üzerinden gönderildi.')

def send():
    for meta in sorted(ROOT.glob('posts/*/post.json')):
        name = meta.parent.name
        st = ROOT / 'state' / f'{name}.json'
        if st.exists():
            continue
        info = json.loads(meta.read_text(encoding='utf-8'))
        images = sorted(meta.parent.glob('slide_*.png'))
        if not 2 <= len(images) <= 10:
            sys.exit(f'{name}: 2-10 görsel gerekli, bulunan {len(images)}')
        files = {f'f{i}': (p.name, p.read_bytes(), 'image/png') for i, p in enumerate(images)}
        media = [{'type': 'photo', 'media': f'attach://f{i}'} for i in range(len(images))]
        api('sendMediaGroup', {'chat_id': CHAT, 'media': json.dumps(media)}, files)
        say(info['caption'])
        m = api('sendMessage', {'chat_id': CHAT, 'text':
            f'👆 {name}\nYayın saati 12:10. 11:30\'a kadar "onay" veya "red" yazın. Onay yoksa yayınlanmaz.'})
        save(st, {'buffer_post_id': info['buffer_post_id'], 'sent_at': m['date'],
                  'message_id': m['message_id'], 'decision': None})

def send_stories():
    for meta in sorted(ROOT.glob('stories/*/story.json')):
        name = meta.parent.name
        st = ROOT / 'state' / 'stories' / f'{name}.json'
        if st.exists():
            continue
        info = json.loads(meta.read_text(encoding='utf-8'))
        image = meta.parent / 'story.png'
        if not image.is_file():
            sys.exit(f'{name}: story.png bulunamadı')
        api('sendPhoto', {'chat_id': CHAT}, {'photo': (image.name, image.read_bytes(), 'image/png')})
        m = api('sendMessage', {'chat_id': CHAT, 'text':
            f'👆 HİKAYE {name}\nYayın saati 21:00. 20:30\'a kadar "onay" veya "red" yazın. Onay yoksa yayınlanmaz.'})
        save(st, {'buffer_post_id': info['buffer_post_id'], 'sent_at': m['date'],
                  'message_id': m['message_id'], 'decision': None})

def poll():
    states = sorted([*ROOT.glob('state/*.json'), *ROOT.glob('state/stories/*.json')], key=lambda p: json.loads(p.read_text())['sent_at'])
    if not states:
        return print('Bekleyen gönderi yok.')
    st = states[-1]                       # yalnızca en son gönderilen için karar alınır
    s = json.loads(st.read_text(encoding='utf-8'))
    decision = at = None
    for u in api('getUpdates', {'offset': -100}):
        m = u.get('message') or {}
        if str(m.get('chat', {}).get('id')) != CHAT or m.get('message_id', 0) <= s['message_id']:
            continue
        word = m.get('text', '').strip().rstrip('.!').lower()
        if word in ('onay', 'red'):
            decision, at = word, m['date']  # son yazılan geçerli
    if decision and (decision, at) != (s.get('decision'), s.get('decided_at')):
        s.update(decision=decision, decided_at=at)
        save(st, s)
        when = '21:00' if st.parent.name == 'stories' else '12:10'
        say(f'✅ Onay alındı. {when} için planlanacak.' if decision == 'onay' else '⛔ Reddedildi. Yayınlanmayacak.')
    print('Karar:', s.get('decision'))

if __name__ == '__main__':
    mode = sys.argv[1]
    if not TOKEN:
        sys.exit('TELEGRAM_BOT_TOKEN gizli anahtarı eksik.')
    if mode != 'setup' and not CHAT:
        sys.exit('TELEGRAM_CHAT_ID gizli anahtarı eksik.')
    {'setup': setup, 'send': lambda: (send(), send_stories()), 'poll': poll}[mode]()
