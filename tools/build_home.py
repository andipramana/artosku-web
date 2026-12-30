"""Builds index.html (ID) and en/index.html (EN) of the landing page from one template.

  python tools/build_home.py

Texts live in the T dictionaries below; markup in TEMPLATE. css/home.css and js/home.js are shared.
No em-dash anywhere on the page (house rule for the landing page).
"""
import argparse
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ID = dict(
    lang='id', prefix='', other_href='en/', other_label='English', other_lang='en', home='./',
    title='Artosku | Catat keuangan, offline atau online',
    desc='Catat pengeluaran dengan mengetik, bicara, atau foto struk. Simpan di HP saja atau online. Ada Minyam yang menemani. Gratis di Google Play.',
    og_title='Artosku: catat keuangan semudah bercerita',
    og_desc='Simpan catatan di HP saja atau online. Catat dengan AI semudah bercerita, ditemani Minyam.',
    skip='Langsung ke konten',
    nav_how='Cara mencatat', nav_data='Datamu', nav_features='Fitur', nav_minyam='Minyam', nav_plans='Paket', nav_faq='FAQ',
    nav_dl='Unduh',
    h1='Mencatat semudah <span class="nw">bercerita</span>.',
    hero_sub='Ketik, bicara, atau foto struk. AI menyiapkan catatannya, kamu yang memutuskan.',
    cta_how='Lihat cara kerjanya',
    play_alt='Dapatkan di Google Play',
    hero_stage_label='Minyam, maskot Artosku. Ketuk untuk menyapa.',
    bubble_start='Hai, Minyam di sini. Ketuk Minyam ya.',
    try_sub='Satu kalimat cerita bisa berisi banyak transaksi sekaligus.',
    try_label='Ceritakan keuanganmu',
    try_ph='gaji masuk 5jt ke rekening BCA, transfer 1jt dari BCA ke pocket dana darurat, makan siang 25rb pakai GoPay, parkir 2rb cash',
    try_h='Satu kalimat, banyak catatan', nav_try='Satu kalimat', try_note='Contoh. Di aplikasi, AI membaca kalimatmu sendiri.',
    try_replay='Ulangi', try_reading='AI membaca', try_voice='Diucapkan atau diketik',
    try_btn='Catat',
    try_r_title='Hasilnya', try_r_amount='Nominal', try_r_cat='Kategori', try_r_wallet='Wallet', try_r_type='Jenis', try_r_date='Tanggal',
    try_empty='Hasilnya muncul di sini.',
    how_h='Cara mencatat',
    how_sub='Pilih yang paling cepat untukmu hari ini.',
    tab_type='Ketik', tab_voice='Suara', tab_photo='Foto struk', tab_bank='Mutasi bank', tab_notif='Notifikasi',
    how_type_t='Tulis seperti chat.',
    how_type_p='Satu kalimat bisa berisi beberapa transaksi. AI memecahnya dan mengisi nominal, kategori, dan wallet. Kamu cek, lalu simpan.',
    how_voice_t='Ucapkan, jangan ketik.',
    how_voice_p='Tekan mikrofon dan sebut transaksinya. Cocok saat tangan penuh atau sedang di jalan.',
    how_photo_t='Foto struknya.',
    how_photo_p='Nama toko dan total dibaca dari foto. Fotonya tetap tersimpan di HP-mu sebagai lampiran.',
    how_bank_t='Tangkapan layar mutasi.',
    how_bank_p='Unggah mutasi dari aplikasi bank. Kamu pilih baris mana yang mau dicatat.',
    how_notif_t='Dari notifikasi.',
    how_notif_p='Notifikasi bank dan e-wallet menjadi draf transaksi. Draf menunggu persetujuanmu, tidak disimpan sendiri.',
    ui_voice_hint='Mendengarkan...', ui_voice_said='"bensin lima puluh ribu"',
    ui_receipt_shop='Toko Sejahtera', ui_receipt_total='Total', ui_receipt_items='3 barang',
    ui_bank_pick='Pilih yang dicatat',
    ui_notif_app='GoPay', ui_notif_text='Pembayaran Rp32.000 ke Kedai Kopi berhasil', ui_notif_draft='Draf siap dicek', ui_notif_save='Simpan',
    ui_save='Simpan',
    data_h='Datamu ada di mana?',
    data_sub='Jawaban jujur, tanpa tanda bintang.',
    data_phone_h='Mode offline',
    data_phone_1='Catatan dan foto struk tersimpan di HP-mu saja.',
    data_phone_2='Catat manual dan notifikasi jalan tanpa internet.',
    data_phone_3='Backup ke Google Drive milikmu sendiri, saat kamu mau.',
    data_out_h='Keluar dari HP, hanya kalau kamu pakai',
    data_out_1='AI dan scan mutasi mengirim teks ke penyedia AI, setelah kamu setuju.',
    data_out_2='Wallet bersama disimpan di server supaya bisa dibuka bersama.',
    data_out_3='Mode online menyimpan catatanmu di server kami. Sambungan Claude mengirim yang dibacanya ke Anthropic.',
    data_bottom='Tanpa iklan. Datamu tidak dijual.',
    data_privacy='Baca Kebijakan Privasi',
    feat_h='Yang ada di dalamnya',
    f_wallet_t='Wallet dan wallet bersama', f_wallet_p='Pisahkan uang tunai, bank, dan e-wallet. Undang pasangan atau keluarga ke wallet bersama.',
    f_budget_t='Anggaran', f_budget_p='Batasi tiap kategori dan lihat sisanya sebelum bulan habis.',
    f_bill_t='Tagihan dan pengingat', f_bill_p='Cicilan dan tagihan rutin diingatkan sebelum jatuh tempo.',
    f_report_t='Laporan', f_report_p='Ke mana uangmu pergi, per kategori dan per periode yang kamu pilih.',
    f_asset_t='Aset dan target', f_asset_p='Catat aset, lalu sisihkan uang untuk target tabunganmu.',
    f_biz_t='Mode Bisnis', f_biz_p='Kasir, stok, nota, dan pre-order untuk usahamu, terpisah dari catatan pribadi.',
    f_biz_badge='Paket Max',
    ui_budget_food='Makan', ui_budget_left='sisa Rp420.000',
    min_h='Minyam ikut mencatat',
    min_p='Catat tiap hari, streak-mu naik, dan Minyam bisa dapat item baru. Coba pakaikan sesuatu.',
    min_stage='Minyam yang sedang dipakaikan item',
    min_pick='Pilih item', min_none='Lepas',
    streak_label='Streak', streak_day='hari', streak_btn='Catat hari ini', streak_done='Sudah dicatat hari ini',
    items=[('topi_koboi', 'Topi koboi'), ('kacamata_bulat', 'Kacamata'), ('mahkota_emas', 'Mahkota'), ('topi_koki', 'Topi koki'),
           ('topi_baret', 'Baret'), ('syal_kain', 'Syal'), ('dasi_kupu', 'Dasi kupu'), ('jubah_merah', 'Jubah')],
    plans_h='Paket',
    plans_sub='Mulai gratis. Naik paket kalau butuh jatah AI lebih besar.',
    p_free='Free', p_free_p='Catat manual, notifikasi, laporan, anggaran, wallet, dan backup ke Drive. AI dengan jatah harian.',
    p_pro='Pro', p_pro_p='Jatah AI lebih besar untuk yang rutin mencatat dengan AI.',
    p_max='Max', p_max_p='Jatah AI paling besar, Mode Bisnis (kasir, stok, nota, pre-order), dan sambungan ke Claude.',
    plans_note='Harga tampil di aplikasi lewat Google Play.',
    faq_h='Pertanyaan umum',
    faqs=[
        ('Apakah Artosku gratis?', 'Bisa dipakai gratis. Ada paket Pro dan Max untuk jatah AI yang lebih besar, dan Mode Bisnis ada di paket Max.'),
        ('Apakah bisa tanpa internet?', 'Catat manual, notifikasi, dan melihat laporan jalan tanpa internet. AI, scan mutasi, wallet bersama, dan kurs mata uang butuh internet.'),
        ('Data apa yang dikirim ke luar HP?', 'Di mode offline catatan dan foto struk tetap di HP. Di mode online catatanmu juga disimpan di server kami, tanpa foto struk. Teks yang kamu minta dibaca AI dikirim ke penyedia AI setelah kamu setuju. Wallet bersama disimpan di server. Kalau kamu menyambungkan Claude, yang dibacanya diproses Anthropic. Backup ke Google Drive masuk ke akun Drive-mu sendiri.'),
        ('Apakah ada iklan?', 'Tidak ada iklan, dan datamu tidak dijual.'),
        ('Bagaimana cara memasangnya?', 'Cari Artosku di Google Play, atau pakai tombol unduh di halaman ini.'),
        ('Bisa dipakai di iPhone?', 'Untuk saat ini baru Android.'),
    ],
    dl_h='Mulai dari catatan pertama.',
    dl_p='Pertanyaan atau masukan? Kirim ke',
    biz_h='Mode Bisnis', biz_p='Catatan usaha terpisah dari catatan pribadi, dalam satu aplikasi.',
    biz_shop='Proud Chicken', biz_pay='Cara bayar', biz_total='Total', biz_make='Buat nota', biz_new='Transaksi baru',
    biz_note='Contoh di browser. Di aplikasi, stok ikut berkurang dan nota bisa dikirim.',
    biz_empty='Ketuk produk, pilih cara bayar, lalu buat nota.', biz_cart_empty='Belum ada yang dipilih.',
    biz_thanks='Terima kasih', biz_qr_label='Pindai untuk unduh Artosku', biz_paid='Bayar', biz_date_label='Hari ini',
    biz_pays=['Tunai', 'QRIS', 'Transfer'],
    biz_products=[('Ayam geprek', 18000), ('Es teh', 5000), ('Nasi', 5000), ('Tahu goreng', 3000), ('Sambal ekstra', 2000)],
    bt_kasir='Kasir dan nota', bt_stok='Stok dan bahan', bt_po='Pre-order', bt_piutang='Pembeli dan piutang', bt_laporan='Laba rugi', bt_tutup='Tutup kas',
    bp_kasir_t='Jual, lalu kirim notanya.', bp_kasir_p='Nota dikirim lewat WhatsApp atau jadi PDF, lengkap dengan nama usaha dan cara bayar.',
    bp_stok_t='Stok dan bahan ikut berkurang.', bp_stok_p='Stok turun saat kamu jual. Ada peringatan sebelum stok habis.',
    bp_po_t='Pesanan untuk tanggal tertentu.', bp_po_p='Terima pre-order dengan DP, lihat di kalender apa yang harus dibuat.',
    bp_piutang_t='Siapa yang belum bayar.', bp_piutang_p='Catat pembeli dan pemasok, dan lihat piutang yang masih terbuka.',
    bp_laporan_t='Untung atau rugi, jelas.', bp_laporan_p='Laba rugi dan arus kas usahamu, terpisah dari uang pribadi.',
    bp_tutup_t='Tutup kas tiap hari.', bp_tutup_p='Cocokkan uang di laci dengan catatan penjualan sebelum pulang.',
    bu_wa='WhatsApp', bu_pdf='PDF', bu_low='Stok tipis', bu_stock='Stok', bu_dp='DP', bu_open='Belum lunas', bu_income='Pendapatan', bu_cost='Biaya', bu_profit='Laba',
    bu_open_cash='Kas awal', bu_cash_sales='Penjualan tunai', bu_close_cash='Kas akhir', bu_match='Cocok',
    biz_cta='Coba demo Proud Chicken di aplikasi, gratis tanpa langganan.', biz_all='Lihat semua fitur bisnis', nav_biz='Bisnis',
    all_h='Semua fitur', all_sub='Semua yang ada di aplikasi, per kategori. Ketuk satu untuk membaca caranya.',
    all_btn='Lihat semua fitur ({n})', show_all='Tampilkan semua ({n})', all_count='{n} fitur', search_label='Cari fitur', search_ph='mis. anggaran, struk, backup',
    chip_all='Semua', no_result='Tidak ada fitur yang cocok.', badge_pro='Pro', badge_max='Max',
    foot_guide='Panduan', foot_privacy='Kebijakan Privasi', foot_terms='Syarat dan Ketentuan',
    foot_made='Dibuat oleh Andi Pramana.',
    path_tutorial='tutorial/', path_privacy='privacy.html', path_terms='terms.html', asset='',
)

