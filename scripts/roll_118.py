# v1.1.8 changelog roll: catalog c0..cMAX shift down + template relabel +
# bullet sync (mechanics per scripts/roll_117.py). Fail-fast: every edit in
# memory, asserts, THEN write files.
import json, re

CAT = "i18n/strings.json"
TPL = "templates/changelog/index.html"

NEW_DATE = {
    "en": "December 9, 2026", "de": "9. Dezember 2026",
    "es": "9 de diciembre de 2026", "fr": "9 décembre 2026",
    "it": "9 dicembre 2026", "pt": "9 de dezembro de 2026",
    "nl": "9 december 2026", "pl": "9 grudnia 2026",
    "ru": "9 декабря 2026", "uk": "9 грудня 2026",
    "tr": "9 Aralık 2026", "id": "9 Desember 2026",
    "ja": "2026年12月9日", "ko": "2026년 12월 9일", "zh": "2026年12月9日",
    "ar": "\u0669 \u062f\u064a\u0633\u0645\u0628\u0631 \u0662\u0660\u0662\u0666",
    "hi": "9 \u0926\u093f\u0938\u0902\u092c\u0930 2026",
    "th": "9 \u0e18.\u0e04. 2026",
    "vi": "9 th\u00e1ng 12, 2026",
}
SUMMARY = {
    "en": "Recurring reminders and reports finally keep their time through daylight saving.",
    "zh": "重复提醒和定时报告终于能扛过夏令时，始终保持设定时间。",
    "ja": "繰り返しリマインダーとレポートがついに夏時間でも時間をキープします。",
    "ko": "반복 알림과 리포트가 서머타임에도 설정 시간을 정확히 지킵니다.",
    "es": "Los recordatorios y los informes peri\u00f3dicos por fin mantienen su hora con el horario de verano.",
    "fr": "Rappels et rapports r\u00e9currents gardent enfin leur heure malgr\u00e9 le changement d'heure.",
    "de": "Wiederkehrende Erinnerungen und Berichte behalten bei der Zeitumstellung endlich ihre Uhrzeit.",
    "pt": "Lembretes e relat\u00f3rios recorrentes finalmente mant\u00eam o hor\u00e1rio no hor\u00e1rio de ver\u00e3o.",
    "it": "Promemoria e report ricorrenti tengono finalmente l'orario anche con il cambio ora.",
    "ru": "\u041f\u043e\u0432\u0442\u043e\u0440\u044f\u044e\u0449\u0438\u0435\u0441\u044f \u043d\u0430\u043f\u043e\u043c\u0438\u043d\u0430\u043d\u0438\u044f \u0438 \u043e\u0442\u0447\u0451\u0442\u044b \u043d\u0430\u043a\u043e\u043d\u0435\u0446 \u0441\u043e\u0445\u0440\u0430\u043d\u044f\u044e\u0442 \u0432\u0440\u0435\u043c\u044f \u043f\u0440\u0438 \u043f\u0435\u0440\u0435\u0445\u043e\u0434\u0435 \u043d\u0430 \u043b\u0435\u0442\u043d\u0435\u0435 \u0432\u0440\u0435\u043c\u044f.",
    "uk": "\u041f\u043e\u0432\u0442\u043e\u0440\u044e\u0432\u0430\u043d\u0456 \u043d\u0430\u0433\u0430\u0434\u0443\u0432\u0430\u043d\u043d\u044f \u0442\u0430 \u0437\u0432\u0456\u0442\u0438 \u043d\u0430\u0440\u0435\u0448\u0442\u0456 \u0437\u0431\u0435\u0440\u0456\u0433\u0430\u044e\u0442\u044c \u0447\u0430\u0441 \u043f\u0440\u0438 \u043f\u0435\u0440\u0435\u0445\u043e\u0434\u0456 \u043d\u0430 \u043b\u0456\u0442\u043d\u0456\u0439 \u0447\u0430\u0441.",
    "nl": "Terugkerende herinneringen en rapporten houden eindelijk hun tijd bij de zomertijd.",
    "pl": "Przypomnienia cykliczne i raporty wreszcie trzymaj\u0105 godzin\u0119 przy zmianie czasu.",
    "tr": "Yinelenen hat\u0131rlatmalar ve raporlar saat de\u011fi\u015fiminde sonunda saatinizi koruyor.",
    "id": "Pengingat dan laporan berulang akhirnya tetap pada waktunya saat DST berubah.",
    "hi": "\u0926\u094b\u0939\u0930\u093e\u090f \u091c\u093e\u0928\u0947 \u0935\u093e\u0932\u0947 \u0930\u093f\u092e\u093e\u0908\u0902\u0921\u0930 \u0914\u0930 \u0930\u093f\u092a\u094b\u0930\u094d\u091f \u0906\u0916\u093f\u0930\u0915\u093e\u0930 \u0938\u092e\u092f \u092c\u0926\u0932\u0928\u0947 \u092a\u0930 \u092d\u0940 \u0905\u092a\u0928\u093e \u0938\u092e\u092f \u0930\u0916\u0924\u0947 \u0939\u0948\u0902\u0964",
    "ar": "\u0627\u0644\u062a\u0630\u0643\u064a\u0631\u0627\u062a \u0648\u0627\u0644\u062a\u0642\u0627\u0631\u064a\u0631 \u0627\u0644\u0645\u062a\u0643\u0631\u0631\u0629 \u062a\u062d\u0627\u0641\u0638 \u0623\u062e\u064a\u0631\u064b\u0627 \u0639\u0644\u0649 \u0648\u0642\u062a\u0647\u0627 \u0639\u0646\u062f \u062a\u063a\u064a\u064a\u0631 \u0627\u0644\u062a\u0648\u0642\u064a\u062a \u0627\u0644\u0635\u064a\u0641\u064a.",
    "th": "การเตือนและรายงานแบบซ้ำยังตรงเวลา แม้หลังเครื่องเปลี่ยนเวลาเอง",
    "vi": "Nh\u1eafc l\u1ea1i v\u00e0 b\u00e1o c\u00e1o \u0111\u1ecbnh k\u1ef3 cu\u1ed1i c\u00f9ng c\u0169ng gi\u1eef \u0111\u00fang gi\u1edd khi chuy\u1ec3n gi\u1edd m\u00f9a h\u00e8.",
}
L1 = {
    "en": "Hourly, daily and weekly schedules no longer drift an hour when clocks spring forward or fall back \u2014 9:00 stays 9:00 all year.",
    "zh": "当时钟拨快或拨慢时，按小时、按天、按周重复的任务不再漂移一小时——全年每个 9:00 都是 9:00。",
    "ja": "\u6642\u8a08\u306e\u91dd\u304c\u52d5\u304f\u5b63\u7bc0\u3082\u3001\u6bcf\u6642\u30fb\u6bce\u65e5\u30fb\u6bcf\u9031\u306e\u4e88\u5b9a\u304c 1 \u6642\u9593\u305a\u308c\u306a\u304f\u306a\u308a\u307e\u3057\u305f\u30029:00 \u306f\u4e00\u5e74\u4e2d 9:00 \u306e\u307e\u307e\u3067\u3059\u3002",
    "ko": "\uc2dc\uacc4\ub97c \ub4a4\uc9c0\ub824\ub3c4 \uc2dc\uac04/\ub0a0/\uc8fc\uae30 \uc77c\uc815\uc774 \ud55c \uc2dc\uac04\uc529 \uc5b4\uae68\ub098\uc9c0 \uc54a\uc544, \uc5f0\uc724 \ub0b4\ub0b4 9:00\uc744 \uadf8\ub300\ub85c \uc9c0\ud0a9\ub2c8\ub2e4.",
    "es": "Las agendas por hora, diarias y semanales ya no se desfasan una hora cuando los relojes adelantan o atrasan: las 9:00 siguen siendo las 9:00 todo el a\u00f1o.",
    "fr": "Les rappels horaires, quotidiens et hebdomadaires ne d\u00e9calent plus d'une heure quand les horloges avancent ou reculent : 9h00 reste 9h00 toute l'ann\u00e9e.",
    "de": "Stunden-, Tages- und Wochenpl\u00e4ne driften nicht mehr um eine Stunde, wenn die Uhren vor- oder zur\u00fcckgestellt werden \u2014 9:00 bleibt das ganze Jahr 9:00.",
    "pt": "Agendamentos por hora, di\u00e1rios e semanais n\u00e3o deslocam mais uma hora quando os rel\u00f3gios adiantam ou atrasam \u2014 9:00 continua 9:00 o ano inteiro.",
    "it": "Gli orari fissi (ogni ora, ogni giorno, ogni settimana) non slittano pi\u00f9 di un'ora con il cambio ora legale: le 9:00 restano 9:00 tutto l'anno.",
    "ru": "\u041f\u043e\u0447\u0430\u0441\u043e\u0432\u044b\u0435, \u0435\u0436\u0435\u0434\u043d\u0435\u0432\u043d\u044b\u0435 \u0438 \u0435\u0436\u0435\u043d\u0435\u0434\u0435\u043b\u044c\u043d\u044b\u0435 \u0440\u0430\u0441\u043f\u0438\u0441\u0430\u043d\u0438\u044f \u0431\u043e\u043b\u044c\u0448\u0435 \u043d\u0435 \u0441\u0434\u0432\u0438\u0433\u0430\u044e\u0442\u0441\u044f \u043d\u0430 \u0447\u0430\u0441 \u043f\u0440\u0438 \u043f\u0435\u0440\u0435\u0432\u043e\u0434\u0435 \u0447\u0430\u0441\u043e\u0432: 9:00 \u043e\u0441\u0442\u0430\u0451\u0442\u0441\u044f 9:00 \u0432\u0435\u0441\u044c \u0433\u043e\u0434.",
    "uk": "\u041f\u043e\u0433\u043e\u0434\u0438\u043d\u043d\u0456, \u0449\u043e\u0434\u0435\u043d\u043d\u0456 \u0442\u0430 \u0449\u043e\u0442\u0438\u0436\u043d\u0435\u0432\u0456 \u0440\u043e\u0437\u043a\u043b\u0430\u0434\u0438 \u0431\u0456\u043b\u044c\u0448\u0435 \u043d\u0435 \u0437\u0441\u0443\u0432\u0430\u044e\u0442\u044c\u0441\u044f \u043d\u0430 \u0433\u043e\u0434\u0438\u043d\u0443, \u043a\u043e\u043b\u0438 \u0441\u0442\u0440\u0456\u043b\u043a\u0438 \u043f\u0435\u0440\u0435\u0432\u043e\u0434\u044f\u0442\u044c: 9:00 \u043b\u0438\u0448\u0430\u0454\u0442\u044c\u0441\u044f 9:00 \u0443\u0432\u0435\u0441\u044c \u0440\u0456\u043a.",
    "nl": "Uur-, dag- en weekschema's verschuiven niet meer een uur als de klok voor- of achteruitgaat \u2014 9:00 blijft het hele jaar 9:00.",
    "pl": "Godzinne, codzienne i cotygodniowe harmonogramy nie przesuwaj\u0105 si\u0119 ju\u017c o godzin\u0119, gdy zegary przestawiaj\u0105 si\u0119 do przodu czy do ty\u0142u \u2014 9:00 pozostaje 9:00 przez ca\u0142y rok.",
    "tr": "Saatlik, g\u00fcnl\u00fck ve haftal\u0131k planlar saatler ileri veya geri al\u0131nd\u0131\u011f\u0131nda art\u0131k bir saat kaym\u0131yor \u2014 9:00 y\u0131l boyu 9:00 kal\u0131r.",
    "id": "Jadwal per jam, harian, dan mingguan tidak lagi bergeser satu jam saat jam dimajukan atau dimundurkan \u2014 9:00 tetap 9:00 sepanjang tahun.",
    "hi": "\u0918\u0922\u0940 \u0906\u0917\u0947 \u092f\u093e \u092a\u0940\u091b\u0947 \u0939\u094b\u0928\u0947 \u092a\u0930 \u092d\u0940 \u0918\u0902\u091f\u093e\u0935\u093e\u0930, \u0930\u094b\u091c\u093c\u093e\u0928\u093e \u0914\u0930 \u0938\u093e\u092a\u094d\u0924\u093e\u0939\u093f\u0915 \u0936\u0947\u0921\u094d\u092f\u0942\u0932 \u090f\u0915 \u0918\u0902\u091f\u093e \u0928\u0939\u0940\u0902 \u0916\u093f\u0938\u0915\u0924\u0947 \u2014 \u0938\u093e\u0932 \u092d\u0930 9:00 \u092b\u093f\u0930 9:00 \u0930\u0939\u0924\u093e \u0939\u0948\u0964",
    "ar": "\u0644\u0645 \u062a\u0639\u062f \u0627\u0644\u062c\u062f\u0627\u0648\u0644 \u0627\u0644\u0633\u0627\u0639\u064a\u0629 \u0648\u0627\u0644\u064a\u0648\u0645\u064a\u0629 \u0648\u0627\u0644\u0623\u0633\u0628\u0648\u0639\u064a\u0629 \u062a\u0646\u0632\u0644\u0642 \u0633\u0627\u0639\u0629 \u0639\u0646\u062f \u062a\u0642\u062f\u064a\u0645 \u0627\u0644\u0633\u0627\u0639\u0629 \u0623\u0648 \u062a\u0623\u062e\u064a\u0631\u0647\u0627 \u2014 \u062a\u0638\u0644 9:00 \u0641\u064a \u0645\u0648\u0639\u062f\u0647\u0627 \u0637\u0648\u0627\u0644 \u0627\u0644\u0639\u0627\u0645.",
    "th": "เมื่อเครื่องเปลี่ยนเวลาเอง ตารางรายชั่วโมง รายวัน และรายสัปดาห์ยังตรงเวลาเดิม — 9:00 ยังเป็น 9:00 ทุกวัน",
    "vi": "L\u1ecbch theo gi\u1edd, theo ng\u00e0y v\u00e0 theo tu\u1ea7n kh\u00f4ng c\u00f2n l\u1ec7ch m\u1ed9t gi\u1edd khi \u0111\u1ed3ng h\u1ed3 ch\u1ec9nh t\u1edbi hay lui \u2014 9:00 v\u1eabn l\u00e0 9:00 su\u1ed1t c\u1ea3 n\u0103m.",
}
L2 = {
    "en": "The fix covers reminders, daily digests, weekly reviews, the morning report and standing tasks alike.",
    "zh": "本次修复同时覆盖提醒、每日摘要、每周回顾、晨报和常设任务。",
    "ja": "\u30ea\u30de\u30a4\u30f3\u30c0\u30fc\u3001\u30c7\u30a4\u30ea\u30fc\u30c0\u30a4\u30b8\u30a7\u30b9\u30c8\u3001\u9031\u6b21\u30ec\u30d3\u30e5\u30fc\u3001\u30e2\u30fc\u30cb\u30f3\u30b0\u30ec\u30dd\u30fc\u30c8\u3001\u5b9a\u671f\u30bf\u30b9\u30af\u306e\u3059\u3079\u3066\u306b\u9069\u7528\u3055\u308c\u307e\u3059\u3002",
    "ko": "\uc54c\ub9bc, \ub370\uc77c\ub9ac \ub2e4\uc774\uc81c\uc2a4\ud2b8, \uc8fc\uac04 \ub9ac\ubdf0, \uc544\uce68 \ub9ac\ud3ec\ud2b8, \uc0c1\uc2dc \uc791\uc5c5\uae4c\uc9c0 \ubaa8\ub450 \uc801\uc6a9\ub429\ub2c8\ub2e4.",
    "es": "La correcci\u00f3n cubre recordatorios, res\u00famenes diarios, revisiones semanales, el informe matutino y las tareas permanentes.",
    "fr": "La correction couvre les rappels, les digests quotidiens, les revues hebdomadaires, le rapport du matin et les t\u00e2ches permanentes.",
    "de": "Der Fix gilt f\u00fcr Erinnerungen, t\u00e4gliche Digests, Wochenr\u00fcckblicke, den Morgenbericht und Daueraufgaben gleicherma\u00dfen.",
    "pt": "A corre\u00e7\u00e3o vale para lembretes, resumos di\u00e1rios, revis\u00f5es semanais, o relat\u00f3rio matinal e tarefas fixas.",
    "it": "La correzione riguarda promemoria, digest giornalieri, revisioni settimanali, il report mattutino e le attivit\u00e0 permanenti.",
    "ru": "\u0418\u0441\u043f\u0440\u0430\u0432\u043b\u0435\u043d\u0438\u0435 \u043e\u0445\u0432\u0430\u0442\u044b\u0432\u0430\u0435\u0442 \u043d\u0430\u043f\u043e\u043c\u0438\u043d\u0430\u043d\u0438\u044f, \u0435\u0436\u0435\u0434\u043d\u0435\u0432\u043d\u044b\u0435 \u0434\u0430\u0439\u0434\u0436\u0435\u0441\u0442\u044b, \u0435\u0436\u0435\u043d\u0435\u0434\u0435\u043b\u044c\u043d\u044b\u0435 \u043e\u0431\u0437\u043e\u0440\u044b, \u0443\u0442\u0440\u0435\u043d\u043d\u0438\u0439 \u043e\u0442\u0447\u0451\u0442 \u0438 \u043f\u043e\u0441\u0442\u043e\u044f\u043d\u043d\u044b\u0435 \u0437\u0430\u0434\u0430\u0447\u0438.",
    "uk": "\u0412\u0438\u043f\u0440\u0430\u0432\u043b\u0435\u043d\u043d\u044f \u043e\u0445\u043e\u043f\u043b\u044e\u0454 \u043d\u0430\u0433\u0430\u0434\u0443\u0432\u0430\u043d\u043d\u044f, \u0449\u043e\u0434\u0435\u043d\u043d\u0456 \u0434\u0430\u0439\u0434\u0436\u0435\u0441\u0442\u0438, \u0449\u043e\u0442\u0438\u0436\u043d\u0435\u0432\u0456 \u043e\u0433\u043b\u044f\u0434\u0438, \u0440\u0430\u043d\u043a\u043e\u0432\u0438\u0439 \u0437\u0432\u0456\u0442 \u0456 \u043f\u043e\u0441\u0442\u0456\u0439\u043d\u0456 \u0437\u0430\u0432\u0434\u0430\u043d\u043d\u044f.",
    "nl": "De fix geldt voor herinneringen, dagelijkse digesten, wekelijkse reviews, het ochtendrapport en staande taken.",
    "pl": "Poprawka obejmuje przypomnienia, codzienne przegl\u0105dy, cotygodniowe rewizje, poranny raport i zadania sta\u0142e.",
    "tr": "D\u00fczeltme hat\u0131rlatmalar\u0131, g\u00fcnl\u00f6k \u00f6zetleri, haftal\u0131k de\u011ferlendirmeleri, sabah raporunu ve kal\u0131c\u0131 g\u00f6revleri kaps\u0131yor.",
    "id": "Perbaikan ini mencakup pengingat, ringkasan harian, tinjauan mingguan, laporan pagi, dan tugas rutin.",
    "hi": "\u092f\u0939 \u0938\u0941\u0927\u093e\u0930 \u0930\u093f\u092e\u093e\u0908\u0902\u0921\u0930, \u0926\u0948\u0928\u093f\u0915 \u0921\u093e\u090f\u091c\u093c\u0947\u0938\u094d\u091f, \u0938\u093e\u092a\u094d\u0924\u093e\u0939\u093f\u0915 \u0938\u092e\u0940\u0915\u094d\u0937\u093e, \u0938\u0941\u092c\u0939 \u0915\u0940 \u0930\u093f\u092a\u094b\u0930\u094d\u091f \u0914\u0930 \u0938\u094d\u0925\u093e\u092f\u0940 \u0915\u093e\u0930\u094d\u092f\u094b\u0902 \u092a\u0930 \u0932\u093e\u0917\u0942 \u0939\u0948\u0964",
    "ar": "\u064a\u0634\u0645\u0644 \u0627\u0644\u0625\u0635\u0644\u0627\u062d \u0627\u0644\u062a\u0630\u0643\u064a\u0631\u0627\u062a \u0648\u0627\u0644\u0645\u0644\u062e\u0635\u0627\u062a \u0627\u0644\u064a\u0648\u0645\u064a\u0629 \u0648\u0627\u0644\u0645\u0631\u0627\u062c\u0639\u0627\u062a \u0627\u0644\u0623\u0633\u0628\u0648\u0639\u064a\u0629 \u0648\u0627\u0644\u062a\u0642\u0631\u064a\u0631 \u0627\u0644\u0635\u0628\u0627\u062d\u064a \u0648\u0627\u0644\u0645\u0647\u0627\u0645 \u0627\u0644\u062b\u0627\u0628\u062a\u0629.",
    "th": "แก้ครบทั้งการเตือน สรุปแบบรายวัน สรุปแบบรายสัปดาห์ รายงานตอนเช้า และงานอัตโนมัติ",
    "vi": "B\u1ea3n s\u1eeda \u00e1p d\u1ee5ng cho c\u1ea3 l\u1eddi nh\u1eafc, b\u1ea3n t\u00f3m t\u1eaft h\u1eb1ng ng\u00e0y, \u0111\u00e1nh gi\u00e1 h\u1eb1ng tu\u1ea7n, b\u00e1o c\u00e1o bu\u1ed5i s\u00e1ng v\u00e0 t\u00e1c v\u1ee5 \u0111\u1ecbnh k\u1ef3.",
}
L3 = {
    "en": "Your existing reminders don't need to be recreated: they keep running and hold their time from here on.",
    "zh": "已有的提醒无需重建：它们会继续运行，并从此保持设定时间。",
    "ja": "\u65e2\u5b58\u306e\u30ea\u30de\u30a4\u30f3\u30c0\u30fc\u3092\u4f5c\u308a\u76f4\u3059\u5fc5\u8981\u306f\u3042\u308a\u307e\u305b\u3093\u3002\u305d\u306e\u307e\u307e\u52d5\u304d\u7d9a\u3051\u3001\u4eca\u5f8c\u3082\u8a2d\u5b9a\u6642\u9593\u3092\u4fdd\u3061\u307e\u3059\u3002",
    "ko": "\uae30\uc874 \uc54c\ub9bc\uc744 \ub2e4\uc2dc \ub9cc\ub4e4 \ud544\uc694\uac00 \uc5c6\uc2b5\ub2c8\ub2e4. \uadf8\ub300\ub85c \ub3d9\uc791\ud558\uba70 \uc744\ud6c4\ub85c\ubd80\ud130 \uc2dc\uac04\uc744 \uc9c0\ud0f1\ub2c8\ub2e4.",
    "es": "No hace falta recrear tus recordatorios: siguen funcionando y mantienen su hora de ahora en adelante.",
    "fr": "Inutile de recr\u00e9er vos rappels existants : ils restent actifs et gardent d\u00e9sormais leur heure.",
    "de": "Bestehende Erinnerungen m\u00fcssen nicht neu angelegt werden: Sie laufen weiter und halten ab jetzt ihre Zeit.",
    "pt": "N\u00e3o \u00e9 preciso recriar seus lembretes: eles continuam funcionando e passam a manter o hor\u00e1rio.",
    "it": "Non serve ricreare i promemoria esistenti: continuano a funzionare e d'ora in poi tengono l'orario.",
    "ru": "\u0421\u0443\u0449\u0435\u0441\u0442\u0432\u0443\u044e\u0449\u0438\u0435 \u043d\u0430\u043f\u043e\u043c\u0438\u043d\u0430\u043d\u0438\u044f \u043d\u0435 \u043d\u0443\u0436\u043d\u043e \u043f\u0435\u0440\u0435\u0441\u043e\u0437\u0434\u0430\u0432\u0430\u0442\u044c: \u043e\u043d\u0438 \u043f\u0440\u043e\u0434\u043e\u043b\u0436\u0430\u044e\u0442 \u0440\u0430\u0431\u043e\u0442\u0430\u0442\u044c \u0438 \u043e\u0442\u043d\u044b\u043d\u0435 \u0434\u0435\u0440\u0436\u0430\u0442 \u0441\u0432\u043e\u0451 \u0432\u0440\u0435\u043c\u044f.",
    "uk": "\u041d\u0430\u044f\u0432\u043d\u0456 \u043d\u0430\u0433\u0430\u0434\u0443\u0432\u0430\u043d\u043d\u044f \u043d\u0435 \u0442\u0440\u0435\u0431\u0430 \u0441\u0442\u0432\u043e\u0440\u044e\u0432\u0430\u0442\u0438 \u0437\u0430\u043d\u043e\u0432\u043e: \u0432\u043e\u043d\u0438 \u043f\u0440\u0430\u0446\u044e\u044e\u0442\u044c \u0456 \u0432\u0456\u0434\u0442\u0435\u043f\u0435\u0440 \u0442\u0440\u0438\u043c\u0430\u044e\u0442\u044c \u0441\u0432\u0456\u0439 \u0447\u0430\u0441.",
    "nl": "Bestaande herinneringen hoeven niet opnieuw te worden gemaakt: ze blijven werken en houden vanaf nu hun tijd.",
    "pl": "Istniej\u0105cych przypomnie\u0144 nie trzeba tworzy\u0107 od nowa: dzia\u0142aj\u0105 dalej i odt\u0105d trzymaj\u0105 swoj\u0105 godzin\u0119.",
    "tr": "Mevcut hat\u0131rlatmalar\u0131n\u0131z\u0131 yeniden kurman\u0131za gerek yok; \u00e7al\u0131\u015fmaya devam eder ve bundan sonra saatlerinde kal\u0131rlar.",
    "id": "Pengingat yang sudah ada tidak perlu dibuat ulang: tetap berjalan dan mempertahankan waktunya mulai sekarang.",
    "hi": "\u092e\u094c\u091c\u0942\u0926\u093e \u0930\u093f\u092e\u093e\u0908\u0902\u0921\u0930 \u0926\u094b\u092c\u093e\u0930\u093e \u092c\u0928\u093e\u0928\u0947 \u0915\u0940 \u091c\u093c\u0930\u0942\u0930\u0924 \u0928\u0939\u0940\u0902 \u2014 \u0935\u0947 \u091a\u0932\u0924\u0947 \u0930\u0939\u0947\u0902\u0917\u0947 \u0914\u0930 \u0905\u092c \u0938\u0947 \u0905\u092a\u0928\u093e \u0938\u092e\u092f \u092c\u0928\u093e\u090f \u0930\u0916\u0947\u0902\u0917\u0947\u0964",
    "ar": "\u0644\u0627 \u062d\u0627\u062c\u0629 \u0644\u0625\u0639\u0627\u062f\u0629 \u0625\u0646\u0634\u0627\u0621 \u062a\u0630\u0643\u064a\u0631\u0627\u062a\u0643 \u0627\u0644\u062d\u0627\u0644\u064a\u0629: \u0641\u0647\u064a \u062a\u0638\u0644 \u0639\u0627\u0645\u0644\u0629 \u0648\u062a\u062d\u0627\u0641\u0638 \u0639\u0644\u0649 \u0648\u0642\u062a\u0647\u0627 \u0645\u0646 \u0627\u0644\u0622\u0646 \u0641\u0635\u0627\u0639\u062f\u064b\u0627.",
    "th": "ไม่ต้องสร้างการเตือนเดิมใหม่ ทั้งหมดยังทำงานต่อและตรงเวลาเดิมต่อไป",
    "vi": "Kh\u00f4ng c\u1ea7n t\u1ea1o l\u1ea1i c\u00e1c l\u1eddi nh\u1eafc hi\u1ec7n c\u00f3: ch\u00fang v\u1eabn ch\u1ea1y v\u00e0 gi\u1eef \u0111\u00fang gi\u1edd t\u1eeb nay.",
}
NEW_VERSION_LABEL = "v1.1.8"

