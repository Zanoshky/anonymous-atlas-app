#!/usr/bin/env python3
"""Builds docs/*.html for the Anonymous Atlas guide. Run: python3 tools/build.py. Fails on any dash used as punctuation."""
import os, re, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs')
PLAY = 'https://play.google.com/store/apps/details?id=com.zanoshky.anonymousatlas'
ISSUES = 'https://github.com/Zanoshky/anonymous-atlas-app/issues'
NAV = [('index', 'home'), ('guide', 'guide'), ('cookbook', 'cookbook'), ('runbook', 'fixes'), ('faq', 'faq'), ('report', 'report a bug')]
SHOTS = [f for f in ('shot-1.webp', 'shot-2.webp', 'shot-3.webp', 'shot-4.webp', 'shot-5.webp', 'shot-6.webp') if os.path.exists(os.path.join(ROOT, 'img', f))]
OG = 'img/shot-1.webp' if SHOTS else 'img/icon-192.png'


def page(fid, title, desc, eyebrow, h1, lede, body, extra_lede=''):
    nav = ''.join(f'<li><a href="{i}.html"{" aria-current=\"page\"" if i == fid else ""}>{t}</a></li>' for i, t in NAV)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Anonymous Atlas</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#000000">
<meta property="og:title" content="{title} · Anonymous Atlas">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{OG}">
<link rel="icon" type="image/png" href="img/icon-192.png">
<link rel="stylesheet" href="style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="bar">
  <a class="brand" href="index.html"><img src="img/icon-192.png" alt="" width="32" height="32"><span>Anonymous Atlas</span></a>
  <nav aria-label="Guide pages"><ul>{nav}</ul></nav>
</header>
<div class="wrap">
<main id="main">
<div class="eyebrow">{eyebrow}</div>
<h1>{h1}</h1>
<div class="underline" aria-hidden="true"></div>
<p class="lede">{lede}</p>{extra_lede}
{body}
</main>
<footer>
  <ul>
    <li><a href="{PLAY}">Google Play</a></li>
    <li><a href="changelog.html">What is new</a></li>
    <li><a href="privacy.html">Privacy</a></li>
    <li><a href="terms.html">Terms</a></li>
    <li><a href="{ISSUES}">Issues</a></li>
    <li><a href="https://github.com/Zanoshky/anonymous-atlas-app/blob/main/LICENSE">License</a></li>
    <li><a href="mailto:support@zanoski.com">support@zanoski.com</a></li>
  </ul>
  <p>CC BY 4.0 covers the guide text and images. The Anonymous Atlas app is proprietary. Marko Zanoski made it. Anonymous Atlas is not affiliated with Google, Mozilla, Brave or Tor.</p>