EN = dict(
    lang='en', prefix='../', other_href='../', other_label='Bahasa Indonesia', other_lang='id', home='./',
    title='Artosku | Track your money, offline or online',
    desc='Log spending by typing, talking, or snapping a receipt. Keep it on your phone or go online. Minyam keeps you company. Free on Google Play.',
    og_title='Artosku: money tracking as easy as telling a story',
    og_desc='Keep your records on your phone or online. Log with AI as easily as telling a story, with Minyam beside you.',
    skip='Skip to content',
    nav_how='How to log', nav_data='Your data', nav_features='Features', nav_minyam='Minyam', nav_plans='Plans', nav_faq='FAQ',
    nav_dl='Get it',
    h1='Logging as easy as telling a story.',
    hero_sub='Type, talk, or snap a receipt. AI prepares the entry, you decide.',
    cta_how='See how it works',
    play_alt='Get it on Google Play',
    hero_stage_label='Minyam, the Artosku mascot. Tap to say hi.',
    bubble_start="Hi, Minyam's here. Tap Minyam.",
    try_sub='One sentence of story can hold many transactions at once.',
    try_label='Tell your money story',
    try_ph='salary 5m into BCA, moved 1m from BCA to emergency fund pocket, lunch 25k with GoPay, parking 2k cash',
    try_h='One sentence, many entries', nav_try='One sentence', try_note='A sample. In the app, AI reads your own sentence.',
    try_replay='Replay', try_reading='AI is reading', try_voice='Spoken or typed',
    try_btn='Log it',
    try_r_title='Result', try_r_amount='Amount', try_r_cat='Category', try_r_wallet='Wallet', try_r_type='Type', try_r_date='Date',
    try_empty='The result shows up here.',
    how_h='Ways to log',
    how_sub='Pick whichever is fastest for you today.',
    tab_type='Type', tab_voice='Voice', tab_photo='Receipt photo', tab_bank='Bank statement', tab_notif='Notifications',
    how_type_t='Write it like a chat.',
    how_type_p='One sentence, or several transactions at once. AI fills in the amount, category, and wallet. You check, then save.',
    how_voice_t='Say it, do not type it.',
    how_voice_p='Tap the microphone and say the transaction. Handy when your hands are full or you are on the go.',
    how_photo_t='Snap the receipt.',
    how_photo_p='The shop and total are read from the photo. The photo stays on your phone as an attachment.',
    how_bank_t='A screenshot of the statement.',
    how_bank_p='Upload a statement from your bank app. You choose which rows to log.',
    how_notif_t='From notifications.',
    how_notif_p='Bank and e-wallet notifications become draft transactions. Drafts wait for your approval, nothing saves by itself.',
    ui_voice_hint='Listening...', ui_voice_said='"fuel fifty thousand"',
    ui_receipt_shop='Toko Sejahtera', ui_receipt_total='Total', ui_receipt_items='3 items',
    ui_bank_pick='Choose what to log',
    ui_notif_app='GoPay', ui_notif_text='Payment of Rp32,000 to Kedai Kopi succeeded', ui_notif_draft='Draft ready to check', ui_notif_save='Save',
    ui_save='Save',
    data_h='Where is your data?',
    data_sub='An honest answer, no asterisks.',
    data_phone_h='Offline mode',
    data_phone_1='Records and receipt photos are stored on your phone only.',
    data_phone_2='Manual logging and notifications work without internet.',
    data_phone_3='Backup to your own Google Drive, whenever you want.',
    data_out_h='Leaves the phone, only if you use it',
    data_out_1='AI and statement scan send text to an AI provider, after you agree.',
    data_out_2='Shared wallets live on a server so you can open them together.',
    data_out_3='Online mode keeps your records on our server. A Claude connection sends what it reads to Anthropic.',
    data_bottom='No ads. Your data is not sold.',
    data_privacy='Read the Privacy Policy',
    feat_h='What is inside',
    f_wallet_t='Wallets and shared wallets', f_wallet_p='Keep cash, bank, and e-wallets apart. Invite a partner or family to a shared wallet.',
    f_budget_t='Budgets', f_budget_p='Cap each category and see what is left before the month ends.',
    f_bill_t='Bills and reminders', f_bill_p='Installments and recurring bills are reminded before they are due.',
    f_report_t='Reports', f_report_p='Where your money goes, by category and by the period you choose.',
    f_asset_t='Assets and goals', f_asset_p='Record assets, then set money aside for your savings goals.',
    f_biz_t='Business Mode', f_biz_p='Cashier, stock, receipts, and pre-orders for your business, kept apart from personal records.',
    f_biz_badge='Max plan',
    ui_budget_food='Food', ui_budget_left='Rp420,000 left',
    min_h='Minyam logs along',
    min_p='Log every day, your streak grows, and Minyam can get new items. Try dressing it up.',
    min_stage='Minyam wearing an item',
    min_pick='Pick an item', min_none='Take off',
    streak_label='Streak', streak_day='days', streak_btn='Log today', streak_done='Logged today',
    items=[('topi_koboi', 'Cowboy hat'), ('kacamata_bulat', 'Glasses'), ('mahkota_emas', 'Crown'), ('topi_koki', 'Chef hat'),
           ('topi_baret', 'Beret'), ('syal_kain', 'Scarf'), ('dasi_kupu', 'Bow tie'), ('jubah_merah', 'Cape')],
    plans_h='Plans',
    plans_sub='Start free. Move up when you need a bigger AI allowance.',
    p_free='Free', p_free_p='Manual logging, notifications, reports, budgets, wallets, and Drive backup. AI with a daily allowance.',
    p_pro='Pro', p_pro_p='A bigger AI allowance for those who log with AI regularly.',
    p_max='Max', p_max_p='The biggest AI allowance, Business Mode (cashier, stock, receipts, pre-orders), and the Claude connection.',
    plans_note='Prices show in the app through Google Play.',
    faq_h='Common questions',
    faqs=[
        ('Is Artosku free?', 'You can use it for free. Pro and Max plans give a bigger AI allowance, and Business Mode is in Max.'),
        ('Does it work without internet?', 'Manual logging, notifications, and reports work offline. AI, statement scan, shared wallets, and currency rates need internet.'),
        ('What leaves my phone?', 'In offline mode records and receipt photos stay on the phone. In online mode your records are also kept on our server, without receipt photos. Text you ask AI to read goes to an AI provider after you agree. Shared wallets are stored on a server. If you connect Claude, what it reads is processed by Anthropic. A Google Drive backup goes into your own Drive account.'),
        ('Are there ads?', 'No ads, and your data is not sold.'),
        ('How do I install it?', 'Search for Artosku on Google Play, or use the download button on this page.'),
        ('Is there an iPhone version?', 'Android only for now.'),
    ],
    dl_h='Start with your first entry.',
    dl_p='Questions or feedback? Write to',
    biz_h='Business Mode', biz_p='Your business records, kept apart from your personal ones, in one app.',
    biz_shop='Proud Chicken', biz_pay='Payment', biz_total='Total', biz_make='Make receipt', biz_new='New sale',
    biz_note='A sample in your browser. In the app, stock goes down too and the receipt can be sent.',
    biz_empty='Tap a product, pick a payment, then make the receipt.', biz_cart_empty='Nothing picked yet.',
    biz_thanks='Thank you', biz_qr_label='Scan to get Artosku', biz_paid='Paid by', biz_date_label='Today',
    biz_pays=['Cash', 'QRIS', 'Transfer'],
    biz_products=[('Smashed chicken', 18000), ('Iced tea', 5000), ('Rice', 5000), ('Fried tofu', 3000), ('Extra sambal', 2000)],
    bt_kasir='Cashier and receipts', bt_stok='Stock and supplies', bt_po='Pre-orders', bt_piutang='Customers and debts', bt_laporan='Profit and loss', bt_tutup='Close the till',
    bp_kasir_t='Sell, then send the receipt.', bp_kasir_p='Receipts go out over WhatsApp or become a PDF, with your business name and payment method.',
    bp_stok_t='Stock and supplies go down too.', bp_stok_p='Stock drops as you sell. You get a warning before it runs out.',
    bp_po_t='Orders for a set date.', bp_po_p='Take pre-orders with a deposit, and see on the calendar what to make.',
    bp_piutang_t='Who has not paid yet.', bp_piutang_p='Keep customers and suppliers, and see the debts still open.',
    bp_laporan_t='Profit or loss, clearly.', bp_laporan_p='Profit and loss and cash flow for your business, apart from personal money.',
    bp_tutup_t='Close the till every day.', bp_tutup_p='Match the cash in the drawer with the sales record before you go home.',
    bu_wa='WhatsApp', bu_pdf='PDF', bu_low='Low stock', bu_stock='Stock', bu_dp='Deposit', bu_open='Unpaid', bu_income='Revenue', bu_cost='Costs', bu_profit='Profit',
    bu_open_cash='Opening cash', bu_cash_sales='Cash sales', bu_close_cash='Closing cash', bu_match='Matches',
    biz_cta='Try the Proud Chicken demo in the app, free with no subscription.', biz_all='See all business features', nav_biz='Business',
    all_h='All features', all_sub='Everything in the app, by category. Tap one to read how it works.',
    all_btn='See all features ({n})', show_all='Show all ({n})', all_count='{n} features', search_label='Search features', search_ph='e.g. budget, receipt, backup',
    chip_all='All', no_result='No feature matches.', badge_pro='Pro', badge_max='Max',
    foot_guide='Guide', foot_privacy='Privacy Policy', foot_terms='Terms of Service',
    foot_made='Made by Andi Pramana.',
    path_tutorial='tutorial/', path_privacy='privacy.html', path_terms='terms.html', asset='../',
)