doc = json.load(open(CAT))
strings = doc["strings"]
tpl = open(TPL).read()

# ---- dynamic MAX from catalog + template tokens -------------------------
MAX = max(int(m.group(1)) for k in strings for m in [re.match(r"^c(\d+)\.", k)] if m)
blocks = re.findall(r"\{\{(c\d+)\.summary\}\}", tpl)
assert blocks == [f"c{i}" for i in range(MAX + 1)], blocks
print(f"MAX={MAX}, blocks={len(blocks)}")

# ---- pre-state asserts ---------------------------------------------------
labels_old = re.findall(r'<div class="cl-version mono">([^<]+)', tpl)
assert labels_old[0] == "v1.1.7 ", labels_old[0]
assert tpl.count('<span class="cl-badge">') == 1
for i in range(MAX + 1):
    subs = {k[len(f"c{i}."):] for k in strings if k.startswith(f"c{i}.")}
    nli = len(re.findall(r"<li>\{\{c%d\.l\d+\}\}</li>" % i, tpl))
    assert "summary" in subs and "date" in subs
    assert nli == len([s for s in subs if re.fullmatch(r"l\d+", s)]), (i, nli, subs)

# ---- 1) catalog roll (order-preserving) ----------------------------------
def slot_subkeys(n):
    return sorted(k[len(f"c{n}."):] for k in strings if k.startswith(f"c{n}."))

