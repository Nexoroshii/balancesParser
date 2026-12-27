# -*- coding: utf-8 -*-
"""Справочник сопоставления «имя поставщика в инвойсе» -> «колонка (имя) в балансе».

Ключ — подстрока (в ВЕРХНЕМ регистре), которая встречается в тексте инвойса.
Значение — каноническое имя = заголовок блока в Лист1 «балансы актуальные».

FARM_ALIASES  ищем в папках co/ec/ke (инвойсы ферм).
FREIGHT_ALIASES ищем ТОЛЬКО в t_common (фрахтовые AWB). Их имена (PACIFIC, IFC,
AIRFLO) встречаются и в farm-инвойсах как «карго-агент», поэтому для ферм НЕ
применяются — иначе ложные срабатывания.

Список пополняемый.
"""

FARM_ALIASES = {
    "TESSA": "TESSA( ECUANROS ECUADORIAN NEW\xa0ROSES\xa0S.A. )",
    "TESSACORPORATION": "TESSA( ECUANROS ECUADORIAN NEW\xa0ROSES\xa0S.A. )",
    "PLAZOLETA": "plazoletta",
    "ALANUCA YANEZ": "ALANUCA YANEZ DIANA ( SISA)",
    "SISA GREEN FLOWERS": "ALANUCA YANEZ DIANA ( SISA)",
    "QUALISA": "QUALISSA   Quality Service S.A.",
    "QUALITY SERVICE QUALISA": "QUALISSA   Quality Service S.A.",
    "EL CAMPANARIO DE SANTA ANITA": "Santa Anita(Star roses) el campanario de santa anita/  EC BLOOMS S.A.S",
    "STAROSES": "Santa Anita(Star roses) el campanario de santa anita/  EC BLOOMS S.A.S",
    "EC BLOOMS": "Santa Anita(Star roses) el campanario de santa anita/  EC BLOOMS S.A.S",
    "DALE FLORA": "DALE FLORA(euro)",
    "VALENCIA PUJOTA JAIME": "VALENT ROSES",
    "VALENTROSES": "VALENT ROSES",
    "VALENT ROSAS": "VALENT ROSES",
    "SUBATI": "Subati + Транспорт ",
    "WARIDI": "WARIDI",
    "FLORES MENDEZ": "FLORES  MENDEZ",
    "FLORES-MENDEZ": "FLORES  MENDEZ",
    # гровер SJ FLOWERS SAS; в имени файла стоит покупатель (GLOBAL GREENDECO LTD),
    # поэтому распознаём по GROWER NAME в тексте
    "SJ FLOWERS": "SJ FLOWERS",
    # добавлено по итогам Фазы 1:
    "BELLARO": "Bellaro S.A.",
    "BELLAROSA": "Bellaro S.A.",   # юзер подтвердил 2026-08-05: одна ферма, не отдельный поставщик
    "BELEN'S COMPANY": "Belen's Company",
    "BELENCOMPANIAROSES": "Belen's Company",
    "CAIZALUISA": "CAIZALUISA (ANTHONELA FARMS)",
    "ANTHONELA FARMS": "CAIZALUISA (ANTHONELA FARMS)",
    "LUCY ROSES": "Lucy Roses Cia. Ltda.",
    "ROSAL S FLOWERS": "ROSALES FLOWERS",   # колонка в балансе переименована (было «ROSAL S FLOWERS»)
    "ROSALES GAONA": "ROSALES FLOWERS",   # юзер подтвердил 2026-08-05: Gaona = владелец/производитель Rosal S Flowers, одна ферма
    "MERAKI": "MERAKI   (EMERSON Michael Arequipa)",
    "AREQUIPA AIMACANA EMERSON": "MERAKI   (EMERSON Michael Arequipa)",
    "MERAKIFARMS": "MERAKI   (EMERSON Michael Arequipa)",
    "SHALIMAR": "SHALIMAR",
    "BLISS FLORA": "BLISS FLORA",
    "YARINA": "YARINA  FLOWERS ",
    "INFOYARINA": "YARINA  FLOWERS ",
    "POZO DIAZ RICHART": "YARINA  FLOWERS ",   # юзер подтвердил 2026-08-05: владелец/производитель Yarina Flowers, одна ферма
    "P.J. DAVE FLORA": "PJ DAVE FLORA(euro)",
    "PJ DAVE FLORA": "PJ DAVE FLORA(euro)",
    "PJDAVEFLORA": "PJ DAVE FLORA(euro)",
    # FAUSTO BAYARDO VALENCIA POZO (fausto_valencia2811@hotmail.com, RUC 1713225868001)
    # — это ферма DOMENICA FLOWERS, НЕ VALENT. VALENT — другой человек (VALENCIA PUJOTA
    # JAIME / valentroses.com). Инвойсы «Invoice_GLOBAL GREEN DECO_*» с «Roses grown by:
    # FAUSTO BAYARDO VALENCIA POZO» пишем в колонку DOMENICA FLOWERS.
    "VALENCIA POZO": "DOMENICA FLOWERS",
    "FAUSTO BAYARDO VALENCIA": "DOMENICA FLOWERS",
    "DOMENICA FLOWERS": "DOMENICA FLOWERS",
    "DOMENICAFLOWERS": "DOMENICA FLOWERS",
    "1792059232001": "NOVELFARM (FLORSANI S.A., ) Pyganflor",   # NOVELFARM, ключ по RUC (имени в тексте нет)
    "NOVELFARM": "NOVELFARM (FLORSANI S.A., ) Pyganflor",
    "FLORSANI": "NOVELFARM (FLORSANI S.A., ) Pyganflor",
    # BLESS FLOWER — колонки в балансе ещё нет, создаётся в конце (см. NEW_COLUMNS)
    "BLESS FLOWER": "BLESS FLOWER",
    "BESSFLOWER": "BLESS FLOWER",
    # LANCHIMBA TUTILLO — два разных человека, разные колонки (юзер 2026-11-12):
    #   Manuel Clemente,  RUC 1717637084001 → BLESS FLOWER (000062927-RM GLOBAL FLOWERS-GLOBAL-F.pdf)
    #   German Alexander, RUC 1723978316001 → GEMA         (000003552-GLOBAL GREEN DECO LTD-GLOBAL-F.pdf)
    # Общего ключа «LANCHIMBA TUTILLO» НЕТ намеренно: без ФИО/RUC/email — в ручную очередь.
    # ФИО в инвойсах разорвано по строкам, поэтому ключи по email (длиннее → приоритетнее).
    "LANCHIMBA TUTILLO MANUEL CLEMENTE": "BLESS FLOWER",
    "LANCHIMBA TUTILLO GERMAN ALEXANDER": "GEMA",
    "ALEXLANCHIMBA@YAHOO.ES": "GEMA",
    "1723978316001": "GEMA",
    # 10.15: в инвойсе Bless ФИО разорвано по строкам («MANUEL CLEMENTE» отдельно от
    # «LANCHIMBA TUTILLO»), полный ключ не находится. Email (RUC 1717637084001) длиннее
    # общего ключа и потому побеждает.
    "BLESSFLOWER18@GMAIL.COM": "BLESS FLOWER",
    # 10.29: тот же RUC 1717637084001, но email в инвойсе нет («Lanchimba Tutillo Manuel» /
    # «Clemente» на разных строках, 000062735-RM). Сам RUC короче общего ключа и проиграл бы.
    "LANCHIMBA TUTILLO MANUEL": "BLESS FLOWER",
    "1717637084001": "BLESS FLOWER",   # RUC Bless (общего ключа больше нет — RUC не проигрывает)
    # 12.24: счёт за перелёт продублирован в ke — это фрахт, а не товар (ключ длиннее «FLORALCHAIN»)
    "FLORAL CHAIN CARGO": "FLORALCHAIN",
    "FLORALCHAIN": "GREENDEAL",   # инвойсы Floralchain («Реализация товаров и услуг») пишем в колонку GREENDEAL
    "BUDS AND BLOOMS": "BUDS BLOOMS",
    "BUDSANDBLOOMS": "BUDS BLOOMS",     # из email/сайта, устойчиво к OCR-склейке
    "BUDS&BLOOM": "BUDS BLOOMS",
    "BUDS BLOOM": "BUDS BLOOMS",
    "NL813909867B01": "AIRFLO",         # NL-форвардер (INVOICE 536647 и др.) — по VAT, в колонку AIRFLO
    # новые фермы (07.20/07.21), колонки уже добавлены юзером в баланс 2507
    "SAN JORGE": "SAN JORGE ROSES",     # SAN JORGE ROSES AND FEELINGS SCC
    "FLORISSIMA": "FLORISSIMA",         # FLORISSIMA AND FRUIT EXPORT SA - ECUADOR
    # колонки уже есть в балансе 2507, алиасов не хватало (07.28-07.29)
    "LIFEFLOWERS": "LIFE Flowers(LIFEFLOWERS CIA. LTDA)",
    "LIFE FLOWERS": "LIFE Flowers(LIFEFLOWERS CIA. LTDA)",
    "RUMI FLOWERS": "RUMI FLOWERS",
    # новые фермы (07.28), колонок в балансе ещё нет — создаются в конце (см. NEW_COLUMNS)
    "PINANGO CUASCOTA": "PINANGO CUASCOTA ALEXANDRA PATRICIA",
    "BOSQUEFLOWERS": "BOSQUEFLOWERS SA",
    # новая ферма, колонка уже создана юзером в балансе (08.06)
    "NIVALIA FLOWERS": "NIVALIA FLOWERS",
    # найдены по отчёту ручной проверки 08.13; колонки в балансе уже есть, алиасов не хватало
    "TIKAN": "TIKAN CIA",                 # TIKAN CIA.LTDA. (INVOICE GLOBAL FLOWERS 15463.PDF)
    "ROSETO": "Roseto",                   # ROSETO LTD (AR Invoice_*.pdf, Kenya)
    "KAREN": "KAREN",                     # karenroses.com (Global_Greendeco_ltd_Invoice_*.pdf)
    # найдены по отчёту 08.28; колонки в балансе уже есть, алиасов не хватало
    "HIGH CONNECTION FLOWERS": "HIGH CONNECTION",   # HCF CIA (Invoice#0000042097/98-GLOBAL LURB-.pdf)
    "CREDIBLE BLOOMS": "Credible blooms",           # Credible Blooms Ltd, Kenya (Global Green Deco Invoice_116971)
    "ZEEFLORA": "ZEEFLORA",                         # Zeeflora Limited, Kenya (GLOBAL GREEN DECOR 25.8.2026 m.pdf)
    # найдено по отчёту 09.04; совсем новая ферма, колонки в балансе ещё нет.
    # Имени фермы в тексте инвойса нет (Cayambe/San José de Ayora, Ecuador) — ключ по RUC.
    "1793232432001": "Equinox roses",   # Commercial Invoice #001-001-000000444.pdf
    # найдено по отчёту 09.25; колонка в балансе есть, алиаса не хватало
    "ROSAS DEL CORAZON": "ROSAS DEL CORAZON CIA. LTDA.",   # RUC 1792130034001 (F_GLOBAL-F_2251649.pdf)
    # найдено по отчёту 10.29; совсем новая ферма, колонки в балансе ещё нет
    # 11.12: в балансе колонка заведена вручную как «BLOOMS HILL» (без FLOWERS)
    "BLOOMS HILL FLOWERS": "BLOOMS HILL",   # Blooms Hill Flowers Limited, Kenya, VAT P052433806W (Global Decor inv 27.10.2026.pdf)
    "BLOOMSHILLFLOWERS": "BLOOMS HILL",     # из email, устойчиво к OCR-склейке
    # найдено по отчёту 11.12; совсем новая ферма, колонки в балансе ещё нет (юзер: создать)
    "ALISSROSES": "ALISSROSES",       # ALISSROSES SAS, Ecuador, RUC 1793208810001 (5054569.pdf, GLOBAL-SAMPLE)
    "ALISROSES.COM": "ALISSROSES",    # домен в email/сайте пишется с одной «S»
    "1793208810001": "ALISSROSES",
    # 11.19: новая ферма, колонки в балансе нет — создаётся в конце (NEW_COLUMNS)
    "COLORFULROSES": "COLORFULROSES",        # COLORFULROSES SAS, Ecuador, Vía Tocachi (Invoice_GLOBALGREENDECO_000007020.pdf, GLOBAL SAMPLE)
    "COLORFULROSESEC.COM": "COLORFULROSES",  # домен в email
    "MIRACLEGARDEN": "MIRACLE GARDEN",       # Latacunga, email facturacion@miraclegarden.ec (Factura_13868.pdf, 11.26, GLOBAL-SAMPLE)
    "0591753290001": "MIRACLE GARDEN",       # RUC
    "ROSADEX": "ROSADEX",                    # Hacienda la Compañia (#418480, 11.26, GLOBAL SAMPLE)
    # 12.03: новая ферма (Kenya, Nakuru), колонки нет — создаётся в конце (NEW_COLUMNS)
    "FLORENZA": "FLORENZA",                  # FLORENZA LTD (AR Invoice_11007410_20261201_093955.pdf)
    # 12.17: новые фермы (Ecuador), колонок нет — создаются в конце (NEW_COLUMNS)
    "SACHA ROSE": "SACHA ROSE",              # SACHA ROSE CIA. LTDA., Pifo (FACT EXPORTACION 0006272 ... GLOBAL - F.pdf)
    "CABRERA OBANDO FRANKLIN": "CABRERA OBANDO FRANKLIN JEFFERSON",  # Latacunga, бренд ICEBERG (001002000008793.pdf)
    "0504026444001": "CABRERA OBANDO FRANKLIN JEFFERSON",            # RUC
    "1791265009001": "ROSADEX",              # RUC
}

