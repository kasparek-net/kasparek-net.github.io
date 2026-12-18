import re,html
G='https://github.com/kasparek-net/'
S=[('Browser add-ons','Userscripts for Safari, Chrome and Firefox. Install them with the Userscripts app or the Tampermonkey extension.',[
 ('Babiš v Rohlíku','babis-v-rohliku','Labels groceries made by Agrofert companies on Rohlik.cz and can hide them.','https://kasparek-net.github.io/babis-v-rohliku/'),
 ('Hlídač cen','hlidac-cen','Price history on Czech and Slovak online shops (Alza, Datart, Mall, Notino…), powered by Hlídač Shopů.',None),
 ('Alza Dark Mode','alza-dark-mode','A dark mode for Alza.cz.',None),
 ('Lidl Dark Mode','lidl-dark-mode','A dark mode for the Lidl online shop that follows your system appearance.',None),
 ('Vinted Dark Mode','vinted-dark-mode','A dark mode for Vinted.',None),
 ('OLX Translate','olx-translate','Translates OLX.pl into English, hides ads and adds a dark mode.',None),
 ('Kleinanzeigen Translate','kleinanzeigen-translate','Translates Kleinanzeigen.de into English automatically.',None)]),
('WooCommerce & WordPress','Plugins for Czech online shops: payments, shipping and legal requirements.',[
 ('Payment Matcher for Fio Bank','payment-matcher-for-fio-bank','Marks bank-transfer orders as paid using the Fio Bank API. QR payments, refunds and reminders included.','https://kasparek-net.github.io/payment-matcher-for-fio-bank/'),
 ('Pickup Reminder for Packeta','pickup-reminder-for-packeta','Emails customers before the last day they can pick up their Packeta parcel.',None),
 ('Withdrawal Button','purchase-contract-withdrawal-button-for-woocommerce','A “Withdraw from purchase contract” button in My Account, per EU Directive 2023/2673.',None),
 ('EET 2.0 for WooCommerce','alenka-eet','Reports in-person sales to the Czech tax authority.',None),
 ('Nibbly Cookie Consent','nibbly-cookie-consent','A lightweight cookie bar with Google Consent Mode v2, Meta Pixel consent and the WP Consent API.',None),
 ('Shipping Method Tooltips','WooCommerce-Tooltip-for-Shipping-Methods','Info tooltips next to shipping options at checkout.',None)]),
('Smart home','Doorbells, air conditioning and buttons in Apple Home via Homebridge and Node-RED.',[
 ('Doorbell Detector','homebridge-doorbell-detector','Recognises your doorbell by its sound (FFT fingerprint and YAMNet) on a Raspberry Pi 4 and rings it in HomeKit.',None),
 ('Laskomex Doorbell','homebridge-laskomex-doorbell','Doorbell notifications, door release and do-not-disturb for a Laskomex intercom with an ESPHome module.',None),
 ('Salente Air Conditioner','homebridge-salente-ac','Local control of the SummerICE9 portable air conditioner over Tuya 3.5, no cloud.',None),
 ('Hue Button Doorbell','node-red-hue-homekit-doorbell','Turns a Philips Hue button into a native HomeKit doorbell.',None),
 ('Zigbee Button Doorbell','zigbee-switch-deconz-to-homekit-doorbell-with-gate','A doorbell with a gate opener via Node-RED and deCONZ.',None)]),
('Other projects',None,[
 ('PageDog','pagedog','Watches websites for changes and emails you. Free, and you can host it yourself.','https://www.pagedog.xyz'),
 ('iOS apps','kasparek-apps','A directory of my iPhone apps.','https://apps.kasparek.app/'),
 ('ChiCZago','ChiCZago','The classic Apple Chicago font, extended with Czech and Slovak diacritics.',None),
 ('Pozpátku','pozpatku','Flips Czech text backwards, for summer camp games and puzzles.',None),
 ('Magic Keyboard on Windows','magic-keyboard-windows','Swaps Cmd and Ctrl and adds Mac shortcuts with AutoHotkey v2.',None)])]
e=lambda s: html.escape(s.replace('Node-RED','Node\u2011RED'),quote=False)
ARROW='<svg aria-hidden="true" viewBox="0 0 16 16" width="12" height="12"><path d="M5 4h7v7M12 4 4 12" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'
total=sum(len(x[2]) for x in S)
out=[]
for h,lead,items in S:
    sid=re.sub(r'[^a-z]+','-',h.lower()).strip('-')
    out.append(f'<section aria-labelledby="{sid}"><div class="head"><h2 id="{sid}">{e(h)}</h2><span class="count">{len(items)} projects</span></div>'+(f'<p class="lead">{e(lead)}</p>' if lead else '')+'<ul class="grid">')
    for t,repo,d,web in items:
        links=(f'<a class="pill" href="{web}">Website {ARROW}</a>' if web else '')+f'<a class="pill" href="{G}{repo}">GitHub {ARROW}</a>'
        out.append(f'<li><h3>{e(t)}</h3><p>{e(d)}</p><div class="links">{links}</div></li>')
    out.append('</ul></section>')
tpl=open('page.html').read()
open('index.html','w').write(tpl.replace('<!--SECTIONS-->','\n'.join(out)).replace('<!--TOTAL-->',str(total)))