TEMPLATE = r'''<!doctype html>
<html lang="{{lang}}" data-theme="light">
<head>
<meta charset="UTF-8" />
<script>(function(){var t="light";try{var s=localStorage.getItem("artosku-theme");if(s==="dark"||s==="light")t=s}catch(e){}document.documentElement.setAttribute("data-theme",t);if(t==="dark"){document.addEventListener("DOMContentLoaded",function(){var m=document.querySelector('meta[name="theme-color"]');if(m)m.setAttribute("content","#131B11")})}})();</script>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
<title>{{title}}</title>
<meta name="description" content="{{desc}}" />
<meta name="theme-color" content="#F6FAF3" />
<meta property="og:type" content="website" />
<meta property="og:title" content="{{og_title}}" />
<meta property="og:description" content="{{og_desc}}" />
<meta property="og:image" content="https://artosku.my.id/assets/og-cover.png" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="{{og_title}}" />
<meta name="twitter:description" content="{{og_desc}}" />
<meta name="twitter:image" content="https://artosku.my.id/assets/og-cover.png" />
<link rel="icon" href="{{asset}}assets/artosku-app-icon.svg" type="image/svg+xml" />
<link rel="apple-touch-icon" href="{{asset}}assets/artosku-app-icon.png" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet" />
<link rel="stylesheet" href="https://unpkg.com/@phosphor-icons/web@2.1.1/src/regular/style.css" />
<link rel="stylesheet" href="{{asset}}css/home.css" />
<link rel="preload" as="image" href="{{asset}}assets/minyam/idle.webp" type="image/webp" />
<script type="application/ld+json">{"@context":"https://schema.org","@type":"MobileApplication","name":"Artosku","operatingSystem":"ANDROID","applicationCategory":"FinanceApplication","offers":{"@type":"Offer","price":"0","priceCurrency":"IDR"}}</script>
<link rel="alternate" hreflang="id" href="https://artosku.my.id/" />
<link rel="alternate" hreflang="en" href="https://artosku.my.id/en/" />
<link rel="alternate" hreflang="x-default" href="https://artosku.my.id/" />
</head>
<body data-lang="{{lang}}" data-asset="{{asset}}" data-biz='{{biz_json}}'>
<a class="skip" href="#main">{{skip}}</a>

<header class="nav">
  <div class="wrap nav__in">
    <a class="nav__brand" href="#top" aria-label="Artosku"><img class="logo--light" src="{{asset}}assets/logo-primer.svg" alt="Artosku" width="110" height="30" /><img class="logo--dark" src="{{asset}}assets/logo-primer-inverted.svg" alt="" width="110" height="30" aria-hidden="true" /></a>
    <nav class="nav__links" aria-label="Menu">
      <a href="#claude">{{nav_claude}}</a><a href="#coba">{{nav_try}}</a><a href="#cara">{{nav_how}}</a><a href="#data">{{nav_data}}</a><a href="#online">{{nav_online}}</a><a href="#fitur">{{nav_features}}</a><a href="#bisnis">{{nav_biz}}</a><a href="#minyam">{{nav_minyam}}</a><a href="#paket">{{nav_plans}}</a><a href="#faq">{{nav_faq}}</a>
    </nav>
    <div class="nav__end">
      <a class="nav__lang" href="{{other_href}}" hreflang="{{other_lang}}" lang="{{other_lang}}">{{other_label}}</a>
      <button class="theme-toggle" id="themeToggle" type="button" aria-label="Theme" aria-pressed="false"><i class="ph ph-moon" aria-hidden="true"></i><i class="ph ph-sun" aria-hidden="true"></i></button>
      <a class="btn btn--small" href="#unduh">{{nav_dl}}</a>
    </div>
  </div>
</header>

<main id="main">

<section class="claude" id="claude">
  <div class="wrap claude__in">
    <div class="claude__copy">
      <span class="badge">{{cl_badge}}</span>
      <h1>{{cl_h}}</h1>
      <p class="hero__sub">{{cl_p}}</p>
      <p class="claude__chipslabel" id="clChips">{{cl_chips}}</p>
      <div class="gchips" role="group" aria-labelledby="clChips">{{cl_chip_buttons}}</div>
    </div>
    <div class="claude__card">
      <div class="mock__f"><small>{{cl_server}}</small><div><code>{{cl_server_value}}</code><button type="button" class="copy" data-copy="{{cl_server_value}}" data-done="{{cl_copied}}">{{cl_copy}}</button></div></div>
      <div class="mock__f"><small>{{cl_client}}</small><div><code>{{cl_client_value}}</code><button type="button" class="copy" data-copy="{{cl_client_value}}" data-done="{{cl_copied}}">{{cl_copy}}</button></div></div>
    </div>
  </div>
</section>
{{cl_modals}}

<section class="hero" id="top">
  <div class="wrap hero__in">
    <div class="hero__copy">
      <h2 class="hero__title">{{h1}}</h2>
      <p class="hero__sub">{{hero_sub}}</p>
      <div class="hero__cta">
        <a class="play" href="https://play.google.com/store/apps/details?id=com.artosku" target="_blank" rel="noopener"><img src="{{asset}}assets/google-play-badge.svg" alt="{{play_alt}}" width="160" height="48" /></a>
        <a class="btn btn--ghost" href="#coba">{{cta_how}}</a>
      </div>
    </div>
    <div class="hero__stage">
      <div class="bubble" id="heroBubble" aria-live="polite">{{bubble_start}}</div>
      <button class="mascot mascot--hero" id="heroMascot" type="button" data-minyam-tap aria-label="{{hero_stage_label}}">
        <img id="heroMascotImg" src="{{asset}}assets/minyam/idle.webp" alt="" width="400" height="400" fetchpriority="high" />
      </button>
      <button class="sound-toggle" type="button" data-minyam-mute aria-pressed="false" aria-label="Sound"><i class="ph ph-speaker-high" aria-hidden="true"></i><i class="ph ph-speaker-slash" aria-hidden="true"></i></button>
    </div>
  </div>
</section>

<section class="sec sec--tint" id="coba">
  <div class="wrap">
    <h2>{{try_h}}</h2>
    <p class="lead">{{try_sub}}</p>
    <div class="try">
      <div class="try__in">
        <div class="try__form">
          <p class="try__label" id="tryLabel">{{try_label}}</p>
          <div class="try__box">
            <div class="try__mic" id="tryMic" aria-hidden="true"><i class="ph ph-microphone"></i><span class="wave"><b></b><b></b><b></b><b></b></span></div>
            <textarea id="tryInput" rows="4" readonly tabindex="-1" aria-labelledby="tryLabel" placeholder="{{try_ph}}"></textarea>
          </div>
          <div class="try__btns">
            <button class="btn btn--ghost" id="tryReplay" type="button"><i class="ph ph-arrow-counter-clockwise" aria-hidden="true"></i>{{try_replay}}</button>
          </div>
        </div>
        <div class="chips" id="tryChips" role="group" aria-label="{{try_h}}"></div>
        <p class="note"><i class="ph ph-info" aria-hidden="true"></i> {{try_note}}</p>
      </div>
      <div class="try__out">
        <div class="try__mascot"><img id="tryMascotImg" src="{{asset}}assets/minyam/idle.webp" alt="" width="400" height="400" loading="lazy" /></div>
        <div class="txs" aria-live="polite">
          <p class="tx__empty" id="tryEmpty">{{try_empty}}</p>
          <p class="reading" id="tryReading" hidden>{{try_reading}}<span class="dots"><b></b><b></b><b></b></span></p>
          <ul class="txlist" id="txList"></ul>
          <p class="txsum" id="txSum" hidden></p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="sec" id="cara">
  <div class="wrap">
    <h2>{{how_h}}</h2>
    <p class="lead">{{how_sub}}</p>
    <div class="how">
      <div class="tabs" role="tablist" aria-label="{{how_h}}">
        <button role="tab" id="tab-type" aria-controls="pan-type" aria-selected="true"><i class="ph ph-keyboard" aria-hidden="true"></i>{{tab_type}}</button>
        <button role="tab" id="tab-voice" aria-controls="pan-voice" aria-selected="false" tabindex="-1"><i class="ph ph-microphone" aria-hidden="true"></i>{{tab_voice}}</button>
        <button role="tab" id="tab-photo" aria-controls="pan-photo" aria-selected="false" tabindex="-1"><i class="ph ph-receipt" aria-hidden="true"></i>{{tab_photo}}</button>
        <button role="tab" id="tab-bank" aria-controls="pan-bank" aria-selected="false" tabindex="-1"><i class="ph ph-bank" aria-hidden="true"></i>{{tab_bank}}</button>
        <button role="tab" id="tab-notif" aria-controls="pan-notif" aria-selected="false" tabindex="-1"><i class="ph ph-bell-ringing" aria-hidden="true"></i>{{tab_notif}}</button>
      </div>
      <div class="how__panels">
        <div role="tabpanel" id="pan-type" aria-labelledby="tab-type" class="pan">
          <div class="pan__copy"><h3>{{how_type_t}}</h3><p>{{how_type_p}}</p></div>
          <div class="phone">
            <div class="ui-input"><span>{{how_type_ex}}</span><i class="ph ph-paper-plane-tilt" aria-hidden="true"></i></div>
            <ul class="ui-rows">
              <li><i class="ph ph-arrow-down-left" aria-hidden="true"></i><span>{{trcat_salary}}</span><b class="in">+Rp5.000.000</b></li>
              <li><i class="ph ph-arrows-left-right" aria-hidden="true"></i><span>BCA &rarr; {{trcat_pocket}}</span><b>Rp1.000.000</b></li>
              <li><i class="ph ph-arrow-up-right" aria-hidden="true"></i><span>{{trcat_food}} &middot; GoPay</span><b>-Rp25.000</b></li>
            </ul>
            <button class="btn btn--small" type="button" tabindex="-1">{{ui_save}}</button>
          </div>
        </div>
        <div role="tabpanel" id="pan-voice" aria-labelledby="tab-voice" class="pan" hidden>
          <div class="pan__copy"><h3>{{how_voice_t}}</h3><p>{{how_voice_p}}</p></div>
          <div class="phone">
            <div class="ui-mic"><i class="ph ph-microphone" aria-hidden="true"></i></div>
            <p class="ui-say">{{ui_voice_hint}}</p>
            <p class="ui-quote">{{ui_voice_said}}</p>
            <div class="ui-tx"><b>Rp50.000</b><span>{{trcat_transport}} &middot; {{trwallet_cash}}</span><button class="btn btn--small" type="button" tabindex="-1">{{ui_save}}</button></div>
          </div>
        </div>
        <div role="tabpanel" id="pan-photo" aria-labelledby="tab-photo" class="pan" hidden>
          <div class="pan__copy"><h3>{{how_photo_t}}</h3><p>{{how_photo_p}}</p></div>
          <div class="phone">
            <div class="ui-receipt"><b>{{ui_receipt_shop}}</b><i></i><i></i><i></i><i class="short"></i><div><span>{{ui_receipt_total}}</span><b>Rp84.500</b></div></div>
            <div class="ui-tx"><b>Rp84.500</b><span>{{ui_receipt_shop}} &middot; {{ui_receipt_items}}</span><button class="btn btn--small" type="button" tabindex="-1">{{ui_save}}</button></div>
          </div>
        </div>
        <div role="tabpanel" id="pan-bank" aria-labelledby="tab-bank" class="pan" hidden>
          <div class="pan__copy"><h3>{{how_bank_t}}</h3><p>{{how_bank_p}}</p></div>
          <div class="phone">
            <p class="ui-say">{{ui_bank_pick}}</p>
            <ul class="ui-rows">
              <li><i class="ph ph-check-square" aria-hidden="true"></i><span>Kedai Kopi</span><b>-Rp32.000</b></li>
              <li><i class="ph ph-check-square" aria-hidden="true"></i><span>Minimarket</span><b>-Rp18.500</b></li>
              <li class="off"><i class="ph ph-square" aria-hidden="true"></i><span>Top up</span><b>-Rp100.000</b></li>
              <li><i class="ph ph-check-square" aria-hidden="true"></i><span>Gaji</span><b class="in">+Rp6.500.000</b></li>
            </ul>
          </div>
        </div>
        <div role="tabpanel" id="pan-notif" aria-labelledby="tab-notif" class="pan" hidden>
          <div class="pan__copy"><h3>{{how_notif_t}}</h3><p>{{how_notif_p}}</p></div>
          <div class="phone">
            <div class="ui-notif"><i class="ph ph-wallet" aria-hidden="true"></i><div><b>{{ui_notif_app}}</b><span>{{ui_notif_text}}</span></div></div>
            <div class="ui-tx"><b>Rp32.000</b><span>{{ui_notif_draft}}</span><button class="btn btn--small" type="button" tabindex="-1">{{ui_notif_save}}</button></div>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="sec sec--tint" id="data">
  <div class="wrap">
    <h2>{{data_h}}</h2>
    <p class="lead">{{data_sub}}</p>
    <div class="data">
      <div class="data__col data__col--phone">
        <div class="data__head"><img src="{{asset}}assets/minyam/item_dasi_kupu.webp" alt="" width="72" height="72" loading="lazy" /><h3>{{data_phone_h}}</h3></div>
        <ul>
          <li><i class="ph ph-device-mobile" aria-hidden="true"></i>{{data_phone_1}}</li>
          <li><i class="ph ph-wifi-slash" aria-hidden="true"></i>{{data_phone_2}}</li>
          <li><i class="ph ph-google-drive-logo" aria-hidden="true"></i>{{data_phone_3}}</li>
        </ul>
      </div>
      <div class="data__col">
        <h3>{{data_out_h}}</h3>
        <ul>
          <li><i class="ph ph-sparkle" aria-hidden="true"></i>{{data_out_1}}</li>
          <li><i class="ph ph-users-three" aria-hidden="true"></i>{{data_out_2}}</li>
          <li><i class="ph ph-currency-circle-dollar" aria-hidden="true"></i>{{data_out_3}}</li>
        </ul>
      </div>
    </div>
    <p class="data__bottom"><b>{{data_bottom}}</b> <a href="{{path_privacy}}">{{data_privacy}}</a></p>
  </div>
</section>

<section class="sec" id="online">
  <div class="wrap">
    <h2>{{on_h}}</h2>
    <p class="lead">{{on_sub}}</p>
    <div class="online">{{on_cards}}</div>
    <p class="note"><span>{{on_note}} <a href="{{path_privacy}}">{{data_privacy}}</a></span></p>
  </div>
</section>

<section class="sec" id="fitur">
  <div class="wrap">
    <h2>{{feat_h}}</h2>
    <div class="bento">
      <article class="cell cell--wallet"><i class="ph ph-wallet" aria-hidden="true"></i><h3>{{f_wallet_t}}</h3><p>{{f_wallet_p}}</p>
        <div class="mini-wallets"><span>Tunai</span><span>BCA</span><span>GoPay</span><span class="on"><i class="ph ph-users" aria-hidden="true"></i>{{f_wallet_t_short}}</span></div></article>
      <article class="cell cell--budget"><i class="ph ph-chart-pie-slice" aria-hidden="true"></i><h3>{{f_budget_t}}</h3><p>{{f_budget_p}}</p>
        <div class="mini-budget"><div><span>{{ui_budget_food}}</span><span>{{ui_budget_left}}</span></div><meter min="0" max="100" value="58" aria-label="{{ui_budget_food}}"></meter></div></article>
      <article class="cell cell--bill"><i class="ph ph-bell-ringing" aria-hidden="true"></i><h3>{{f_bill_t}}</h3><p>{{f_bill_p}}</p></article>
      <article class="cell cell--report"><i class="ph ph-chart-line-up" aria-hidden="true"></i><h3>{{f_report_t}}</h3><p>{{f_report_p}}</p></article>
      <article class="cell cell--asset"><i class="ph ph-target" aria-hidden="true"></i><h3>{{f_asset_t}}</h3><p>{{f_asset_p}}</p></article>
      <article class="cell cell--biz"><i class="ph ph-storefront" aria-hidden="true"></i><h3>{{f_biz_t}} <span class="badge">{{f_biz_badge}}</span></h3><p>{{f_biz_p}}</p></article>
    </div>
    <p class="more"><a class="btn btn--ghost" href="#semua">{{all_btn_n}}</a></p>
  </div>
</section>

<section class="sec sec--deep" id="bisnis">
  <div class="wrap">
    <h2>{{biz_h}} <span class="badge">{{f_biz_badge}}</span></h2>
    <p class="lead">{{biz_p}}</p>
    <div class="pos">
      <div class="pos__menu card">
        <h3>{{biz_shop}}</h3>
        <ul class="pos__items" id="posItems"></ul>
        <div class="chips" id="posPay" role="group" aria-label="{{biz_pay}}"></div>
        <p class="pos__total"><span>{{biz_total}}</span><b id="posTotal">Rp0</b></p>
        <button class="btn" id="posMake" type="button">{{biz_make}}</button>
        <p class="note">{{biz_note}}</p>
      </div>
      <div class="pos__out">
        <img id="posMascot" src="{{asset}}assets/minyam/idle.webp" alt="" width="400" height="400" loading="lazy" />
        <div class="receipt" id="posReceipt" aria-live="polite"><p class="receipt__empty">{{biz_empty}}</p></div>
      </div>
    </div>
    <div class="how how--biz">
      <div class="tabs" role="tablist" aria-label="{{biz_h}}"><button role="tab" id="btab-kasir" aria-controls="bpan-kasir" aria-selected="true"><i class="ph ph-receipt" aria-hidden="true"></i>{{bt_kasir}}</button><button role="tab" id="btab-stok" aria-controls="bpan-stok" aria-selected="false" tabindex="-1"><i class="ph ph-package" aria-hidden="true"></i>{{bt_stok}}</button><button role="tab" id="btab-po" aria-controls="bpan-po" aria-selected="false" tabindex="-1"><i class="ph ph-calendar-check" aria-hidden="true"></i>{{bt_po}}</button><button role="tab" id="btab-piutang" aria-controls="bpan-piutang" aria-selected="false" tabindex="-1"><i class="ph ph-handshake" aria-hidden="true"></i>{{bt_piutang}}</button><button role="tab" id="btab-laporan" aria-controls="bpan-laporan" aria-selected="false" tabindex="-1"><i class="ph ph-chart-line-up" aria-hidden="true"></i>{{bt_laporan}}</button><button role="tab" id="btab-tutup" aria-controls="bpan-tutup" aria-selected="false" tabindex="-1"><i class="ph ph-vault" aria-hidden="true"></i>{{bt_tutup}}</button></div>
      <div class="how__panels"><div role="tabpanel" id="bpan-kasir" aria-labelledby="btab-kasir" class="pan"><div class="pan__copy"><h3>{{bp_kasir_t}}</h3><p>{{bp_kasir_p}}</p></div><div class="phone"><div class="ui-receipt"><b>{{biz_shop}}</b><i></i><i></i><i class="short"></i><div><span>{{biz_total}}</span><b>Rp23.000</b></div></div><div class="ui-actions"><span class="btn btn--small">{{bu_wa}}</span><span class="btn btn--small btn--ghost">{{bu_pdf}}</span></div></div></div><div role="tabpanel" id="bpan-stok" aria-labelledby="btab-stok" class="pan" hidden><div class="pan__copy"><h3>{{bp_stok_t}}</h3><p>{{bp_stok_p}}</p></div><div class="phone"><ul class="ui-rows"><li><i class="ph ph-package" aria-hidden="true"></i><span>{{bm1}}</span><b>{{bu_stock}} 24</b></li><li><i class="ph ph-package" aria-hidden="true"></i><span>{{bm2}}</span><b>{{bu_stock}} 60</b></li><li class="warn"><i class="ph ph-warning" aria-hidden="true"></i><span>{{bm3}}</span><b>{{bu_low}}</b></li></ul></div></div><div role="tabpanel" id="bpan-po" aria-labelledby="btab-po" class="pan" hidden><div class="pan__copy"><h3>{{bp_po_t}}</h3><p>{{bp_po_p}}</p></div><div class="phone"><ul class="ui-rows"><li><i class="ph ph-calendar" aria-hidden="true"></i><span>14 Nov, {{bm1}} x 20</span><b>{{bu_dp}}</b></li><li><i class="ph ph-calendar" aria-hidden="true"></i><span>16 Nov, {{bm1}} x 12</span><b>{{bu_dp}}</b></li></ul></div></div><div role="tabpanel" id="bpan-piutang" aria-labelledby="btab-piutang" class="pan" hidden><div class="pan__copy"><h3>{{bp_piutang_t}}</h3><p>{{bp_piutang_p}}</p></div><div class="phone"><ul class="ui-rows"><li><i class="ph ph-user" aria-hidden="true"></i><span>Warung Bu Sari</span><b>Rp240.000</b></li><li><i class="ph ph-user" aria-hidden="true"></i><span>Kantor Pak Dedi</span><b>Rp180.000</b></li><li class="off"><i class="ph ph-info" aria-hidden="true"></i><span>{{bu_open}}</span><b>2</b></li></ul></div></div><div role="tabpanel" id="bpan-laporan" aria-labelledby="btab-laporan" class="pan" hidden><div class="pan__copy"><h3>{{bp_laporan_t}}</h3><p>{{bp_laporan_p}}</p></div><div class="phone"><ul class="ui-rows"><li><i class="ph ph-arrow-down-left" aria-hidden="true"></i><span>{{bu_income}}</span><b class="in">Rp3.420.000</b></li><li><i class="ph ph-arrow-up-right" aria-hidden="true"></i><span>{{bu_cost}}</span><b>Rp2.150.000</b></li><li><i class="ph ph-equals" aria-hidden="true"></i><span>{{bu_profit}}</span><b class="in">Rp1.270.000</b></li></ul></div></div><div role="tabpanel" id="bpan-tutup" aria-labelledby="btab-tutup" class="pan" hidden><div class="pan__copy"><h3>{{bp_tutup_t}}</h3><p>{{bp_tutup_p}}</p></div><div class="phone"><ul class="ui-rows"><li><i class="ph ph-vault" aria-hidden="true"></i><span>{{bu_open_cash}}</span><b>Rp200.000</b></li><li><i class="ph ph-cash" aria-hidden="true"></i><span>{{bu_cash_sales}}</span><b>Rp1.180.000</b></li><li><i class="ph ph-check-square" aria-hidden="true"></i><span>{{bu_close_cash}}</span><b class="in">Rp1.380.000 {{bu_match}}</b></li></ul></div></div></div>
    </div>
    <div class="biz-cta">
      <p>{{biz_cta}}</p>
      <div class="biz-cta__row">
        <a class="play" href="https://play.google.com/store/apps/details?id=com.artosku" target="_blank" rel="noopener"><img src="{{asset}}assets/google-play-badge.svg" alt="{{play_alt}}" width="160" height="48" loading="lazy" /></a>
        <button class="btn btn--ghost" id="bizAll" type="button">{{biz_all}}</button>
      </div>
    </div>
  </div>
</section>

<section class="sec" id="semua">
  <div class="wrap">
    <h2>{{all_h}}</h2>
    <p class="lead">{{all_sub}}</p>
    <div class="finder">
      <label for="allSearch">{{search_label}}</label>
      <input id="allSearch" type="search" placeholder="{{search_ph}}" autocomplete="off" />
      <div class="chips" id="allChips" role="group" aria-label="{{all_h}}">{{all_chips}}</div>
      <p class="note" id="allCount" aria-live="polite">{{all_count_n}}</p>
    </div>
    <div id="allList">{{all_groups}}</div>
    <p class="note" id="allNone" hidden>{{no_result}}</p>
    <p class="more"><button class="btn btn--ghost" id="allMore" type="button">{{show_all_n}}</button></p>
  </div>
</section>

<section class="sec sec--tint" id="minyam">
  <div class="wrap minyam">
    <div class="minyam__stage" aria-label="{{min_stage}}">
      <img id="wearImg" data-minyam-tap src="{{asset}}assets/minyam/idle.webp" alt="" width="400" height="400" loading="lazy" />
    </div>
    <div class="minyam__copy">
      <h2>{{min_h}}</h2>
      <p class="lead">{{min_p}}</p>
      <div class="streak">
        <div class="streak__num"><i class="ph ph-fire" aria-hidden="true"></i><b id="streakNum">6</b> <span>{{streak_day}}</span></div>
        <button class="btn btn--small" id="streakBtn" type="button">{{streak_btn}}</button>
      </div>
      <p class="pick">{{min_pick}}</p>
      <div class="items" id="items" role="group" aria-label="{{min_pick}}"></div>
    </div>
  </div>
</section>

<section class="sec" id="paket">
  <div class="wrap">
    <h2>{{plans_h}}</h2>
    <p class="lead">{{plans_sub}}</p>
    <div class="plans">
      <article class="plan"><h3>{{p_free}}</h3><p>{{p_free_p}}</p></article>
      <article class="plan"><h3>{{p_pro}}</h3><p>{{p_pro_p}}</p></article>
      <article class="plan plan--max"><h3>{{p_max}}</h3><p>{{p_max_p}}</p></article>
    </div>
    <p class="note">{{plans_note}}</p>
  </div>
</section>

<section class="sec sec--tint" id="faq">
  <div class="wrap faq">
    <h2>{{faq_h}}</h2>
    <div class="faq__list">{{faq_items}}</div>
  </div>
</section>

<section class="dl" id="unduh">
  <div class="wrap dl__in">
    <img class="dl__mascot" src="{{asset}}assets/minyam/joy.webp" alt="" width="200" height="200" loading="lazy" />
    <div>
      <h2>{{dl_h}}</h2>
      <a class="play" href="https://play.google.com/store/apps/details?id=com.artosku" target="_blank" rel="noopener"><img src="{{asset}}assets/google-play-badge.svg" alt="{{play_alt}}" width="160" height="48" loading="lazy" /></a>
      <p class="dl__mail">{{dl_p}} <a href="mailto:contact.artosku@gmail.com">contact.artosku@gmail.com</a></p>
    </div>
  </div>
</section>
</main>

<footer class="foot">
  <div class="wrap foot__in">
    <span>&copy; Artosku. {{foot_made}}</span>
    <nav aria-label="Footer"><a href="{{path_tutorial}}">{{foot_guide}}</a><a href="{{path_privacy}}">{{foot_privacy}}</a><a href="{{path_terms}}">{{foot_terms}}</a><a href="{{other_href}}" hreflang="{{other_lang}}" lang="{{other_lang}}">{{other_label}}</a></nav>
  </div>
</footer>

<script src="{{asset}}js/theme.js" defer></script>
<script src="{{asset}}js/minyam-sound.js" defer></script>
<script src="{{asset}}js/home.js" defer></script>
<script src="{{asset}}js/visit.js" defer></script>
</body>
</html>
'''