# Поставщики, которых ещё нет в балансе — их блок создаётся в конце Лист1.
NEW_COLUMNS = {"BLESS FLOWER", "PINANGO CUASCOTA ALEXANDRA PATRICIA", "BOSQUEFLOWERS SA",
               "Equinox roses", "ALISSROSES", "COLORFULROSES",
               "MIRACLE GARDEN", "ROSADEX", "FLORENZA",
               "SACHA ROSE", "CABRERA OBANDO FRANKLIN JEFFERSON"}

FREIGHT_ALIASES = {
    "INTERNATIONAL FLOWER CARGO": "IFC(разбивка колумбия)",
    "INTERNATIONAL FLOWERS CARGO": "IFC(разбивка колумбия)",
    "IFC": "IFC(разбивка колумбия)",
    "PACIFIC AIR CARGO": "PACIFIC (разбивка)",
    "PACIFIC": "PACIFIC (разбивка)",
    "AIRFLO": "AIRFLO",
    # эквадорские AWB OneTeamCargo («CLIENTE IP ...», борт ATLAS AIR) с 10.15 пишем в
    # отдельную колонку ONETEAM (раньше относили к PACIFIC). «ATLAS AIR» — это перевозчик,
    # а не агент, по нему поставщика не определяем.
    "ONETEAMCARGO": "ONETEAM",
    # счета за перелёт «Floral Chain Cargo» (PURE AIRFREIGHT, INVOICE TOTAL) из t_common —
    # в свою колонку FLORALCHAIN; «Реализация товаров» той же компании идёт в GREENDEAL
    # через FARM_ALIASES (решение юзера 2026-11-26). AWB «FCL HAWB/MAWB» пропускаются в extract().
    "FLORALCHAIN": "FLORALCHAIN",
}

