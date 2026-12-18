import re,html
G='https://github.com/kasparek-net/'
S=[('Doplňky do prohlížeče','Userscripty pro Safari, Chrome a Firefox. Stačí k nim aplikace Userscripts nebo rozšíření Tampermonkey.',[
 ('Babiš v Rohlíku','babis-v-rohliku','Označí na Rohlíku výrobky firem z holdingu Agrofert a umí je skrýt.','https://kasparek-net.github.io/babis-v-rohliku/'),
 ('Hlídač cen','hlidac-cen','Historie cen na českých a slovenských e-shopech (Alza, Datart, Mall, Notino…) z dat Hlídače shopů.',None),
 ('Alza v tmavém režimu','alza-dark-mode','Tmavý režim pro Alza.cz.',None),
 ('Lidl v tmavém režimu','lidl-dark-mode','Tmavý režim pro e-shop Lidlu, řídí se vzhledem systému.',None),
 ('Vinted v tmavém režimu','vinted-dark-mode','Tmavý režim pro Vinted.',None),
 ('OLX v angličtině','olx-translate','Překládá OLX.pl do angličtiny, skrývá reklamy a přidává tmavý režim.',None),
 ('Kleinanzeigen v angličtině','kleinanzeigen-translate','Automaticky překládá Kleinanzeigen.de do angličtiny.',None)]),
('Pluginy pro WooCommerce a WordPress','Pro české e-shopy: platby, doprava, zákonné povinnosti.',[
 ('Párování plateb z Fio banky','payment-matcher-for-fio-bank','Podle API Fio banky sám označí objednávky placené převodem jako zaplacené. Umí QR platbu, vratky i upomínky.','https://kasparek-net.github.io/payment-matcher-for-fio-bank/'),
 ('Připomínka vyzvednutí Zásilkovny','pickup-reminder-for-packeta','Pošle zákazníkovi e-mail před posledním dnem, kdy si může zásilku vyzvednout.',None),
 ('Tlačítko pro odstoupení od smlouvy','purchase-contract-withdrawal-button-for-woocommerce','Tlačítko v Mém účtu podle směrnice EU 2023/2673 a § 1830a občanského zákoníku.',None),
 ('EET 2.0 pro WooCommerce','alenka-eet','Eviduje u Finanční správy tržby placené na místě.',None),
 ('Nibbly Cookie Consent','nibbly-cookie-consent','Lehká cookie lišta s Google Consent Mode v2, souhlasem pro Meta Pixel a WP Consent API.',None),
 ('Bublinky u dopravy','WooCommerce-Tooltip-for-Shipping-Methods','Informační bublinky u způsobů dopravy v pokladně.',None)]),
('Chytrá domácnost','Zvonky, klimatizace a tlačítka v HomeKitu přes Homebridge a Node-RED.',[
 ('Detektor zvonku','homebridge-doorbell-detector','Pozná zvonek podle zvuku (otisk FFT a model YAMNet) a pošle ho do HomeKitu. Běží na Raspberry Pi 4.',None),
 ('Zvonek Laskomex v HomeKitu','homebridge-laskomex-doorbell','Notifikace zvonku, otevírání dveří a režim nerušit pro domácí telefon Laskomex s modulem ESPHome.',None),
 ('Klimatizace Salente v HomeKitu','homebridge-salente-ac','Lokální ovládání mobilní klimatizace SummerICE9 přes Tuya 3.5, bez cloudu.',None),
 ('Tlačítko Hue jako zvonek','node-red-hue-homekit-doorbell','Z tlačítka Philips Hue udělá nativní zvonek v HomeKitu.',None),
 ('Tlačítko Zigbee jako zvonek','zigbee-switch-deconz-to-homekit-doorbell-with-gate','Zvonek s otevíráním branky přes Node-RED a deCONZ.',None)]),
('Další projekty',None,[
 ('PageDog','pagedog','Hlídá změny na webových stránkách a pošle e-mail. Zdarma, dá se provozovat i na vlastním serveru.','https://www.pagedog.xyz'),
 ('Aplikace pro iPhone','kasparek-apps','Přehled mých aplikací pro iOS.','https://apps.kasparek.app/'),
 ('ChiCZago','ChiCZago','Klasický Apple font Chicago s českou a slovenskou diakritikou.',None),
 ('Pozpátku','pozpatku','Převrací český text pozpátku, pro táborové hry a šifrovačky.',None),
 ('Magic Keyboard na Windows','magic-keyboard-windows','Prohodí Cmd a Ctrl a přidá zkratky z Macu přes AutoHotkey v2.',None)])]
def ty(s):
    s=re.sub(r'(?<![\w])([vVsSkKzZoOuUiIaA]) ',lambda m:m.group(1)+'\u00a0',s)
    s=re.sub(r'(\d) (\d)',lambda m:m.group(1)+'\u00a0'+m.group(2),s).replace('§ ','§\u00a0').replace('e-shop','e\u2011shop').replace('e-mail','e\u2011mail')
    return s
def e(s): return html.escape(ty(s),quote=False)
out=[]
for h,lead,items in S:
    sid=re.sub(r'[^a-z]+','-',h.lower().translate(str.maketrans('áčďéěíňóřšťúůýž','acdeeinorstuuyz'))).strip('-')
    out.append(f'<section aria-labelledby="{sid}"><div class="head"><h2 id="{sid}">{e(h)}</h2>'+(f'<p>{e(lead)}</p>' if lead else '')+'</div><ul class="list">')
    for t,repo,d,web in items:
        links=f'<a class="web" href="{web}">Web</a>' if web else ''
        out.append(f'<li><h3><a href="{G}{repo}">{e(t)}</a></h3><p>{e(d)}</p>'+(f'<p class="more">{links}</p>' if links else '')+'</li>')
    out.append('</ul></section>')
tpl=open('page.html').read()
open('index.html','w').write(tpl.replace('<!--SECTIONS-->','\n'.join(out)))