EXTRA = {
    'id': dict(how_type_ex='gaji 5jt ke BCA, transfer 1jt ke dana darurat, makan siang 25rb pakai GoPay', trcat_salary='Gaji', trcat_pocket='Pocket Dana Darurat', bm1='Ayam geprek', bm2='Es teh', bm3='Nasi', trcat_food='Makan', trcat_transport='Transport', trwallet_cash='Tunai', f_wallet_t_short='Bersama'),
    'en': dict(how_type_ex='salary 5m into BCA, 1m to emergency fund, lunch 25k with GoPay', trcat_salary='Salary', trcat_pocket='Emergency Fund Pocket', bm1='Smashed chicken', bm2='Iced tea', bm3='Rice', trcat_food='Food', trcat_transport='Transport', trwallet_cash='Cash', f_wallet_t_short='Shared'),
}


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


# Entries of the app catalog that are account chores, legal pages or app-store housekeeping, not things the
# app offers: kept out of "all features" (they stay in the tutorial). Applies on every re-run.
EXCLUDE = {
    'kata_sandi', 'keluar_akun', 'hapus_akun', 'reset_akun', 'syarat_ketentuan', 'privasi_syarat', 'cek_pembaruan',
    'kritik_saran', 'ikuti_artosku', 'beri_ulasan', 'catatan_pembaruan', 'ulangi_panduan', 'cari_menu', 'ubah_nama',
    'nonaktifkan_pin',
}
# How many groups show their first feature while the list is collapsed.
COLLAPSED_GROUPS = 9


