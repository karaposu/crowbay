# filepath: src/i18n/tr.py

"""Türkçe (Turkish) catalog. Mirrors the keys in `en.py`. Polished pass done.
Decisions (founder may override): brand/role terms kept as English
(Crowdjump, Jumper, Launcher, USDT); informal address (sen); counts kept
label-style. Founder (TR-native) reviewed 2026-06-24 — approved as-is."""

STRINGS: dict[str, str] = {
    # --- core / menu ---
    "WELCOME": (
        "<b>Crowdjump</b>'a hoş geldin!\n\n"
        "Bir görev başlat — kalabalık üzerine atlar.\n"
        "Sana uygun görevlere atlayarak para kazan.\n\n"
        "Ne yapmak istersin?"
    ),
    "HELP": (
        "<b>Crowdjump</b> — bir görev başlat, kalabalık üzerine atlasın.\n\n"
        "/start — ana menü\n"
        "/launch — görev oluştur (sen ödersin, Jumper'lar yapar)\n"
        "/browse — atlayabileceğin açık görevleri gör\n"
        "/mytasks — başlattığın görevler\n"
        "/myjumps — atladığın görevler\n"
        "/profile — hesabın ve doğrulama durumun\n"
        "/lang — dilini değiştir\n"
        "/cancel — yarıda kaldığımız işi iptal et"
    ),
    "GROUP_REJECT": "Yalnızca özel sohbetlerde çalışırım — bana doğrudan mesaj at.",
    "CANCELLED": "İptal edildi. Ana menüye dön: /start",
    "NOTHING_TO_CANCEL": "Devam eden bir işlem yok. Menü için /start.",
    "GENERIC_ERROR": "Bende bir şeyler ters gitti. Lütfen tekrar dene.",
    "API_UNREACHABLE": "Şu anda Crowdjump sunucusuna ulaşamıyorum — birazdan tekrar dene.",
    "API_ERROR_PREFIX": "Bunu yapamam: {detail}",
    "PROFILE_TEMPLATE": (
        "<b>Profilin</b>\n"
        "Telegram: @{handle}\n"
        "E-posta: {email}\n"
        "Doğrulamalar: {verifications}\n"
        "Güven puanı: {trust}\n\n"
        "<i>Kimlik doğrulama çok yakında — doğrulanmış Jumper'lar daha fazla göreve erişir.</i>"
    ),

    # --- language picker ---
    "CHOOSE_LANGUAGE": "🌐 Choose your language / Dilinizi seçin / Выберите язык:",
    "LANGUAGE_SET": "✅ Dil <b>Türkçe</b> olarak ayarlandı.",
    "BTN_CHANGE_LANGUAGE": "🌐 Dil",

    # --- F2 onboarding explainer (shown once, after the first language pick) ---
    "EXPLAINER_INTRO": (
        "🐦 <b>Crowdjump sana gerçek, doğrulanmış insanlardan oluşan bir iş gücü verir — "
        "ve kimin yapacağını sen seçersin.</b>\n\n"
        "Gerçek insanlar (seçtiğin yaş, şehir ve ilgi alanları) görevi gerçekten yapar ve "
        "videoyla kanıtlar — bot yok, sahte yok. Etkileşim <b>gerçek</b> olduğu için, "
        "algoritma da onu gerçek olarak görür. Seni öne çıkaran şey budur."
    ),
    "EXPLAINER_USES": (
        "<b>Crowdjump ile şunları yapabilirsin:</b>\n\n"
        "📈 Tam istediğin kitleden gerçek beğeni, takip ve görüntülenme al — yaşa, şehre, "
        "hatta üniversiteye göre — böylece algoritmayı aşabilir, çok daha fazla kişiye "
        "ulaşabilir, hatta <b>Keşfet</b>'e bile düşebilirsin.\n\n"
        "🧪 Uygulamanı gerçek kullanıcılara denet — gerçekten kullanır, ne düşündüklerini "
        "söyler, bazıları kalıcı olabilir.\n\n"
        "📊 Bir LinkedIn ya da Reddit gönderine gerçek erişim ve etkileşim kazandır.\n\n"
        "⭐ Ürününü gerçekten kullanan ya da mekânını ziyaret eden gerçek insanlardan "
        "dürüst yorumlar al.\n\n"
        "…ve çok daha fazlası."
    ),
    "BTN_GOT_IT": "Anladım — başlayalım 🚀",

    # --- browse / jump ---
    "BROWSE_EMPTY": "Şu anda açık görev yok — birazdan tekrar bak!",
    "BROWSE_CARD": (
        "<b>Görev {index}/{total}</b>\n\n"
        "📝 {desc}\n\n"
        "💵 Kazancın: <b>{you_earn} USDT</b>\n"
        "🐦 Kontenjan: {num_jumpers}\n"
        "🏷 Kategori: {category}\n"
        "✅ {approval}"
    ),
    "JUMP_ACTIVE": (
        "🐦 <b>#{task_id}</b> numaralı göreve atladın! Ekranını kaydederek görevi yap, "
        "sonra /myjumps üzerinden kanıtını gönder."
    ),
    "JUMP_PENDING": (
        "⏳ <b>#{task_id}</b> numaralı görev için başvurun gönderildi — Launcher, "
        "Jumper'ları elle onaylıyor. Sonucu /myjumps üzerinden göreceksin."
    ),

    # --- my jumps ---
    "MY_JUMPS_EMPTY": "Henüz hiçbir göreve atlamadın. /browse dene!",
    "MY_JUMPS_HEADER": "<b>Atlamaların</b>",
    "MY_JUMPS_TRUNCATED": "<i>…{total} içinden {shown} gösteriliyor</i>",
    "FORFEITED_OK": "🏳️ #{task_id} numaralı görevden çekildin. Kontenjan yeniden boş.",

    # --- my tasks (Launcher) ---
    "MY_TASKS_EMPTY": "Henüz hiçbir görev başlatmadın. /launch dene!",
    "MY_TASKS_HEADER": "<b>Başlattığın görevler</b>",
    "MY_TASKS_TRUNCATED": "<i>…{total} içinden {shown} gösteriliyor</i>",
    "TASK_JUMPS_EMPTY": "#{task_id} numaralı görevde henüz Jumper yok.",
    "TASK_JUMPS_HEADER": "<b>#{task_id} numaralı görevin Jumper'ları</b>",

    # --- launch flow ---
    "LAUNCH_ASK_DESC": (
        "<b>Adım 1/6 · Açıklama</b>\nJumper'lar ne yapsın? Görevi kendi cümlelerinle anlat."
    ),
    "LAUNCH_DESC_INVALID": "Lütfen görevi 1–5000 karakterle anlat.",
    "LAUNCH_ASK_BUDGET": (
        "<b>Adım 2/6 · Bütçe</b>\nBu görevin toplam bütçesi, USDT olarak (sadece bir sayı, örn. 50):"
    ),
    "LAUNCH_ASK_YOU_EARN": "<b>Adım 2/6 · Ödeme</b>\nHer Jumper ne kadar kazanır? (örn. 5)",
    "LAUNCH_ASK_NUM_JUMPERS": "<b>Adım 2/6 · Jumper sayısı</b>\nKaç Jumper'a ihtiyacın var? (örn. 10)",
    "LAUNCH_NUMBER_INVALID": "Bu pozitif bir sayı gibi görünmüyor — tekrar dene (örn. 50):",
    "LAUNCH_COUNT_INVALID": "1 ile 10000 arasında tam bir sayı gir:",
    "LAUNCH_EARN_EXCEEDS_BUDGET": (
        "Tek bir Jumper, bütçenin tamamından ({budget}) fazlasını kazanamaz. Daha küçük bir sayı dene:"
    ),
    "LAUNCH_BUDGET_SHORT": (
        "Bunun için toplam {total} gerekir ama bütçen {budget}.\n"
        "Bu ödemeyle en fazla <b>{max_affordable}</b> Jumper karşılayabilirsin — "
        "daha küçük bir sayı gir:"
    ),
    "LAUNCH_ASK_LOCATION": (
        "<b>Adım 3/6 · Filtreler — konum</b>\n"
        "Jumper'lar nereden olsun? Serbestçe yaz (örn. <i>Almanya</i>, "
        "<i>İstanbul</i>, <i>Rusya hariç EMEA</i>) — ya da atla:"
    ),
    "LAUNCH_ASK_AGE": "<b>Adım 3/6 · Filtreler — yaş</b>\nBir aralık seç ya da <i>21-30</i> gibi yaz:",
    "LAUNCH_AGE_INVALID": (
        "<i>21-30</i> gibi bir yaş aralığı yaz (ya da 18+ için <i>18-</i>), veya bir düğme seç:"
    ),
    "LAUNCH_ASK_GENDER": "<b>Adım 3/6 · Filtreler — cinsiyet</b>",
    "LAUNCH_ASK_DEADLINE": (
        "<b>Adım 4/6 · Son tarih</b>\nGönderimler kaç gün içinde yapılmalı? "
        "Gün sayısı yaz ya da atla:"
    ),
    "LAUNCH_DEADLINE_INVALID": "1 ile 365 arasında tam bir gün sayısı, ya da atla:",
    "LAUNCH_ASK_MANUAL": (
        "<b>Adım 5/6 · Jumper onayı</b>\n"
        "Uyan herkesi otomatik kabul et mi, yoksa her Jumper'ı kendin mi onaylarsın?"
    ),
    "LAUNCH_SUMMARY": (
        "<b>Adım 6/6 · Görevini onayla</b>\n\n"
        "📝 {desc}\n\n"
        "💰 Bütçe: {budget} USDT\n"
        "🐦 {num_jumpers} Jumper × {you_earn} USDT\n"
        "🎯 Kim: {filters}\n"
        "⏰ Son tarih: {deadline}\n"
        "✅ Mod: {approval}\n\n"
        "Başlatılsın mı?"
    ),
    "LAUNCH_AUDIENCE_LINE": "👥 Şu anda uyan doğrulanmış Jumper'lar: <b>{audience}</b>",
    "LAUNCH_DONE": (
        "🚀 <b>#{task_id} numaralı görev başlatıldı!</b>\n"
        "Artık Jumper'lara görünür (kontenjan: {num_jumpers}).\n\n"
        "<i>Emanet (escrow) finansmanı ödeme bileşeniyle gelir — şimdilik bu geliştirme "
        "sürümünde görevler fonsuz başlar.</i>"
    ),

    # --- submit proof ---
    "SUBMIT_ASK_FILE": (
        "📤 <b>#{task_id} numaralı görev için kanıt gönder</b>\n"
        "Ekran kaydını video ya da dosya olarak gönder (en fazla {limit} MB)."
    ),
    "FILE_TOO_BIG": (
        "Bu dosya {size_mb} MB — şu anda en fazla <b>{limit} MB</b> alabiliyorum.\n\n"
        "İpucu: kaydı yalnızca görevi gösterecek şekilde kırp ya da 720p olarak dışa aktar. "
        "Sonra tekrar gönder."
    ),
    "SUBMIT_RECEIVED_STUB": (
        "📨 #{task_id} numaralı görev için kaydını aldım!\n"
        "<i>Doğrulama bu geliştirme sürümünde çok yakında — dosya henüz saklanmadı ve "
        "atlaman aktif kalıyor.</i>"
    ),
    "SUBMIT_DONE": (
        "✅ #{task_id} numaralı görev için kanıt gönderildi!\n"
        "<i>Launcher kaydını inceleyecek.</i>"
    ),
    "SUBMIT_NOT_A_FILE": "Lütfen ekran kaydını video ya da dosya olarak gönder — ya da /cancel.",

    # --- identity verification ---
    "VERIFY_CONSENT": (
        "🪪 <b>Kimliğini doğrula</b>\n"
        "Yaşını, cinsiyetini ve konumunu doğrulamak için resmi kimliğinin bir fotoğrafını "
        "ve kısa bir selfie videosu isteyeceğiz. Bir operatör bunları inceler, doğrulanmış "
        "bilgileri kaydeder ve orijinal dosyalar sonrasında silinir.\n\n"
        "Kimlik verilerinin işlenmesini onaylamak için <b>Kabul ediyorum</b>'a dokun, ya da /cancel."
    ),
    "VERIFY_ASK_ID": (
        "📸 <b>Resmi kimliğinin net bir fotoğrafını</b> gönder "
        "(pasaport, nüfus cüzdanı ya da ehliyet)."
    ),
    "VERIFY_ASK_SELFIE": "🤳 Şimdi kısa bir <b>selfie videosu</b> gönder (birkaç saniye).",
    "VERIFY_DONE": (
        "✅ Teşekkürler — kanıtların alındı.\n"
        "<i>Bir operatör bunları inceleyecek ve doğrulanmış bilgilerin profilinde görünecek.</i>"
    ),
    "VERIFY_NOT_A_PHOTO": "Lütfen kimliğinin bir <b>fotoğrafını</b> gönder (ya da dosya) — ya da /cancel.",
    "VERIFY_NOT_A_VIDEO": "Lütfen kısa bir <b>selfie videosu</b> gönder (ya da dosya) — ya da /cancel.",

    # --- inline callback answers + flood notices ---
    "CB_APPROVED": "Onaylandı ✅",
    "CB_DECLINED": "Reddedildi",
    "CB_JUMPED": "Atladın! 🐦",
    "CB_CANCELLED": "İptal edildi",
    "CB_FORFEITED": "Çekildin",
    "CB_STARTING_OVER": "Baştan başlıyoruz",
    "FLOOD_MSG": "Sakin ol — bana bir saniye ver. 🐦",
    "FLOOD_CALLBACK": "Biraz yavaşla 🐦",
    "CLARIFY_ASK_ANSWER": "Cevabını yaz:",
    "CLARIFY_ASK_EDIT": "Görevini yeniden yaz — Jumper'lar ne yapsın?",
    "CARD_TASK_CREATED": "Görev oluşturuldu.",
    "CARD_CANCELLED": "İptal edildi.",
    "CARD_CANT_LAUNCH": "Henüz başlatılamıyor: {detail}",

    # --- button / keyboard labels ---
    "BTN_LAUNCH": "🚀 Görev başlat",
    "BTN_BROWSE": "👀 Görevlere göz at",
    "BTN_MY_TASKS": "📋 Görevlerim",
    "BTN_MY_JUMPS": "🐦 Atlamalarım",
    "BTN_PROFILE": "👤 Profil",
    "BTN_HELP": "❓ Yardım",
    "BTN_CANCEL": "✖️ İptal",
    "OPT_ANYWHERE": "🌍 Her yer (atla)",
    "OPT_AGE_18_25": "18–25",
    "OPT_AGE_25_35": "25–35",
    "OPT_AGE_18_PLUS": "18+",
    "OPT_AGE_ANY": "Her yaş (atla)",
    "OPT_FEMALE": "Kadın",
    "OPT_MALE": "Erkek",
    "OPT_GENDER_ANY": "Farketmez (atla)",
    "OPT_NO_DEADLINE": "Son tarih yok (atla)",
    "OPT_AUTO_ACCEPT": "⚡ Jumper'ları otomatik kabul et",
    "OPT_MANUAL_APPROVE": "✅ Her Jumper'ı kendim onaylarım",
    "OPT_LAUNCH_IT": "🚀 Başlat",
    "OPT_START_OVER": "↩️ Baştan başla",

    # --- nav / per-item action buttons + dynamic labels ---
    "BTN_PREV": "⬅️ Önceki",
    "BTN_NEXT": "Sonraki ➡️",
    "BTN_MENU": "↩️ Menü",
    "BTN_JUMP_ON": "🐦 Buna atla",
    "BTN_FORFEIT": "🏳️ Vazgeç #{id}",
    "BTN_SUBMIT_PROOF": "📤 Kanıt gönder #{id}",
    "BTN_JUMPERS_OF": "👥 #{id} Jumper'ları",
    "BTN_APPROVE_JUMPER": "✅ Onayla {id}",
    "BTN_DECLINE_JUMPER": "❌ Reddet {id}",
    "CANT_JUMP_PREFIX": "Atlayamazsın: {detail}",
    "APPROVAL_MANUAL": "elle onay",
    "APPROVAL_AUTO": "otomatik kabul",
    "CARD_LAUNCH_UNDERSTOOD": "🚀 Anlaşıldığı gibi başlat",
    "CARD_EDIT_BTN": "✏️ Düzenle",
}