new_strings = dict(strings)
for i in range(MAX, 0, -1):       # c{i} := c{i-1} whole subkey set
    old_subs = set(slot_subkeys(i))
    src_subs = slot_subkeys(i - 1)
    for sub in old_subs - set(src_subs):
        del new_strings[f"c{i}.{sub}"]
    for sub in src_subs:
        new_strings[f"c{i}.{sub}"] = strings[f"c{i-1}.{sub}"]
langs = list(strings["c0.summary"].keys())
assert len(langs) == 19, langs
for m in (NEW_DATE, SUMMARY, L1, L2, L3):
    assert set(m.keys()) == set(langs), set(langs) ^ set(m.keys())
new_strings["c0.date"] = NEW_DATE
new_strings["c0.summary"] = SUMMARY
new_strings["c0.l1"] = L1
new_strings["c0.l2"] = L2
new_strings["c0.l3"] = L3

def new_bullets(n):
    return sorted(k for k in new_strings if re.fullmatch(rf"c{n}\.l\d+", k))
print("bullets:", [len(new_bullets(i)) for i in range(MAX + 1)])

# ---- 2) template relabel --------------------------------------------------
labels_new = [NEW_VERSION_LABEL] + [l.strip() for l in labels_old[:MAX]]
def relabel(m, _i=[0]):
    i = _i[0]; _i[0] += 1
    inner = f'{labels_new[i]} <span class="cl-badge">{{{{c.latest}}}}</span>' if i == 0 else labels_new[i]
    return f'<div class="cl-version mono">{inner}</div>'