def load_features(app_dir):
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    from build_tutorial import load_catalog, group_items
    features, recipes = load_catalog(app_dir)
    groups = []
    for g in group_items(features, []):
        if g['id'] == 'tujuan':
            continue
        g['items'] = [f for f in g['items'] if f['id'] not in EXCLUDE]
        if g['items']:
            groups.append(g)
    return groups


def fill_all(t):
    lang = t['lang']
    groups = FEATURE_GROUPS
    n = sum(len(g['items']) for g in groups)
    t['all_btn_n'] = t['all_btn'].format(n=n)
    t['all_count_n'] = t['all_count'].format(n=n)
    t['all_count_tpl'] = t['all_count']
    chips = [f'<button type="button" class="chip" data-g="all" aria-pressed="true">{esc(t["chip_all"])}</button>']
    out = []
    for gi, g in enumerate(groups):
        name = g['nameId'] if lang == 'id' else g['nameEn']
        chips.append(f'<button type="button" class="chip" data-g="{g["id"]}" aria-pressed="false">{esc(name)}</button>')
        rows = []
        for fi, f in enumerate(g['items']):
            title = f['nameId'] if lang == 'id' else f['nameEn']
            text = f['benefitId'] if lang == 'id' else f['benefitEn']
            plan = 'max' if f['mode'] == 'business' else f['plan']
            badge = ''
            if plan in ('pro', 'max'):
                badge = f' <span class="badge">{esc(t["badge_" + plan])}</span>'
            kw = esc(' '.join(f['allKeywords']))
            hay = esc((title + ' ' + text).lower())
            top = ' data-top="1"' if (fi == 0 and gi < COLLAPSED_GROUPS) else ''
            rows.append(
                f'<li{top} data-s="{hay} {kw.lower()}"><a href="{t["path_tutorial"]}#{f["id"]}"><b>{esc(title)}</b>{badge}'
                f'<span>{esc(text)}</span></a></li>')
        out.append(f'<section class="grp" data-g="{g["id"]}"><h3>{esc(name)}</h3><ul>{"".join(rows)}</ul></section>')
    t['all_chips'] = ''.join(chips)
    t['show_all_n'] = t['show_all'].format(n=n)
    t['all_groups'] = ''.join(out)