</footer>
</div>
</body>
</html>
'''


def card(h, inner, i=None):
    i = i or re.sub(r'[^a-z0-9]+', '-', h.lower()).strip('-')
    return f'<section class="card" id="{i}" aria-labelledby="{i}-h"><h2 id="{i}-h">{h}</h2>\n{inner}\n</section>\n'


def steps(items):
    return '<ol class="steps">' + ''.join(f'<li>{x}</li>' for x in items) + '</ol>'


def dots(items):
    return '<ul class="dots">' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'


pages = {}

# ---------------------------------------------------------------- home
strip = ''
if SHOTS:
    caps = ['The home page', 'The page report', 'Site controls', 'Strict mode', 'Settings', 'Private session']
    strip = '<div class="strip" role="list">' + ''.join(
        f'<figure role="listitem"><img src="img/{f}" width="270" height="540" alt="{caps[n]}, a screen of the real app"><figcaption>{caps[n]}</figcaption></figure>'
        for n, f in enumerate(SHOTS)) + '</div>\n<p class="small">The screens above come from the real app.</p>\n'
home = f'''<section class="hero">
<img class="icon" src="img/icon-192.png" alt="" width="96" height="96">
<div class="eyebrow">user guide</div>
<h1>Anonymous Atlas</h1>
<div class="underline" aria-hidden="true"></div>
<p class="lede">Anonymous Atlas is a private browser for Android. It has no ads, no account and no analytics. It blocks known ads and trackers, collapses the empty space they leave, and reduces fingerprinting on every site. A site can never use your camera, microphone or location. It reduces tracking. It is not Tor, and it cannot make you anonymous.</p>
<p class="actions"><a class="btn" href="{PLAY}">Get it on Google Play</a> <a class="btn ghost" href="guide.html">Read the guide</a> <a class="btn ghost" href="report.html">Report a bug</a></p>
</section>
{strip}
'''
home += card('Quick start', steps([
    'Install Anonymous Atlas from Google Play. It runs on Android 10 or newer and needs Android System WebView.',
    'Open it. Type an address or a search in the bar at the top and tap Go on the keyboard.',
    'Look at the blue number at the top left. It counts the ads, trackers and empty spaces removed on the page. Tap it for the page report.',
    'To change one thing for one site, open the report, then <b>Site controls</b>.',
    'To browse in a session that you can erase, tap <b>Private</b> in the bar at the bottom.']), 'start')
home += card('What it does', '<div class="two"><div><h3>Always on</h3>' + dots([
    'Blocks known ad and tracker hosts before they connect',
    'Collapses the empty boxes that blocked ads leave',
    'Removes link tags such as utm_source and fbclid',
    'Shows pages in a common screen size (letterboxing)',
    'Turns off WebGL, Web Audio, WebRTC and device sensors',
    'Adds a small, stable change to canvas pixels for each site',
    'Never offers camera, microphone or location, with no prompt',
    'Blocks pages that are not encrypted until you agree',
    'Optional unique defense: a different look on every site']) + '</div><div><h3>Your choice</h3>' + dots([
    'Loosen one feature for one site in Site controls',
    'Pick the search engine: DuckDuckGo, Startpage, Brave Search, Mojeek or Ecosia',
    'Turn Google Safe Browsing off',
    'Bookmarks and open tabs, sealed on your phone',
    'An erasable private session in its own process',
    'Light, Dark or Black look']) + '</div></div>', 'does')
home += card('Free, with one optional extra', '<p>Anonymous Atlas is free. It has no ads and no account. Strict mode, blocking, empty space removal and the private session are free for everyone.</p><p>One optional extra, the <b>unique defense</b>, gives every site a different look: a different phone model and Android version in the user agent, different device facts and a small, stable change in canvas pixels. A site that you visit twice sees the same look both times. No two sites see the same one. It costs 0.99 a month, or 19.99 once. Pay in Google Play, no account.</p>', 'free')
home += card('What it cannot do', '<p>Android WebView is a page drawing part. It is not a full browser engine, so some limits are permanent. Anonymous Atlas does not hide your IP address. It does not stop every tracker or every fingerprint. It cannot make a private session leave no trace. The page report lists what stays open on each page. For strong anonymity use Tor Browser.</p>', 'limits')
home += card('The guide', '''<table><thead><tr><th>Page</th><th>What is in it</th></tr></thead><tbody>
<tr><td><a href="guide.html">Guide</a></td><td>Every screen, in order</td></tr>
<tr><td><a href="cookbook.html">Cookbook</a></td><td>Short recipes, a few taps each</td></tr>
<tr><td><a href="runbook.html">Fixes</a></td><td>Use it when something goes wrong. It shows the symptom, the cause and what to tap.</td></tr>
<tr><td><a href="faq.html">FAQ</a></td><td>Short answers</td></tr>
<tr><td><a href="report.html">Report a bug</a></td><td>What to include and where to send it</td></tr>
<tr><td><a href="changelog.html">What is new</a></td><td>Every released version</td></tr>
</tbody></table>''', 'pages')
pages['index'] = page('index', 'Private browser for Android', 'Anonymous Atlas is a private browser for Android with no ads, no account and no analytics. It blocks trackers, collapses empty ad space and reduces fingerprinting.', '', '', '', home).replace('<div class="eyebrow"></div>\n<h1></h1>\n<div class="underline" aria-hidden="true"></div>\n<p class="lede"></p>\n', '')

# ---------------------------------------------------------------- guide
g = ''
g += card('The screen', '<p>The top bar has three parts: the blue <b>number</b> (the page report), the <b>address bar</b> and the <b>More</b> key (three dots). The bar at the bottom has four places: <b>Page</b>, <b>Tabs</b>, <b>Private</b> and <b>Settings</b>.</p>' + dots([
    'The address bar opens a page when you type an address, and searches when you type words.',
    'The blue number adds the blocked ads and trackers to the collapsed spaces on this page.',
    'More has New tab, Add bookmark, Share page, Reload, Site controls, Bookmarks and Settings.']), 'screen')
g += card('Open a page', steps([
    'Tap the address bar and type an address or words.',
    'Tap Go on the keyboard.',
    'A page with an address that starts with http (not https) shows a <b>Not encrypted</b> sheet. Tap <b>Go back</b> or <b>Open anyway</b>.']) + '<p>Anonymous Atlas removes link tags such as utm_source and fbclid from the address before it opens the page. The report counts them as <b>link tags removed</b>.</p>', 'open')
g += card('The page report', '<p>Tap the blue number. The sheet shows the verdict first, then four counts: trackers, ads, link tags removed and spaces collapsed. It also lists what stays open on the page. These are network timing, the real screen density, time zone, language and fonts, the WebView version, and Google parts such as crash reports and Safe Browsing.</p><p>Tap <b>Site controls</b> to change one site. Tap <b>Reload</b> to load the page again.</p>', 'report')
g += card('Site controls', '<p>These switches apply to one site, such as example.com. Subdomains share the setting. Each switch has a <b>What is…?</b> row with a <b>?</b> key. Tap it to read what the switch does.</p>' + dots([
    '<b>Block ads and trackers</b>: on by default. Turn it off if a site breaks.',
    '<b>Collapse empty ad space</b>: on by default. Turn it off to see the blocked spaces.',
    '<b>Letterbox the screen</b>: on by default. Turn it off if a page looks wrong.',
    '<b>Fingerprint noise</b>: on by default. Turn it off if a drawing tool shows wrong pixels.',
    '<b>Allow WebGL on this site</b>: off by default. Turn it on for a map or a game.',
    '<b>Allow Web Audio on this site</b>: off by default. Turn it on for a sound tool.']) + '<p>Tap <b>Reset this site</b> to put every switch back. The change applies when the page loads again.</p>', 'site')
g += card('Strict mode', '<p>Strict mode is on for every site and for every user. It is free. Open Settings, then <b>Strict mode</b> to read what it does. You cannot turn it off for the whole browser. You can loosen one feature for one site in Site controls.</p><p>Camera, microphone and location are never available. The app does not hold these permissions. It denies every request from a site with no prompt. Video calls and map location do not work in Anonymous Atlas.</p>', 'strict')
g += card('Unique defense (optional, paid)', '<p>Without it, every site sees the same common look and your real canvas pixels. With it, each site sees its own look, picked from your phone and a local secret: the phone model and Android version in the user agent and the client hints, a Chrome version a little behind the real one, the device facts and a small change in canvas pixels. Visit a site again and it sees the same look. Visit another site and it sees a different one.</p>' + dots([
    'Open Settings, then <b>Unique defense</b>. Choose <b>Get it for a month</b> or <b>Buy once</b>. Google Play takes the payment.',
    'Tap <b>Make new looks</b> to give every site a fresh look.',
    'In Site controls, the switch <b>Fingerprint noise</b> turns the unique look off for one site. Turn it off if a date picker or a drawing tool looks wrong.',
    'The language and the screen density stay real, because the web page and its request headers must agree.']) + '<p>The subscription renews every month and you cancel it in Google Play. The one time purchase is yours for good. Tap <b>Restore purchase</b> on a new phone. It is not Tor and it cannot make you anonymous.</p>', 'unique')
g += card('Tabs and bookmarks', dots([
    'Open the menu (three dots at the top right), then <b>Tabs</b>, to see every tab. Tap a tab to open it. Tap the cross to close it. Tap <b>New tab</b> to add one. You can keep 12 tabs.',
    'Open the menu, then <b>Add bookmark</b> on an https page. Open the menu, then <b>Bookmarks</b> to see them. Tap the bin to remove one.',
    'Open tabs and bookmarks are kept on your phone, sealed with the Android Keystore. The private session keeps neither.']), 'tabs')
g += card('Private session', steps([
    'Open the menu, then <b>Private session</b>. A tinted bar shows that you are in a private session.',
    'Browse. It has its own tabs, cookies and storage. It keeps no bookmarks and no saved tabs. Downloads are off.',
    'Tap the grey bin at the top left. One tap destroys the session: it closes every private tab and removes cookies, storage and cache.']) + '<p>Deletion can finish a moment later. The private session does not promise that no trace is left.</p>', 'private')
g += card('Settings', '<table><thead><tr><th>Row</th><th>What it does</th></tr></thead><tbody>' + ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in [
    ('Look', 'Follow the phone, Light, Dark or Black'),
    ('Language', 'Opens the Android page for the app language (Android 13 and newer)'),
    ('Strict mode', 'What strict mode does, and the three things that are never available'),
    ('Search engine', 'DuckDuckGo, Startpage, Brave Search, Mojeek or Ecosia'),
    ('Filters', 'See the built in hosts, block your own, allow one that breaks a page'),
    ('Cookie notices', 'Reject all (default), hide only, or leave alone. The same switch hides open the app prompts'),
    ('Unique defense (paid)', 'A different look on every site'),
    ('Tor through Orbot (paid)', 'A guided setup that sends every page through Tor'),
    ('Safe Browsing', 'Turn Google Safe Browsing on or off'),
    ('Private session', 'What the private session keeps and removes, and a key to open one'),
    ('WebView check', 'The WebView provider, its version, and whether it is new enough'),
    ('Privacy', 'The promises, every permission and what is outside our control'),
    ('Help', 'This guide, the bug report form and the privacy policy'),
    ('About Anonymous Atlas', 'Version, a coffee link and credits')]) + '</tbody></table>', 'settings')
g += card('Tor through Orbot', steps([
    'Open <b>Settings</b>, then <b>Tor through Orbot</b>. The page lists four steps and ticks each one that the phone can read.',
    '<b>Install Orbot</b>, the free Tor app from The Tor Project (Google Play or F-Droid). The key opens its store page.',
    '<b>Start Orbot</b>. Open it and press Start. Use its normal mode: Atlas talks to its local proxy, so no VPN is needed. The step turns green when the proxy answers on port 9050 or 9150.',
    'Turn on <b>Send pages through Tor</b>. This switch is part of the paid unlock.',
    'Tap <b>Check the connection</b>. Atlas asks check.torproject.org, through the proxy, if you arrive through Tor, and shows the exit address.']) + '<p>With Tor on, every page goes through Tor and the page look stays strict. If Orbot stops, pages do not load: nothing goes out directly. Downloads and Safe Browsing are off while Tor is on, because they would not go through Tor. Any app that opens a local SOCKS5 proxy on port 9050 or 9150 works too (InviZible Pro, Tor in Termux): pick the port under <b>Proxy port</b>. It is not the Tor Browser. Use that when you need the strongest anonymity.</p>', 'tor')
g += card('Swipe to go back', '<p>Swipe from the left third of the screen to the right to go back. Swipe from the right third to the left to go forward. A short or slow swipe does nothing, and a swipe that starts in the middle is left to the page.</p>', 'swipe')
g += card('Make it your default browser', steps([
    'Open Android Settings, then <b>Apps</b>, then <b>Default apps</b>.',
    'Tap <b>Browser app</b>. The name can differ on your phone.',
    'Choose <b>Anonymous Atlas</b>. Links from other apps then open in it.']), 'default')
pages['guide'] = page('guide', 'Guide', 'The Anonymous Atlas guide: the page report, site controls, strict mode, tabs, bookmarks and the private session.', 'guide', 'Guide', 'Every screen of Anonymous Atlas, in order.', g)

# ---------------------------------------------------------------- cookbook
r = ''
recipes = [
    ('See what was blocked on a page', ['Open the page.', 'Tap the blue number at the top left.', 'Read the verdict and the four counts.']),
    ('Show the blocked ad spaces for one site', ['Tap the blue number, then <b>Site controls</b>.', 'Turn off <b>Collapse empty ad space</b>.', 'Go back and tap <b>Reload</b> in More.']),
    ('Fix a page that looks narrow or wrong', ['Tap the blue number, then <b>Site controls</b>.', 'Turn off <b>Letterbox the screen</b>.', 'Reload the page.']),
    ('Use a map or a 3D page', ['Tap the blue number, then <b>Site controls</b>.', 'Turn on <b>Allow WebGL on this site</b>.', 'Reload the page. Map location still does not work, by design.']),
    ('Use a sound tool or a web synth', ['Tap the blue number, then <b>Site controls</b>.', 'Turn on <b>Allow Web Audio on this site</b>.', 'Reload the page. Plain audio and video play without this switch.']),
    ('Let a site load its ads and trackers', ['Tap the blue number, then <b>Site controls</b>.', 'Turn off <b>Block ads and trackers</b>.', 'Reload the page. Use this only for a site that breaks without it.']),
    ('Turn on the unique defense', ['Tap <b>Settings</b>, then <b>Unique defense</b>.', 'Tap <b>Get it for a month</b> or <b>Buy once</b>.', 'Confirm in Google Play. The page reloads with its own look.']),
    ('Give every site a fresh look', ['Tap <b>Settings</b>, then <b>Unique defense</b>.', 'Tap <b>Make new looks</b>.']),
    ('Restore a purchase on a new phone', ['Tap <b>Settings</b>, then <b>Unique defense</b>.', 'Tap <b>Restore purchase</b>.']),
    ('Change the search engine', ['Tap <b>Settings</b>, then <b>Search engine</b>.', 'Tap the one you want.']),
    ('Switch to the Black look', ['Tap <b>Settings</b>, then <b>Look</b>.', 'Tap <b>Black</b>.']),
    ('Send every page through Tor', ['Tap <b>Settings</b>, then <b>Tor through Orbot</b>.', 'Follow the four steps: install Orbot, start it, turn on <b>Send pages through Tor</b>, then <b>Check the connection</b>.']),
    ('Browse in a private session', ['Open the menu, then <b>Private session</b>.', 'Browse.', 'Tap the grey bin at the top left when you finish. One tap destroys the session.']),
    ('Save a page for later', ['Open an https page.', 'Tap the three dots, then <b>Add bookmark</b>.', 'To open it later, tap the three dots, then <b>Bookmarks</b>.']),
    ('Download a file', ['Tap the file link on an https page.', 'Tap <b>Download</b> on the sheet.', 'Find the file in your Downloads folder.']),
    ('Turn off Google Safe Browsing', ['Tap <b>Settings</b>, then <b>Safe Browsing</b>.', 'Turn the switch off. New tabs follow the change.']),
    ('Check that your WebView is safe', ['Tap <b>Settings</b>, then <b>WebView check</b>.', 'Read the version and the status. If it needs an update, tap <b>Open Google Play</b>.']),
    ('Make Anonymous Atlas the browser for links', ['Open Android Settings, then <b>Apps</b>, then <b>Default apps</b>.', 'Tap <b>Browser app</b> and choose <b>Anonymous Atlas</b>.']),
]
for h, st in recipes:
    r += card(h, steps(st))
pages['cookbook'] = page('cookbook', 'Cookbook', 'Short recipes for Anonymous Atlas, a few taps each: site controls, private session, bookmarks, search engine and more.', 'cookbook', 'Cookbook', 'Short recipes, a few taps each. Every path uses the names that you see in the app.', r)

# ---------------------------------------------------------------- fixes
f = ''
fixes = [
    ('A page looks narrow or has black bars', 'Letterboxing shows the page in a common screen size. This hides your real screen size from sites.', ['Tap the blue number, then <b>Site controls</b>.', 'Turn off <b>Letterbox the screen</b> for that site.']),
    ('A map, a game or a 3D page shows nothing', 'Strict mode turns WebGL off.', ['Tap the blue number, then <b>Site controls</b>.', 'Turn on <b>Allow WebGL on this site</b>, then reload.']),
    ('A sound tool is silent or stops', 'Strict mode turns Web Audio off. Plain audio and video are not affected.', ['Open <b>Site controls</b> for that site.', 'Turn on <b>Allow Web Audio on this site</b>, then reload.']),
    ('A video call does not start, or a map cannot find me', 'Anonymous Atlas never offers camera, microphone or location. This is on purpose, and no switch turns it on.', ['Use another browser or the site\'s own app for calls and location.']),
    ('A page or a part of it is missing', 'A blocked tracker or ad host may hold a part that the site needs.', ['Open <b>Site controls</b> for that site.', 'Turn off <b>Block ads and trackers</b>, then reload.', 'Tell us the site in a bug report so that we can fix the list.']),
    ('A drawing or photo tool shows wrong pixels', 'Fingerprint noise changes a few canvas pixels, the same few for one site.', ['Open <b>Site controls</b> for that site.', 'Turn off <b>Fingerprint noise</b>, then reload.']),
    ('The app says Update Android System WebView', 'Anonymous Atlas shows pages with Android System WebView. Yours is missing, turned off or too old to be safe.', ['Tap <b>Open Google Play</b> and update Android System WebView (or Android System WebView Beta, Chrome or the provider shown in Settings, WebView check).', 'Tap <b>Check again</b>.']),
    ('This connection is not secure', 'The site\'s certificate did not check out, so the app stopped. It has no one tap bypass.', ['Check the date and time of your phone.', 'Try another network.', 'If it keeps happening, the site is at fault. Do not enter a password.']),
    ('A download does not start', 'Only secure (https) downloads work. Downloads are off in a private session.', ['Open the page in a normal tab and tap the link again.', 'Allow Downloads for the Android download manager if your phone asks.']),
    ('The page stopped or went white', 'The page ran out of memory or its WebView process crashed.', ['Tap the three dots, then <b>Reload</b>.', 'Close other tabs. You can keep 12 tabs, and fewer is lighter.']),
    ('The app opened with no tabs', 'After three crashes in a row, the app starts bare. Your bookmarks are kept.', ['Open your bookmarks from the home page or More.', 'Report the crash with the steps that led to it.']),
    ('The unique defense says Off after I paid', 'Play can take a minute to confirm a payment, or you are on a different Google account.', ['Tap <b>Settings</b>, then <b>Unique defense</b>, then <b>Restore purchase</b>.', 'Check that the Google account in Google Play is the one that paid.']),
    ('A date picker or a drawing tool looks wrong with the unique defense', 'The unique look changes a few canvas pixels for that site.', ['Tap the blue number, then <b>Site controls</b>.', 'Turn off <b>Fingerprint noise</b> for that site, then reload.']),
    ('A link from another app opens in another browser', 'Anonymous Atlas is not your default browser.', ['Open Android Settings, then <b>Apps</b>, then <b>Default apps</b>.', 'Tap <b>Browser app</b> and choose <b>Anonymous Atlas</b>.']),
]
for h, why, st in fixes:
    f += card(h, f'<p><b>Why:</b> {why}</p>' + steps(st))
pages['runbook'] = page('runbook', 'Fixes', 'Fixes for Anonymous Atlas: a page that looks wrong, a missing map, silent audio, WebView updates, downloads and more.', 'fixes', 'Fixes', 'Use this page when something goes wrong. Each fix shows the symptom, why it happens and what to tap.', f)

# ---------------------------------------------------------------- faq
q = [
    ('Is Anonymous Atlas anonymous?', 'No. It reduces tracking and fingerprinting. It does not hide your IP address and it is not Tor. The name is a brand. For strong anonymity use Tor Browser.'),
    ('Is it free?', 'Yes. It has no ads and no account. One optional extra, the unique defense, costs 0.99 a month or 19.99 once. Everything else is free.'),
    ('What does the unique defense do?', 'It gives each site its own look: a different phone model, Android version, Chrome version, device facts and canvas pixels. The same site always sees the same look. Different sites see different ones, so they cannot match you.'),
    ('Can I cancel the subscription?', 'Yes. Open Google Play, then Payments and subscriptions, then Subscriptions. The one time purchase has nothing to cancel.'),
    ('What does it collect?', 'Nothing. It has no server and no analytics. Everything it keeps is on your phone. Read the <a href="privacy.html">privacy policy</a>.'),
    ('Why can I not use my camera, microphone or location?', 'The app never offers them. A site cannot ask, and no switch turns them on. This protects you from sites that read them. Video calls and map location do not work.'),
    ('Which engine shows the pages?', 'Android System WebView, the same part that many apps use. Google Play updates it. The app needs a recent version and tells you when it is too old.'),
    ('Does Google see what I open?', 'Google Safe Browsing runs inside WebView and can see which pages are checked. You can turn it off in Settings, then Safe Browsing. Android System WebView can also send usage statistics and crash reports to Google, but only if you share usage and diagnostics with Google in Android settings. Google says they hold no web addresses. The app turns the statistics off for itself and cannot turn the crash reports off.'),
    ('What does the blue number mean?', 'It is the number of blocked ads and trackers plus the empty spaces collapsed on this page. Tap it for the report.'),
    ('Why does a page look narrow?', 'Letterboxing shows every page in a common size, so a site cannot read your real screen size. Turn it off for one site in Site controls.'),
    ('Does the private session leave no trace?', 'It does not promise that. It runs in its own process, keeps no bookmarks or saved tabs, and the Erase key removes cookies, storage and cache. Deletion can finish a moment later.'),
    ('Does it have extensions or sync?', 'No. There is no account, so there is no sync.'),
    ('Why are there no passwords saved?', 'Anonymous Atlas stores no form values. Use the Android password manager and passkeys.'),
    ('Which Android versions work?', 'Android 10 and newer.'),
    ('How do I report a bug or ask for a feature?', 'Use the <a href="report.html">report page</a>, or write to support@zanoski.com.'),
]
fq = ''.join(card(a, f'<p>{b}</p>') for a, b in q)
pages['faq'] = page('faq', 'Questions', 'Answers about Anonymous Atlas: is it anonymous, what it collects, why camera and location are off, WebView and the private session.', 'faq', 'Questions', 'Short answers about what Anonymous Atlas does and what it keeps.', fq)

# ---------------------------------------------------------------- report
rep = card('Before you report', dots(['Update Anonymous Atlas in Google Play. The bug may be fixed.', 'Read <a href="runbook.html">Fixes</a>. Many problems have a one tap answer.', 'Update Android System WebView. Many page problems come from an old one.']))
rep += card('Report a bug or ask for a feature', f'<p><a class="btn" href="{ISSUES}/new?template=bug_report.yml">Report a bug</a> <a class="btn ghost" href="{ISSUES}/new?template=feature_request.yml">Ask for a feature</a></p><p>Issues on GitHub are public. Crop or cover anything private in a screenshot, and do not paste addresses that you want to keep to yourself. If you would rather not use GitHub, write to <a href="mailto:support@zanoski.com">support@zanoski.com</a>.</p>')
rep += card('What to include', dots(['The app version: Settings, then About Anonymous Atlas.', 'The WebView version: Settings, then WebView check.', 'Your phone model and Android version.', 'The screen, and the site if one page looks wrong.', 'What you tapped, what you expected and what happened.']))
pages['report'] = page('report', 'Report a bug', 'How to report a bug or ask for a feature in Anonymous Atlas, and what to include.', 'report', 'Report a bug', 'Tell us what happened. A few details help us find the cause.', rep)

# ---------------------------------------------------------------- changelog
cl = card('1.2', '<p>Unique defense and fixes.</p>' + dots(['Optional unique defense: a different look on every site (phone model, Android version, Chrome version, device facts, canvas pixels), 0.99 a month or 19.99 once', 'Pages that are not encrypted now open after you agree', 'Empty space removal keeps real text and also removes a box that holds only an Advertisement label', 'One tab loads at a start, failed pages show their address, links open the tab they already have', 'The private session hides itself in recents']), '1-2')
cl += card('1.0', '<p>First release.</p>' + dots([
    'A private browser on Android System WebView, with tabs, bookmarks and downloads',
    'Strict mode on for every site: letterboxing, no WebGL, no Web Audio, no WebRTC, no sensors, common device facts, stable canvas noise',
    'Local blocking of known ad and tracker hosts, link tag removal and empty space collapse',
    'Camera, microphone and location are never offered and are denied with no prompt',
    'Site controls with help rows and pictures',
    'An erasable private session in its own process',
    'Google Safe Browsing on by default, with a switch',
    'Light, Dark and Black looks, and five search engines']))
pages['changelog'] = page('changelog', 'What is new', 'Every released version of Anonymous Atlas, newest first.', 'changelog', 'What is new', 'Every released version is listed here, newest first.', cl)

# ---------------------------------------------------------------- privacy
pv = card('This policy is for', '<p>The Android app <b>Anonymous Private Web Browser</b> on Google Play. On your phone its name is <b>Anon Web</b>, and inside the app and in this guide it is also called Anonymous Atlas. The package is com.zanoshky.anonymousatlas. The developer is <b>Zanoshky</b>, which is Marko Zanoski.</p>', 'app')
pv += card('Promises', dots([
    'Anon Web collects no data about you and shares no data about you.',
    'The app sends nothing about you or your phone to us. We have no server.',
    'The app has no accounts and no sign in.',
    'The app shows no ads and uses no advertising identifiers.',
    'We put no analytics, no crash reporting and no tracking in the app.',
    'The app has no AI service.',
    'The app does not sell data, because we do not collect any.']))
pv += card('What stays on your phone', '<p>These things stay on your phone and nowhere else:</p>' + dots([
    'your settings, and the switches and the text size that you set for each site',
    'your bookmarks and the addresses of your open tabs',
    'your own block and allow rules, and the filter lists that you load',
    'a local secret that the app uses to make a different small change for each site',
    'a count of what the app has blocked',
    'a sealed copy of the answer from Google Play about your purchase']) + '<p>The app seals the bookmarks, the tab addresses, your rules and the secret with the Android Keystore. The app turns Android backup off, so none of this goes to a cloud backup or a new phone.</p><p>The private session keeps no bookmarks and no tab addresses. It uses a new secret every time. When you destroy it, the app removes its cookies, storage and cache.</p><p>The app does not keep a history of pages.</p>')
pv += card('What the address bar uses', '<p>The address bar can finish what you type. All of this happens on your phone. The app sends nothing while you type. It looks in a list of popular sites that is part of the app, in your bookmarks and in your open tabs. It reads the country code of your mobile network and SIM card, and the languages of your phone, only to put the sites of your country first. This needs no permission, and it does not leave your phone.</p><p><b>Remember sites I type</b> is off until you turn it on. When it is on, the app keeps the names of the sites that you open from the address bar and how often, 200 at most, sealed on your phone. It never keeps the page, the time or your searches, and a private session adds nothing. You can forget one site or all of them. When you turn it off, the app erases the list. You control all of this in Settings, then Address bar.</p>', 'typing')
pv += card('Who the app talks to', '<p>Anon Web talks to these places, and to nobody else:</p>' + dots([
    '<b>The sites that you open.</b> It sends your requests to those sites like any browser. They see your IP address.',
    '<b>The search engine that you pick</b>, when you search. The app has no deal with any search engine.',
    '<b>The makers of filter lists</b>, when a list is loaded or refreshed. The next part explains it.',
    '<b>Google Play</b>, for a purchase, for app updates and for the rating card.',
    '<b>check.torproject.org</b>, when you tap <b>Check the connection</b> on the Tor page.']) + '<p>The app shows pages with <b>Android System WebView</b>, a Google component that Google Play updates. Two things in it are outside our control:</p>' + dots([
    '<b>Google Safe Browsing</b> checks pages against a list of harmful pages. Google can see which pages are checked. The app has it on by default. Turn it off in Settings, then Safe Browsing.',
    '<b>WebView usage statistics and crash reports.</b> Android System WebView sends these to Google only for people who share usage and diagnostics with Google in Android settings. Google says they contain system information, feature usage, performance and memory use, and no web addresses, and that each report carries a random token that is not shared between apps. The app turns the usage statistics off for itself. It cannot turn the crash reports off.']), 'talks')
pv += card('Filter lists', '<p>The built in filter lists are part of the app and need no download. The app downloads a list only in these cases:</p>' + dots([
    'You refresh a list by hand.',
    'You load another list, or a list by your own link (Pro).',
    'You turn on the daily refresh (Pro). It is off until you turn it on, and you choose the network it may use.']) + '<p>The app then asks the server of the maker of each list for the file. That server sees your IP address, the name of the list and the words AnonWeb-lists, which every copy of the app sends. The app sends nothing about you and nothing about the pages that you open. In Settings, Filters, Filter lists, tap a list to see the server that it comes from. When Tor is on, these requests go through Tor. Each server works under the privacy policy of its owner.</p>', 'lists')
pv += card('Tor through Orbot', '<p>This part is optional and belongs to Pro. When you turn it on, the app sends page traffic to a Tor proxy that runs on your own phone (Orbot or a similar app). The app does not run Tor itself and sees no traffic that Orbot carries. When you tap <b>Check the connection</b>, the app asks check.torproject.org one question through that proxy. It does not send that question at any other time.</p>')
pv += card('Permissions', '<p>Here is every permission that Anon Web has, and why.</p>' + dots([
    '<b>Internet.</b> To load the pages that you open and the filter lists that you ask for.',
    '<b>Network state.</b> To know if the phone is online. It comes with the Google Play library.',
    '<b>Google Play billing.</b> To buy Pro and to check that it is active.']) + '<p>The app does <b>not</b> hold the camera, the microphone or the location permission. A site that asks for them is denied at once, with no prompt. The app asks for no storage permission. Downloads go through the Android download manager. Uploads use the Android file picker.</p>', 'permissions')
pv += card('Payments', '<p>Pro is optional. You can take it as a monthly subscription or pay once. Google Play takes the payment and holds the purchase under its own privacy policy. We receive no card details and no personal data. The app asks Google Play only whether the purchase is active, and keeps a sealed copy of the answer on your phone so that it works offline. The Google Play billing library in the app is made by Google, and it can send Google technical data about how billing works. It knows nothing about the pages that you open.</p>')
pv += card('This guide', '<p>This guide uses no cookies, no analytics and no outside fonts or scripts. GitHub Pages hosts it. GitHub Pages keeps short server logs to run and protect the service. It handles these logs under its own privacy policy.</p>')
pv += card('Children', '<p>Anon Web is for people 18 and over. It is not directed at children. It collects no personal data from anyone, of any age.</p>')
pv += card('Delete your data', '<p>Everything that Anon Web keeps is on your phone. If you clear the app\'s storage in Android settings, this removes all of it. If you uninstall the app, this also removes all of it. Files that you downloaded stay in your Downloads folder until you delete them. There is nothing on our side to delete.</p>')
pv += card('Changes', '<p>If this policy changes, we will post the new version on this page with a new effective date. On 22 December 2026 we named the filter list servers, the address bar and every permission.</p>')
pv += card('Contact', '<p>Zanoshky, Marko Zanoski. Questions about privacy: support@zanoski.com (<a href="mailto:support@zanoski.com">write an email</a>)</p>')
pages['privacy'] = page('privacy', 'Privacy policy', 'The privacy policy of Anonymous Private Web Browser (Anon Web) by Zanoshky. No data about you is collected or shared. Every permission and every server the app talks to is named.', 'privacy', 'Privacy policy', 'Anon Web collects no data about you and shares none. It has no server of its own.', pv, '\n<p class="lede">Effective 22 December 2026</p>')

# ---------------------------------------------------------------- terms
tm = card('Who makes it', '<p>Marko Zanoski (developer name Zanoshky) makes the Android app Anonymous Private Web Browser, called Anon Web on your phone and Anonymous Atlas in this guide. You can write to support@zanoski.com.</p>')
tm += card('Using the app', dots([
    'The app is free to use. It has no ads and no account.',
    'You may use it for any lawful purpose. You are responsible for what you open and download.',
    'The app reduces tracking and fingerprinting. It does not make you anonymous. It does not hide your IP address. It is not Tor. Do not rely on it where your safety depends on anonymity.',
    'Blocking can make a page look wrong or stop it working. Site controls let you loosen one site.',
    'The filter lists are made by other people and have their own licences. We do not control what they block.',
    'The app shows pages with Android System WebView. You need a recent version for the app to browse.',
    'Pro is optional: a monthly subscription, or one payment for good, paid through Google Play. The price is on the Pro page before you pay. A subscription renews every month until you cancel it in Google Play. Refunds follow the Google Play rules.',
    'The private session does not promise that no trace is left.']))
tm += card('No warranty', '<p>The app is provided as it is, without a warranty. To the extent that the law allows, Marko Zanoski is not liable for any loss that comes from using the app. Your legal rights as a consumer stay as they are.</p>')
tm += card('Rights', '<p>The app is proprietary. The text and images of this guide are under CC BY 4.0. Names of other products belong to their owners. The app is not affiliated with Google, Mozilla, Brave or Tor.</p>')
tm += card('Changes', '<p>If these terms change, we will post the new version on this page with a new effective date.</p>')
pages['terms'] = page('terms', 'Terms and conditions', 'The terms for using Anonymous Private Web Browser (Anon Web): it reduces tracking, it does not make you anonymous, and blocking can change how a page looks.', 'terms', 'Terms and conditions', 'It reduces tracking. It does not make you anonymous.', tm, '\n<p class="lede">Effective 22 December 2026</p>')

bad = []
for name, html in pages.items():
    text = re.sub(r'<[^>]+>', ' ', html)
    for m in re.finditer(r'[—–]| - ', text):
        bad.append((name, text[max(0, m.start() - 30):m.end() + 30]))
    open(os.path.join(ROOT, name + '.html'), 'w').write(html)
if bad:
    print('DASHES FOUND', bad[:10]); sys.exit(1)
print('built', len(pages), 'pages')