tpl2, n = re.subn(r'<div class="cl-version mono">(?:(?!</div>).)*</div>', relabel, tpl, count=MAX + 1)
assert n == MAX + 1, n
assert tpl2.count('<span class="cl-badge">') == 1

# ---- 3) bullet sync per block --------------------------------------------
def rebuild_lists(t):
    out, pos, bi = [], 0, 0
    for m in re.finditer(r'<ul class="cl-list">[\s\S]*?</ul>', t):
        n_bullets = len(new_bullets(bi))
        tokens = "".join(f'\n              <li>{{{{c{bi}.l{j}}}}}</li>' for j in range(1, n_bullets + 1))
        out.append(t[pos:m.start()]); out.append(f'<ul class="cl-list">{tokens}\n            </ul>')
        pos = m.end(); bi += 1
    assert bi == MAX + 1, bi
    out.append(t[pos:])
    return "".join(out)

tpl2 = rebuild_lists(tpl2)

# ---- post-state asserts before writing ------------------------------------
for i in range(MAX + 1):
    nli = len(re.findall(r"<li>\{\{c%d\.l\d+\}\}</li>" % i, tpl2))
    assert nli == len(new_bullets(i)), (i, nli, len(new_bullets(i)))
    assert "{{c%d.date}}" % i in tpl2 and "{{c%d.summary}}" % i in tpl2
labs = re.findall(r'<div class="cl-version mono">([^<]+)', tpl2)
assert labs[0].strip() == NEW_VERSION_LABEL and labs[1].strip() == "v1.1.7", labs[:2]
assert tpl2.count('<span class="cl-badge">') == 1

# EN uniqueness of the new strings vs the whole catalog (build.mjs lint)
en_texts = [v.get("en") for v in new_strings.values() if isinstance(v, dict)]
for t in (SUMMARY["en"], L1["en"], L2["en"], L3["en"]):
    assert en_texts.count(t) == 1, t

doc["strings"] = new_strings
with open(CAT, "w") as f:
    json.dump(doc, f, ensure_ascii=False, indent=1)
    f.write("\n")
with open(TPL, "w") as f:
    f.write(tpl2)
print("ROLLED OK:", MAX + 1, "slots relabeled:", labs[:3], "bullets c0..c3:",
      [len(new_bullets(i)) for i in range(4)])