# Claude (MCP) on top and the online mode (Task 185). The two connection values are public: the app shows them as well.
CLAUDE_SERVER = 'https://mcp.artosku.my.id/mcp'
CLAUDE_CLIENT = 'c00704ce-b70d-46b8-b405-07a21cffc4c7'

CLAUDE_TEXT = {
    'id': dict(
        nav_claude='Claude', nav_online='Mode online',
        cl_badge='Paket Max',
        cl_h='Tanya dan catat keuanganmu dari Claude.',
        cl_p='Sambungkan Claude ke akun Artosku-mu. Claude membaca catatanmu dan mencatat atas permintaanmu. Perubahan penting baru jalan sesudah kamu setuju.',
        cl_server='Alamat server', cl_client='Client ID', cl_copy='Salin', cl_copied='Tersalin', cl_chips='Panduan',
        ch_how='Cara menyambungkan', ch_max='Khusus Max', ch_safe='Data aman?', ch_can='Apa yang bisa dilakukan', cl_close='Tutup',
        how1_h='Siapkan akun', how1_p='Di Artosku, pakai mode online (Lainnya, Sinkronisasi) dengan paket Max.',
        how2_h='Tambah konektor di Claude', how2_p='Di claude.ai buka Pengaturan, Konektor, lalu Tambah konektor khusus. Isi seperti ini:',
        how3_h='Izinkan', how3_p='Ketuk Tambah, masuk dengan akun Artosku yang sama, lalu ketuk Izinkan. Sesudah itu Claude di HP juga bisa memakainya.',
        f_name='Nama', f_server='Remote MCP server URL', f_client='OAuth Client ID', f_secret='OAuth Client Secret', f_empty='dikosongkan',
        max_h='Sambungan Claude ada di paket Max', max_1='Akunmu harus online dan berpaket Max.', max_2='Akun offline atau paket lain ditolak oleh server.', max_3='Paket dipilih di aplikasi lewat Google Play.',
        safe_h='Datamu saat Claude tersambung', safe_1='Claude tidak punya akses sebelum kamu masuk dan mengetuk Izinkan.', safe_2='Yang Claude baca masuk ke percakapanmu di Claude dan diproses oleh Anthropic.', safe_3='Aplikasi mencatat apa yang dibaca dan diubah di Aktivitas Claude.', safe_4='Putuskan kapan saja di Artosku, Lainnya, Sambungkan ke Claude. Aksesnya langsung berhenti.', safe_5='Di wallet bersama, satu anggota yang mematikan Izinkan Claude membuat Claude nonaktif di wallet itu untuk semua.',
        can_h='Yang bisa diminta', can_1='Saldo, transaksi, anggaran, laporan, utang, cicilan, target tabungan, dan daftar belanja.', can_2='Mencatat pemasukan, pengeluaran, dan transfer, satu atau banyak sekaligus.', can_3='Mode Bisnis: membaca usahamu, mencatat penjualan, belanja, dan pembayaran nota.', can_4='Wallet bersama: membaca dan mencatat, selama semua anggota mengizinkan.', can_5='Mengubah atau menghapus hanya sesudah kamu setuju.',
        can_ex='Contoh: "Pengeluaran makanku bulan ini berapa?"',
        on_h='Mode online, kalau kamu mau', on_sub='Offline atau online, kamu yang pilih dan bisa pindah kapan saja.',
        on_what_h='Apa itu', on_what_p='Catatanmu juga disimpan di server kami, jadi bisa dipakai di beberapa HP dengan akun yang sama.',
        on_enc_h='Terenkripsi di server', on_enc_p='Catatan pribadi dan Mode Bisnis-mu dikirim lewat koneksi terenkripsi dan disimpan terenkripsi, dengan kunci yang disimpan terpisah dan dikelola sistem kami.',
        on_move_h='Bolak-balik', on_move_p='Pindah ke offline kapan saja. HP yang memindahkan menyimpan datanya, HP lain di akun itu dibersihkan.',
        on_hold_h='Salinan ditahan sebentar', on_hold_p='Sesudah pindah ke offline, salinan di server ditahan 7 hari lalu dihapus, atau kamu hapus saat itu juga.',
        on_reset_h='Atur ulang data', on_reset_p='Di akun online, ini mengosongkan data di HP, di server, dan di HP lain. Masih bisa dibatalkan selama 7 hari.',
        on_del_h='Hapus akun', on_del_p='Menghapus akun ikut menghapus data online-mu.',
        on_note='Foto struk tidak ikut ke server.',
    ),
    'en': dict(
        nav_claude='Claude', nav_online='Online mode',
        cl_badge='Max plan',
        cl_h='Ask about and record your money from Claude.',
        cl_p='Connect Claude to your Artosku account. Claude reads your records and writes them when you ask. Changes that matter only run after you agree.',
        cl_server='Server address', cl_client='Client ID', cl_copy='Copy', cl_copied='Copied', cl_chips='Guides',
        ch_how='How to connect', ch_max='Max only', ch_safe='Is my data safe?', ch_can='What it can do', cl_close='Close',
        how1_h='Get the account ready', how1_p='In Artosku, use online mode (More, Sync) on the Max plan.',
        how2_h='Add a connector in Claude', how2_p='On claude.ai open Settings, Connectors, then Add custom connector. Fill it in like this:',
        how3_h='Allow', how3_p='Tap Add, sign in with the same Artosku account, then tap Allow. After that Claude on your phone can use it too.',
        f_name='Name', f_server='Remote MCP server URL', f_client='OAuth Client ID', f_secret='OAuth Client Secret', f_empty='leave empty',
        max_h='The Claude connection is part of Max', max_1='Your account has to be online and on the Max plan.', max_2='Offline accounts and other plans are refused by the server.', max_3='Plans are chosen in the app through Google Play.',
        safe_h='Your data while Claude is connected', safe_1='Claude has no access until you sign in and tap Allow.', safe_2='What Claude reads goes into your conversation in Claude and is processed by Anthropic.', safe_3='The app records what was read and changed under Claude activity.', safe_4='Disconnect at any time in Artosku, More, Connect to Claude. Access stops at once.', safe_5='In a shared wallet, one member turning off Allow Claude turns Claude off in that wallet for everyone.',
        can_h='What you can ask for', can_1='Balances, transactions, budgets, reports, debts, instalments, savings goals and shopping lists.', can_2='Record income, expenses and transfers, one or many at once.', can_3='Business mode: read your business, record sales, purchases and nota payments.', can_4='Shared wallets: read and record, as long as every member allows it.', can_5='Edits and deletions only after you agree.',
        can_ex='Example: "How much did I spend on food this month?"',
        on_h='Online mode, if you want it', on_sub='Offline or online, you choose and can switch at any time.',
        on_what_h='What it is', on_what_p='Your records are also kept on our server, so several phones on the same account can use them.',
        on_enc_h='Encrypted on the server', on_enc_p='Your personal and Business Mode records travel over an encrypted connection and are stored encrypted, with keys that are kept separately and managed by our system.',
        on_move_h='Back and forth', on_move_p='Switch to offline at any time. The phone that switches keeps the data, other phones on the account are cleared.',
        on_hold_h='A copy is held briefly', on_hold_p='After switching to offline, the server copy is held for 7 days and then deleted, or you delete it right away.',
        on_reset_h='Reset data', on_reset_p='On an online account this empties the data on the phone, on the server and on other phones. It can be undone for 7 days.',
        on_del_h='Delete account', on_del_p='Deleting your account deletes your online data too.',
        on_note='Receipt photos do not go to the server.',
    ),
}