# Правила по имени файла (приоритетнее поиска по тексту).
# (regex по basename в верхнем регистре) -> каноническое имя поставщика.
FILENAME_RULES = [
    (r"^INV-\d+", "IMPEX(NOVPEC)"),   # инвойсы IMPEX
]

# Файлы, которые НЕ являются инвойсами (манифесты/развесовки/сводники) — пропускаем.
SKIP_FILE_PATTERNS = [
    r"^REPORTE",
    r"^MANIFEST",
    r"\d+\s*BXS",           # развесовки «... 182 BXS / 211bxs / 223 bxs»
    r"^KE\d+\.XLSX$",       # KE0702.xlsx — сводный рабочий файл
    r"GRD-GGD.*\.XLSX$",    # манифест боксов AIRFLO (.xlsx, без сумм)
    r"^GLOBAL-(F|FFG|IA),", # сводник-манифест «GLOBAL-FFG, GLOBAL-IA <дата>.xlsx» / «GLOBAL-F, GLOBAL-FFG 11.11.xlsx»
    r"^GLOBAL-(F|FFG|IA)\s+\d{2}\.\d{2}\.XLSX$",  # тот же манифест (без запятой): «GLOBAL-F 11.08.xlsx» — BOX FOB=0, суммы нет
    r"^[\w-]+(,\s*[\w-]+)+\s+\d{2}\.\d{2}\.XLSX$",  # любой сводник «<клиент>, <клиент>, ... ДД.ММ.xlsx» — всегда без цен
                                                     # («GGD, GGD-KA4ANV, GGD-LURB, GLOBAL-IA 01.12.xlsx», 12.03)
    r"^CARGOWISE EXPORT",   # манифест веса CargoWise (Shipper/Consignee/Weight, без сумм)
    r"^DIMENSIONMARCACION", # «DimensionMarcacionPallet-OTC-<AWB>.xlsx» (11.19) — REPORTE DIMENSIONES OneTeam:
                            # габариты/вес по фермам, сумм нет (вес уходил в «сумму»)
    r"^INSTRUCTIONS",       # манифест боксов по AWB («INSTRUCTIONS ... GGD ... BOXES on AWB ...»)
    r"^FITO\b",             # фитосанитарный сертификат («FITO ADICIONAL ... AWB ...», 10.15) — сумм нет,
                            # иначе «30.11.2016» из текста решения / «131.50 Pieza» уходят как сумма
    r"^(CO|EC|KE)-FULL-\d+\.XLSX$",  # сводный манифест по плантациям на всю поставку (co/ec/ke-full-ДДММ.xlsx) —
                                     # дублирует уже учтённые инвойсы построчно (вес фуля/цена закупки), без реального
                                     # «TOTAL» задваивает поставщика (найдено 2026-09-03: plazoletta 46.67 + 497.60)
]