def claude_blocks(t):
    c = CLAUDE_TEXT[t['lang']]
    t.update(c)
    t['cl_server_value'] = CLAUDE_SERVER
    t['cl_client_value'] = CLAUDE_CLIENT

    def items(keys):
        return ''.join(f'<li><i class="ph ph-check-circle" aria-hidden="true"></i><span>{esc(c[k])}</span></li>' for k in keys)

    def field(label, value, empty=False):
        if empty:
            return f'<div class="mock__f"><small>{esc(label)}</small><em>{esc(value)}</em></div>'
        return (f'<div class="mock__f"><small>{esc(label)}</small><div><code>{esc(value)}</code>'
                f'<button type="button" class="copy" data-copy="{esc(value)}" data-done="{esc(c["cl_copied"])}">{esc(c["cl_copy"])}</button></div></div>')

    how = (f'<ol class="steps"><li><h4>{esc(c["how1_h"])}</h4><p>{esc(c["how1_p"])}</p></li>'
           f'<li><h4>{esc(c["how2_h"])}</h4><p>{esc(c["how2_p"])}</p><div class="mock">'
           + field(c['f_name'], 'Artosku') + field(c['f_server'], CLAUDE_SERVER) + field(c['f_client'], CLAUDE_CLIENT) + field(c['f_secret'], c['f_empty'], True)
           + f'</div></li><li><h4>{esc(c["how3_h"])}</h4><p>{esc(c["how3_p"])}</p></li></ol>')
    modals = [
        ('how', 'plugs-connected', c['ch_how'], c['ch_how'], how),
        ('max', 'crown-simple', c['ch_max'], c['max_h'], f'<ul class="ticks">{items(("max_1", "max_2", "max_3"))}</ul>'),
        ('safe', 'shield-check', c['ch_safe'], c['safe_h'], f'<ul class="ticks">{items(("safe_1", "safe_2", "safe_3", "safe_4", "safe_5"))}</ul>'),
        ('can', 'chat-circle-dots', c['ch_can'], c['can_h'], f'<ul class="ticks">{items(("can_1", "can_2", "can_3", "can_4", "can_5"))}</ul><p class="say">{esc(c["can_ex"])}</p>'),
    ]
    t['cl_chip_buttons'] = ''.join(
        f'<button type="button" class="gchip" data-open="m-{k}" aria-haspopup="dialog"><i class="ph ph-{icon}" aria-hidden="true"></i>{esc(chip)}</button>'
        for k, icon, chip, _, _ in modals)
    t['cl_modals'] = ''.join(
        f'<dialog class="modal" id="m-{k}" aria-labelledby="m-{k}-h"><div class="modal__head"><h3 id="m-{k}-h">{esc(title)}</h3>'
        f'<button type="button" class="modal__x" data-close aria-label="{esc(c["cl_close"])}"><i class="ph ph-x" aria-hidden="true"></i></button></div>{body}</dialog>'
        for k, _, _, title, body in modals)
    cards = [('what', 'devices'), ('enc', 'lock-key'), ('move', 'arrows-left-right'), ('hold', 'clock-countdown'), ('reset', 'arrow-counter-clockwise'), ('del', 'trash')]
    t['on_cards'] = ''.join(
        f'<article class="plan"><i class="ph ph-{icon}" aria-hidden="true"></i><h3>{esc(c["on_" + k + "_h"])}</h3><p>{esc(c["on_" + k + "_p"])}</p></article>'
        for k, icon in cards)


def build(t):
    t = dict(t)
    t.update(EXTRA[t['lang']])
    claude_blocks(t)
    t['faq_items'] = ''.join(
        f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in t['faqs'])

    fill_all(t)
    t['biz_json'] = json.dumps({k: t[k] for k in ('biz_shop', 'biz_total', 'biz_empty', 'biz_cart_empty', 'biz_thanks', 'biz_qr_label', 'biz_paid', 'biz_new', 'biz_make', 'biz_pays', 'biz_products', 'biz_date_label')}, ensure_ascii=False).replace("'", '&#39;')

    def sub(m):
        return t[m.group(1)]
    out = re.sub(r'\{\{(\w+)\}\}', sub, TEMPLATE)
    assert '—' not in out and '–' not in out, 'em/en dash found'
    return out


FEATURE_GROUPS = []

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--app', default=os.path.join(os.path.dirname(ROOT), 'acisku'))
    FEATURE_GROUPS[:] = load_features(ap.parse_args().app)
    open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8', newline='\n').write(build(ID))
    os.makedirs(os.path.join(ROOT, 'en'), exist_ok=True)
    open(os.path.join(ROOT, 'en', 'index.html'), 'w', encoding='utf-8', newline='\n').write(build(EN))
    print('built')
