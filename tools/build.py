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
    caps = ['A page', 'The page report', 'Permissions', 'Filter lists', 'The address bar', 'Private session']
    strip = '<div class="strip" role="list">' + ''.join(
        f'<figure role="listitem"><img src="img/{f}" width="270" height="540" alt="{caps[n]}, a screen of the real app"><figcaption>{caps[n]}</figcaption></figure>'
        for n, f in enumerate(SHOTS)) + '</div>\n<p class="small">The screens above come from the real app.</p>\n'
home = f'''<section class="hero">
<img class="icon" src="img/icon-192.png" alt="" width="96" height="96">
<div class="eyebrow">user guide</div>
<h1>Anonymous Atlas</h1>
<div class="underline" aria-hidden="true"></div>
<p class="lede">Anonymous Atlas is a private browser for Android. It has no ads, no account and no analytics. It blocks known ads and trackers, collapses the empty space they leave, and reduces fingerprinting on every site. A site can never use your camera, microphone or location. It reduces tracking. It is not Tor, it does not hide your IP address, and it cannot make you anonymous.</p>
<p class="actions"><a class="btn" href="{PLAY}">Get it on Google Play</a> <a class="btn ghost" href="guide.html">Read the guide</a> <a class="btn ghost" href="report.html">Report a bug</a></p>
</section>
{strip}
'''
home += card('The name', '<p>On the phone the app is called <b>Anon Web</b>. In Google Play it is called <b>Anonymous Private Web Browser</b>. This guide calls it Anonymous Atlas. It is the same app.</p>', 'name')
home += card('Quick start', steps([
    'Install the app from Google Play. It runs on Android 10 or newer and needs Android System WebView.',
    'Open it. Type an address or a search in the bar at the top. The bar finishes a known address in grey. Tap Go on the keyboard.',
    'Look at the blue number at the top left. It counts the ads, trackers and empty spaces removed on the page. Tap it for the page report.',
    'To change one thing for one site, open the menu (three dots), then <b>Site controls</b>.',
    'To browse in a session that you can erase, open the menu, then <b>Private session</b>.']), 'start')
home += card('What it does', '<div class="two"><div><h3>Always on</h3>' + dots([
    'Blocks known ad and tracker hosts before they connect',
    'Collapses the empty boxes that blocked ads leave',
    'Removes link tags such as utm_source and fbclid',
    'Shows pages in a common screen size (letterboxing)',
    'Turns off WebGL, Web Audio, WebRTC and device sensors',
    'Never offers camera, microphone or location, with no prompt',
    'Rejects cookie notices for you, or hides them',
    'Blocks pages that are not encrypted until you agree',
    'Finishes the addresses you type, using only your phone']) + '</div><div><h3>Your choice</h3>' + dots([
    'Filters: take a filter list out, put it back, refresh it by hand, and add your own rules',
    'Loosen one feature, or change the text size, for one site in Site controls',
    'Find in page, and a long press on links and images',
    'Pick the search engine, and turn on Safe search',
    'Block adult sites',
    'Turn Google Safe Browsing off',
    'Bookmarks and open tabs, sealed on your phone',
    'An erasable private session in its own process',
    'Light, Dark or Black look',
    'Pro: an identity of its own on every site, Tor through Orbot, and an anonymous session that loads pages through Tor or not at all']) + '</div></div>', 'does')
home += card('Free, with an optional Pro', '<p>Anonymous Atlas is free. It has no ads and no account. Blocking with the built in filter lists, strict mode, site controls, the private session and your own rules are free for everyone.</p><p><b>Pro</b> is optional. It gives every site an identity of its own, Tor through Orbot, the anonymous session, more filter lists, lists by link, Refresh all, the daily refresh and the search in the lists. You can pay by the month or once. Pay in Google Play, no account. The price is on the Pro page in Settings.</p>', 'free')
home += card('What it cannot do', '<p>Android WebView is a page drawing part. It is not a full browser engine, so some limits are permanent. Anonymous Atlas does not hide your IP address. It does not stop every tracker or every fingerprint. It cannot make a private session leave no trace. The page report lists what stays open on each page. Tor through Orbot sends pages through Tor, but it is not the Tor Browser. For strong anonymity use Tor Browser.</p>', 'limits')
home += card('The guide', '''<table><thead><tr><th>Page</th><th>What is in it</th></tr></thead><tbody>
<tr><td><a href="guide.html">Guide</a></td><td>Every screen, in order</td></tr>
<tr><td><a href="cookbook.html">Cookbook</a></td><td>Short recipes, a few taps each</td></tr>
<tr><td><a href="runbook.html">Fixes</a></td><td>Use it when something goes wrong. It shows the symptom, the cause and what to tap.</td></tr>
<tr><td><a href="faq.html">FAQ</a></td><td>Short answers</td></tr>
<tr><td><a href="report.html">Report a bug</a></td><td>What to include and where to send it</td></tr>
<tr><td><a href="changelog.html">What is new</a></td><td>What changed in each version</td></tr>
</tbody></table>''', 'pages')
pages['index'] = page('index', 'Private browser for Android', 'Anonymous Atlas is a private browser for Android with no ads, no account and no analytics. It blocks trackers, collapses empty ad space and reduces fingerprinting.', '', '', '', home).replace('<div class="eyebrow"></div>\n<h1></h1>\n<div class="underline" aria-hidden="true"></div>\n<p class="lede"></p>\n', '')

# ---------------------------------------------------------------- guide
g = ''
g += card('The screen', '<p>The top bar has three parts: the blue <b>number</b> (the page report), the <b>address bar</b> and the <b>More</b> key (three dots). Nothing sits under the page: it has the whole screen below the top bar.</p>' + dots([
    'The address bar opens a page when you type an address, and searches when you type words.',
    'The blue number adds the blocked ads and trackers to the collapsed spaces on this page.',
    'The menu (three dots) has New tab, Tabs, Add bookmark, Share page, Reload, Find in page, Site controls, Bookmarks, Private session, Anonymous session and Settings. The rows that belong to a page show only when a page is open. Add bookmark and Share page need an https page.',
    'In a private session the top left key is a grey bin, and the menu has Page report and Erase private session. An anonymous session has the same bin.']), 'screen')
g += card('Open a page', steps([
    'Tap the address bar and type an address or words.',
    'Tap Go on the keyboard.',
    'A page with an address that starts with http (not https) shows a <b>Not encrypted</b> sheet. Tap <b>Go back</b> or <b>Open anyway</b>.']) + '<p>Anonymous Atlas removes link tags such as utm_source and fbclid from the address before it opens the page. The report counts them as <b>link tags removed</b>.</p>', 'open')
g += card('The address bar finishes what you type', '<p>Type 9g and the rest of an address, such as 9gag.com, follows in grey. This happens on your phone. Nothing is sent while you type.</p>' + steps([
    'Type the first letters of a site.',
    'Tap <b>Go</b> to open the grey address. Tap the grey part, or press Tab or the right arrow, to keep it and type on.',
    'Delete a letter and the grey part goes away. <b>Go</b> then searches for what you typed.',
    'Up to three sites show below the bar. The last row always searches for exactly what you typed.']) + '<p>It finds a whole site from a list inside the app, with the sites of your country and your languages first. Adult and gambling sites are left out. It also finds your bookmarks and your open tabs. A private session uses the list inside the app only.</p><p>Open <b>Settings</b>, then <b>Address bar</b> to change it:</p>' + dots([
    '<b>Finish what I type</b>: the switch for all of it.',
    '<b>Popular sites</b>: the list inside the app.',
    '<b>My bookmarks and open tabs</b>: your own pages.',
    '<b>Remember sites I type</b>: off by default. When it is on, the app keeps only the names of the sites that you open from the address bar, and how often, sealed on your phone. Never the page, the time or your searches. Turn it off and the list is erased.',
    '<b>Forget all</b>, and a bin next to each remembered site, remove what it learned.']), 'address')
g += card('Pull to reload and the bar that hides', dots([
    'Scroll down a page and the address bar slides away, so the page has more room. Scroll up, or drag down, and it comes back. At the top of a page it is always there.',
    'Pull down from the top of a page to reload it. A ring fills while you pull. Let go when it is full. A list inside a page keeps its own scroll and does not reload the page.']), 'pull')
g += card('Find in page', steps([
    'Open the menu, then <b>Find in page</b>. The find bar takes the place of the address bar.',
    'Type the word. The bar shows which match you are at and how many there are.',
    'Tap the arrows for the previous or the next match. Tap the cross to close.']), 'find')
g += card('Long press on links and images', '<p>Press and hold a link, an image, an email address or a phone number. A sheet opens. Press and hold plain text to select it, as in any browser.</p>' + dots([
    'A link: <b>Open in new tab</b>, <b>Open in private</b> (not while the Tor switch is on), <b>Open in anonymous session</b>, <b>Copy link</b> and <b>Share link</b>. The copy and the share leave out link tags such as utm_source.',
    'An image: <b>Save image</b>, <b>Open image in new tab</b>, <b>Copy image link</b> and <b>Share image link</b>. Saved images go to your Downloads folder. Saving is off in a private session.',
    'An email address or a phone number: <b>Open in another app</b>, and a key to copy it.']), 'press')
g += card('Pop-ups and pages that stop', '<p>The app draws these questions itself. A page cannot imitate them.</p>' + dots([
    'A page\'s own message opens as a sheet that names the site: <b>OK</b>, and <b>Cancel</b> when the page asks a question. A site that shows many in a row gets a key: <b>Stop this site\'s dialogs</b>.',
    'When you leave a page that wants to keep what you typed, the sheet asks <b>Leave this page?</b>. Tap <b>Leave</b> or <b>Stay</b>.',
    'A page that does not react to touch opens <b>This page is not responding</b>. Tap <b>Wait</b>, or <b>Stop page</b>. Stopping ends the page process, so your other tabs load again when you open them.',
    'A page that wants to open a link in another app asks first. Tap <b>Open</b> or <b>Stay here</b>.']), 'popups')
g += card('Full screen video', '<p>Tap the full screen key of a video. The phone turns to fit the video. Tap the video to show a thin line with how far it has played.</p>', 'video')
g += card('The page report', '<p>Tap the blue number. The sheet shows the verdict first, then four counts: trackers, ads, link tags removed and spaces collapsed. Under the counts, <b>What do these numbers mean?</b> opens to explain each one. <b>What stays open on this page?</b> lists what the app cannot hide: network timing, the real screen density, time zone, language and fonts, the WebView version, and Google parts such as crash reports and Safe Browsing.</p><p>Under <b>Blocked on this page</b> you see the hosts that got no connection, with how many requests each had. Tap <b>Allow</b> next to a host that a page needs, then reload.</p><p>Tap <b>Site controls</b> to change one site. Tap <b>Reload</b> to load the page again. In a private session the report sits in the menu, and there are no Site controls.</p>', 'report')
g += card('Site controls', '<p>Open the menu, then <b>Site controls</b>, or tap <b>Site controls</b> in the page report. These switches apply to one site, such as example.com. Subdomains share the setting. Each switch has a question row. Tap it to read what the switch does.</p>' + dots([
    '<b>Text size</b>: smaller or larger words for this site, from 85 to 200 percent. Pictures stay as they are. It counts on top of the text size of your phone and changes at once, with no reload. The app does not tell the site, but a site can measure its own text.',
    '<b>Block ads and trackers</b>: on by default. Turn it off if a site breaks.',
    '<b>Collapse empty ad space</b>: on by default. Turn it off to see the blocked spaces.',
    '<b>Letterbox the screen</b>: on by default. Turn it off if a page looks wrong.',
    '<b>Fingerprint noise</b>: part of <a href="#pro">Pro</a>. Without Pro the row shows a lock.',
    '<b>Allow WebGL on this site</b>: off by default. Turn it on for a map or a game.',
    '<b>Allow Web Audio on this site</b>: off by default. Turn it on for a sound tool.']) + '<p>Tap <b>Reset this site</b> to put every switch back. The page reloads with your change when you go back to it.</p>', 'site')
g += card('Strict mode', '<p>Strict mode is on for every site and for every user. It is free. Open Settings, then <b>Strict mode</b> to read what it does. You cannot turn it off for the whole browser. You can loosen one feature for one site in Site controls.</p><p>The switch <b>Use the whole window</b> is off by default. Off, the page gets a rounded size, so many phones look alike, and thin bars show around it. On, there are no bars, but the page sees the exact size of your window.</p><p>Camera, microphone and location are never available. The app does not hold these permissions. It denies every request from a site with no prompt. Video calls and map location do not work in Anonymous Atlas.</p>', 'strict')
g += card('Filters and filter lists', '<p>Open <b>Settings</b>, then <b>Filters</b>. A filter list is a file of rules that says which ad and tracker hosts and which page boxes to block. The ten built in lists come with the app and are free.</p>' + dots([
    'The top card tells when the lists were last refreshed and when the next refresh is.',
    'Three tiles show how many requests were blocked so far, how many hosts are blocked and how many page rules apply.',
    '<b>Filter lists</b> opens the lists. <b>Search the blocked hosts</b> finds one host in your loaded lists and lets you allow it (Pro). <b>Cookie notices</b> and <b>Adult sites</b> open their own pages.',
    '<b>Block more aggressively</b> also uses the address rules of the lists, so ads that a site serves itself are blocked too. A wanted file can be caught now and then.',
    '<b>Your rules</b>: type a host such as ads.example.com, then tap <b>Block</b> or <b>Allow</b>. A rule covers every address under its host. The bin removes a rule. Reload an open page to see a change.']) + '<h3>Filter lists</h3><p>Open <b>Settings</b>, <b>Filters</b>, then <b>Filter lists</b>. The lists are in groups. Each has a switch and a line that says how it stands.</p>' + dots([
    'Tap the switch to take a list out or put it back. Tap the list for a sheet: <b>Refresh this list</b>, <b>Take it out</b> or <b>Load this list</b>. Free covers the built in lists: take out, put back and refresh one by hand.',
    'A card at the top says how heavy the loaded lists are: <b>Light</b>, <b>Heavy</b> or <b>Too much</b>. A heavy set can break pages and uses more memory. Take a large list out if a page breaks.',
    '<b>Back to the built in set</b> undoes your choices.',
    'A refresh asks the maker of each list for new rules. Their servers see your address. With Tor on, the request goes through Tor. A list that does not answer keeps its old rules, and the page marks it.',
    'Pro adds more lists, by language and topic, <b>Add a list by link</b> (an https link to a list for uBlock Origin, AdGuard or Adblock Plus, or a hosts file), <b>Refresh all</b>, the <b>Daily refresh</b> and the search in the lists. A list that you added stays on the phone, unread, when Pro ends.',
    '<b>Daily refresh</b> is off until you choose a network: <b>Wi-Fi only</b>, <b>Wi-Fi and mobile data</b> (not while roaming) or <b>Any network</b>.']) + '<p>Each list belongs to its makers and has its own licence. The app keeps the rules it can apply exactly and leaves the rest out. Filter lists reduce ads and tracking. They cannot block everything.</p>', 'filters')
g += card('Cookie notices', '<p>Open <b>Settings</b>, then <b>Cookie notices</b>.</p>' + dots([
    '<b>Reject all</b> (default): presses the reject button of a cookie notice, or the one for only essential cookies. It never accepts all. A notice with no such button is hidden.',
    '<b>Hide only</b>: hides the notice and gives the page its scroll back.',
    '<b>Leave alone</b>: you answer every notice yourself.']) + '<p>It works for the common notice systems and for plain notices with a reject button. A few notices cannot be pressed by the app. The same switch hides the "open the app" prompts of some sites. Open pages change on the next load. A private session follows your choice from the moment it starts.</p>', 'cookies')
g += card('Safe search and adult sites', '<p>Open <b>Settings</b>, then <b>Safe search and adult sites</b>.</p>' + dots([
    '<b>Safe search</b>: Off, Moderate or Strict. The app asks your search engine to hide adult results when you search from the address bar. It works with DuckDuckGo, Startpage, Brave Search and Mojeek. Ecosia is not covered: set it on Ecosia itself. It only filters the results that the engine shows. It does not stop anyone from typing an address.',
    '<b>Block adult sites</b>: off by default. It blocks adult site names from a list inside the app, for pages and for what they load. A blocked address shows a note instead of the page. The list is not complete, and no list is. To allow one site, add it under <b>Your rules</b> on the Filters page.',
    '<b>I am 18 or older</b>: off by default. Turn it on only if you are 18 or older. The app then answers the age question of adult sites for you, on the sites that it knows and only where the button itself says 18. It never agrees to the terms of a site, and it does nothing where a site wants an ID or another check. A private session follows your choice from the moment it starts.']), 'family')
g += card('Pro', '<p>Pro is optional. Open <b>Settings</b>, then <b>Pro</b>.</p>' + dots([
    '<b>An identity for every site</b>: each site sees its own device model and screen size and its own small change in canvas pixels. On a tablet or an open foldable the identity is a tablet, so pages use the wide screen. Visit a site again and it sees the same identity. Visit another site and it sees a different one. The language and the screen density stay real, because the page and its request headers must agree.',
    '<b>Tor through Orbot</b>: a guided setup that sends every page through Tor.',
    '<b>Anonymous session</b>: a session that saves nothing and loads pages through Tor or not at all.',
    '<b>More filter lists</b>, <b>lists by link</b>, <b>Refresh all</b>, the <b>Daily refresh</b> and the <b>search in the lists</b>.']) + '<p>Choose <b>Get Pro for ... a month</b> or <b>Lifetime for ..., once</b>. The price is on the Pro page, as Google Play shows it for your country. Google Play takes the payment. No account. The subscription renews every month and you cancel it in Google Play, or tap <b>Manage subscription</b>. The lifetime purchase is yours for good. Tap <b>Restore purchase</b> on a new phone. A payment that is still open shows as pending and turns on when Google Play confirms it.</p>' + dots([
    'With Pro on, tap <b>Make new identity</b> to give every site a fresh identity. Open pages update when they load again.',
    'In Site controls, <b>Fingerprint noise</b> turns the canvas change off for one site. Turn it off if a date picker or a drawing tool looks wrong.',
    'Free stays free: blocking with the built in lists, empty space removal, strict mode, site controls, the private session, Safe Browsing and your own rules. Without Pro, canvas pixels are the real ones, and the page report says so.']) + '<p>It is not Tor and it cannot make you anonymous.</p>', 'pro')
g += card('Tabs and bookmarks', dots([
    'Open the menu (three dots at the top right), then <b>Tabs</b>, to see every tab. Tap a tab to open it. Tap the cross to close it. Tap <b>New tab</b> to add one. You can keep 12 tabs.',
    'Open the menu, then <b>Add bookmark</b> on an https page. Open the menu, then <b>Bookmarks</b> to see them. Tap the bin to remove one. The home page also lists your newest bookmarks.',
    'Open tabs and bookmarks are kept on your phone, sealed with the Android Keystore. The private session keeps neither.']), 'tabs')
g += card('Private session', steps([
    'Open the menu, then <b>Private session</b>. A tinted bar shows that you are in a private session.',
    'Browse. It has its own tabs, cookies and storage. It keeps no bookmarks and no saved tabs. Downloads are off. It has no Site controls.',
    'Tap the grey bin at the top left. One tap destroys the session: it closes every private tab and removes cookies, storage and cache.']) + '<p>From a normal tab you can also long press a link, then tap <b>Open in private</b>. Deletion can finish a moment later. The private session does not promise that no trace is left.</p><p>A private session never uses Tor, also when the Tor switch is on. Sites see your IP address. For pages through Tor, open an <a href="#anonymous">anonymous session</a>.</p>', 'private')
g += card('Anonymous session', '<p>This session is part of <a href="#pro">Pro</a>. Every page goes through Tor, or it does not load.</p>' + steps([
    'Open the menu, then <b>Anonymous session</b>. If something is missing, a page with three steps opens: get Orbot, start Orbot, and Pro. The steps tick by themselves.',
    'Tap <b>Start anonymous session</b>. The app asks the Tor Project, through the proxy, if the connection is Tor. No page loads before the answer is yes.',
    'Browse. If Orbot stops, pages stop too and nothing is sent. They go on when Tor is confirmed again.',
    'Tap the bin at the top left to erase the session.']) + '<p>It saves no history, bookmarks, tabs, typed sites or downloads. Downloads, Safe Browsing and links that open other apps are off, because they would not go through Tor. It cannot make you anonymous: a site that you sign in to still knows you. For the strongest anonymity use Tor Browser.</p>', 'anonymous')
g += card('Settings', '<p>The rows are in this order.</p><table><thead><tr><th>Row</th><th>What it does</th></tr></thead><tbody>' + ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in [
    ('Look', 'Follow the phone, Light, Dark or Black'),
    ('How it works', 'A moving picture that shows what happens to a page'),
    ('Strict mode', 'What strict mode does, the switch Use the whole window, and the three things that are never available'),
    ('Search engine', 'DuckDuckGo, Startpage, Brave Search, Mojeek or Ecosia'),
    ('Address bar', 'Whether the bar finishes what you type, and from where'),
    ('Filters', 'The filter lists, your own rules, aggressive blocking and the refresh'),
    ('Safe search', 'Safe search for your search engine'),
    ('Adult sites', 'A switch to block adult sites, and one that answers their age question'),
    ('Cookie notices', 'Reject all (default), Hide only or Leave alone. The same choice hides "open the app" prompts'),
    ('Safe Browsing', 'Turn Google Safe Browsing on or off'),
    ('Private session', 'What the private session keeps and removes, and a key to open one'),
    ('Anonymous session', 'Its three setup steps, and a key to start one (part of Pro)'),
    ('WebView check', 'The WebView provider, its version, and whether it is new enough'),
    ('Pro', 'The optional extras, the keys to get Pro, Make new identity and Restore purchase'),
    ('Tor through Orbot', 'A guided setup that sends every page through Tor (part of Pro)'),
    ('Privacy', 'Each permission, and why, and what is outside our control'),
    ('Help', 'This guide, the bug report page, the privacy policy and Share debug bundle'),
    ('About Anonymous Atlas', 'Version and credits')]) + '</tbody></table>', 'settings')
g += card('Tor through Orbot', steps([
    'Open <b>Settings</b>, then <b>Tor through Orbot</b>. The page lists four steps and ticks each one that the phone can read.',
    '<b>Install Orbot</b>, the free Tor app from The Tor Project (Google Play or F-Droid). The row opens its store page.',
    '<b>Start Orbot</b>. Open it and press Start. Use its normal mode: Atlas talks to its local proxy, so no VPN is needed. The step turns green when the proxy answers.',
    'Turn on <b>Send pages through Tor</b>. This switch is part of <a href="#pro">Pro</a>.',
    'Tap <b>Check the connection</b>. Atlas asks the Tor Project, through the proxy, if you arrive through Tor, and shows the exit address.']) + '<p>With Tor on, every page goes through Tor and the page look stays strict. If Orbot stops, pages do not load: nothing goes out directly. Downloads and Safe Browsing are off while Tor is on, because they would not go through Tor. Filter list refreshes go through Tor too. Any app that opens a local SOCKS5 proxy on port 9050 or 9150 works as well (InviZible Pro, Tor in Termux): the <b>Proxy port</b> row tries the ports by itself, and you can change it. Orbot in VPN mode already sends every app through Tor, and this switch is then not needed. It is not the Tor Browser. Use that when you need the strongest anonymity.</p>', 'tor')
g += card('Language, settings file, lock and keys (new in 1.51)', '<p>In Anonymous Atlas 1.51.</p>' + dots([
    '<b>Language.</b> Settings, Language. Follow the phone, English or French. On Android 13 and up the same choice is in the phone\'s Settings, Apps, Anon Web, Language.',
    '<b>Settings file.</b> Settings, Help, Save settings file or Load settings file. It is a text file of looks and switches, one line each. It never holds history, cookies, bookmarks, passwords or the sites you set up. A line that does not fit is skipped.',
    '<b>Lock.</b> Settings, Privacy, Lock sessions and bookmarks. The system then asks for your fingerprint, your face or your screen lock before a private session, an anonymous session or your bookmarks open. It needs a screen lock on the phone.',
    '<b>Keyboard.</b> With a keyboard: Ctrl T, Ctrl W, Ctrl L, Ctrl R or F5, Ctrl F, Ctrl Comma, Ctrl Tab and Ctrl Shift Tab.']), 'next-update')
g += card('Swipe to go back', '<p>Swipe from the left third of the screen to the right to go back. Swipe from the right third to the left to go forward. A short or slow swipe does nothing, and a swipe that starts in the middle is left to the page.</p>', 'swipe')
g += card('Make it your default browser', steps([
    'Open Android Settings, then <b>Apps</b>, then <b>Default apps</b>.',
    'Tap <b>Browser app</b>. The name can differ on your phone.',
    'Choose <b>Anon Web</b>, the name that the phone shows. Links from other apps then open in it.']), 'default')
pages['guide'] = page('guide', 'Guide', 'The Anonymous Atlas guide: the page report, site controls, strict mode, filters, the address bar, tabs, bookmarks, Pro and the private session.', 'guide', 'Guide', 'Every screen of Anonymous Atlas, in order.', g)

# ---------------------------------------------------------------- cookbook
r = ''
recipes = [
    ('See what was blocked on a page', ['Open the page.', 'Tap the blue number at the top left.', 'Read the verdict and the four counts. <b>Blocked on this page</b> names the hosts.']),
    ('Allow one host that a page needs', ['Tap the blue number.', 'Under <b>Blocked on this page</b>, tap <b>Allow</b> next to the host.', 'Reload the page.']),
    ('Show the blocked ad spaces for one site', ['Open the menu, then <b>Site controls</b>.', 'Turn off <b>Collapse empty ad space</b>.', 'Go back. The page reloads with your change.']),
    ('Fix a page that looks narrow or wrong', ['Open the menu, then <b>Site controls</b>.', 'Turn off <b>Letterbox the screen</b>.', 'Go back. The page reloads.']),
    ('Make the text larger on one site', ['Open the menu, then <b>Site controls</b>.', 'Tap the plus next to <b>Text size</b> until it reads well.', 'Go back. No reload is needed.']),
    ('Use a map or a 3D page', ['Open the menu, then <b>Site controls</b>.', 'Turn on <b>Allow WebGL on this site</b>.', 'Go back. Map location still does not work, by design.']),
    ('Use a sound tool or a web synth', ['Open the menu, then <b>Site controls</b>.', 'Turn on <b>Allow Web Audio on this site</b>.', 'Go back. Plain audio and video play without this switch.']),
    ('Let a site load its ads and trackers', ['Open the menu, then <b>Site controls</b>.', 'Turn off <b>Block ads and trackers</b>.', 'Go back. Use this only for a site that breaks without it.']),
    ('Find a word on a page', ['Open the menu, then <b>Find in page</b>.', 'Type the word.', 'Tap the arrows to go from match to match.']),
    ('Reload by pulling', ['Scroll to the top of the page.', 'Pull down until the ring is full, then let go.']),
    ('Open a link in a private session', ['Press and hold the link.', 'Tap <b>Open in private</b>.']),
    ('Save an image', ['Press and hold the image.', 'Tap <b>Save image</b>. It goes to your Downloads folder.']),
    ('Stop the address bar from finishing what you type', ['Tap <b>Settings</b>, then <b>Address bar</b>.', 'Turn off <b>Finish what I type</b>.']),
    ('Let the address bar learn the sites you type', ['Tap <b>Settings</b>, then <b>Address bar</b>.', 'Turn on <b>Remember sites I type</b>.', 'To forget them, tap the bin next to a site, or <b>Forget all</b>.']),
    ('Take a filter list out, or put it back', ['Tap <b>Settings</b>, then <b>Filters</b>, then <b>Filter lists</b>.', 'Tap the switch of the list. The sheet of a list also has <b>Take it out</b> and <b>Load this list</b>.']),
    ('Refresh one filter list by hand', ['Tap <b>Settings</b>, then <b>Filters</b>, then <b>Filter lists</b>.', 'Tap the list, then <b>Refresh this list</b>.']),
    ('Block a host of your own', ['Tap <b>Settings</b>, then <b>Filters</b>.', 'Under <b>Your rules</b>, type the host, for example ads.example.com.', 'Tap <b>Block</b>. Reload the page.']),
    ('Add a filter list by link (Pro)', ['Tap <b>Settings</b>, then <b>Filters</b>, then <b>Filter lists</b>.', 'Under <b>Added by you</b>, paste the https link of the list.', 'Tap the plus key.']),
    ('Refresh the lists every day (Pro)', ['Tap <b>Settings</b>, then <b>Filters</b>.', 'Tap <b>Daily refresh</b> and choose a network.']),
    ('Turn on Safe search', ['Tap <b>Settings</b>, then <b>Safe search</b>.', 'Tap the row and choose <b>Moderate</b> or <b>Strict</b>.']),
    ('Block adult sites', ['Tap <b>Settings</b>, then <b>Adult sites</b>.', 'Turn on <b>Block adult sites</b>.']),
    ('Answer the age question of adult sites once', ['Tap <b>Settings</b>, then <b>Adult sites</b>.', 'Turn on <b>I am 18 or older</b>, if you are.', 'Load the page again.']),
    ('Change what happens to cookie notices', ['Tap <b>Settings</b>, then <b>Cookie notices</b>.', 'Tap <b>Reject all</b>, <b>Hide only</b> or <b>Leave alone</b>.']),
    ('Get Pro', ['Tap <b>Settings</b>, then <b>Pro</b>.', 'Tap <b>Get Pro</b> for a month, or <b>Lifetime</b>. The price is on that page.', 'Confirm in Google Play. The page reloads with its own identity.']),
    ('Give every site a new identity (Pro)', ['Tap <b>Settings</b>, then <b>Pro</b>.', 'Tap <b>Make new identity</b>.']),
    ('Restore a purchase on a new phone', ['Tap <b>Settings</b>, then <b>Pro</b>.', 'Tap <b>Restore purchase</b>.']),
    ('Change the search engine', ['Tap <b>Settings</b>, then <b>Search engine</b>.', 'Tap the one you want.']),
    ('Switch to the Black look', ['Tap <b>Settings</b>, then <b>Look</b>.', 'Tap <b>Black</b>.']),
    ('Send every page through Tor (Pro)', ['Tap <b>Settings</b>, then <b>Tor through Orbot</b>.', 'Follow the four steps: install Orbot, start it, turn on <b>Send pages through Tor</b>, then <b>Check the connection</b>.']),
    ('Browse in a private session', ['Open the menu, then <b>Private session</b>.', 'Browse.', 'Tap the grey bin at the top left when you finish. One tap destroys the session.']),
    ('Browse in an anonymous session (Pro)', ['Start Orbot.', 'Open the menu, then <b>Anonymous session</b>.', 'Wait for <b>Tor confirmed</b>, then browse.', 'Tap the bin at the top left when you finish.']),
    ('Save a page for later', ['Open an https page.', 'Open the menu, then <b>Add bookmark</b>.', 'To open it later, open the menu, then <b>Bookmarks</b>.']),
    ('Download a file', ['Tap the file link on an https page.', 'Tap <b>Download</b> on the sheet.', 'Find the file in your Downloads folder.']),
    ('Turn off Google Safe Browsing', ['Tap <b>Settings</b>, then <b>Safe Browsing</b>.', 'Turn the switch off. New tabs follow the change.']),
    ('Check that your WebView is safe', ['Tap <b>Settings</b>, then <b>WebView check</b>.', 'Read the version and the status. If it needs an update, tap <b>Open Google Play</b>.']),
    ('Make Anonymous Atlas the browser for links', ['Open Android Settings, then <b>Apps</b>, then <b>Default apps</b>.', 'Tap <b>Browser app</b> and choose <b>Anon Web</b>, the name that the phone shows.']),
]
for h, st in recipes:
    r += card(h, steps(st))
pages['cookbook'] = page('cookbook', 'Cookbook', 'Short recipes for Anonymous Atlas, a few taps each: site controls, filters, the address bar, private session, bookmarks and more.', 'cookbook', 'Cookbook', 'Short recipes, a few taps each. Every path uses the names that you see in the app.', r)

# ---------------------------------------------------------------- fixes
f = ''
fixes = [
    ('A page looks narrow or has black bars', 'Letterboxing shows the page in a common screen size. This hides your real screen size from sites.', ['Open the menu, then <b>Site controls</b>.', 'Turn off <b>Letterbox the screen</b> for that site.', 'Or open <b>Settings</b>, <b>Strict mode</b>, and turn on <b>Use the whole window</b> for every site.']),
    ('A map, a game or a 3D page shows nothing', 'Strict mode turns WebGL off.', ['Open the menu, then <b>Site controls</b>.', 'Turn on <b>Allow WebGL on this site</b>, then go back.']),
    ('A sound tool is silent or stops', 'Strict mode turns Web Audio off. Plain audio and video are not affected.', ['Open <b>Site controls</b> for that site.', 'Turn on <b>Allow Web Audio on this site</b>, then go back.']),
    ('A video call does not start, or a map cannot find me', 'Anonymous Atlas never offers camera, microphone or location. This is on purpose, and no switch turns it on.', ['Use another browser or the site\'s own app for calls and location.']),
    ('A page or a part of it is missing', 'A blocked tracker or ad host may hold a part that the site needs.', ['Tap the blue number. Under <b>Blocked on this page</b>, tap <b>Allow</b> next to the host that the page needs, then reload.', 'Or open <b>Site controls</b> and turn off <b>Block ads and trackers</b> for that site.', 'Tell us the site in a bug report so that we can fix the list.']),
    ('Pages break after I loaded more filter lists', 'A large set of lists can block a part that a page needs, and it uses memory.', ['Open <b>Settings</b>, <b>Filters</b>, <b>Filter lists</b>. The top card says <b>Light</b>, <b>Heavy</b> or <b>Too much</b>.', 'Take a large list out, or tap <b>Back to the built in set</b>.', 'Turn off <b>Block more aggressively</b> on the Filters page if a wanted file is caught.']),
    ('A filter list says it did not refresh', 'The server of the list did not answer, or the answer was not a usable list. The older rules stay in use.', ['Open <b>Settings</b>, <b>Filters</b>, <b>Filter lists</b>.', 'Tap the list, then <b>Refresh this list</b>.', 'Check your network. If Tor is on, Orbot must be running.']),
    ('A row says Pro', 'The row is part of Pro: more lists, lists by link, Refresh all, the daily refresh and the search in the lists.', ['Tap the row to see what Pro gives.', 'The built in lists, your own rules and the allow key of the page report stay free.']),
    ('The address bar finishes a site that I do not want', 'The bar guesses from a list on your phone, your bookmarks and your open tabs.', ['Delete a letter. The grey part goes away and <b>Go</b> then searches for what you typed.', 'To stop it, open <b>Settings</b>, <b>Address bar</b>, and turn off <b>Finish what I type</b>.']),
    ('The address bar is gone', 'It slides away when you scroll down a page, to give the page more room.', ['Scroll up a little, or drag down. At the top of the page it is always there.']),
    ('A cookie notice stays on the page', 'A few notices have no button that the app can press, or sit in a part of the page that it cannot reach.', ['Tap the button of the notice yourself.', 'Or open <b>Settings</b>, <b>Cookie notices</b>, and choose <b>Hide only</b>.']),
    ('A site keeps showing dialogs', 'The page sends one message after another.', ['Tap <b>Stop this site\'s dialogs</b> on the sheet.']),
    ('The page says This page is not responding', 'The page is busy and does not react to touch.', ['Tap <b>Wait</b> to give it time.', 'Or tap <b>Stop page</b>. Your other tabs load again when you open them.']),
    ('An address shows a note instead of the page', '<b>Block adult sites</b> is on, and the address is on the list.', ['To allow one site, open <b>Settings</b>, <b>Filters</b>, and under <b>Your rules</b> type the host and tap <b>Allow</b>.', 'To turn the block off, open <b>Settings</b>, <b>Adult sites</b>.']),
    ('The text of a site is too small or too large', 'Each site has its own text size, on top of the text size of your phone.', ['Open the menu, then <b>Site controls</b>.', 'Tap the minus or the plus next to <b>Text size</b>.']),
    ('A drawing or photo tool shows wrong pixels', 'With Pro, fingerprint noise changes a few canvas pixels, the same few for one site.', ['Open <b>Site controls</b> for that site.', 'Turn off <b>Fingerprint noise</b>, then go back.']),
    ('The app says Update Android System WebView', 'Anonymous Atlas shows pages with Android System WebView. Yours is missing, turned off or too old to be safe.', ['Tap <b>Open Google Play</b> and update Android System WebView (or Android System WebView Beta, Chrome or the provider shown in Settings, WebView check).', 'Tap <b>Check again</b>.']),
    ('This connection is not secure', 'The site\'s certificate did not check out, so the app stopped. It has no one tap bypass.', ['Check the date and time of your phone.', 'Try another network.', 'If it keeps happening, the site is at fault. Do not enter a password.']),
    ('A download does not start', 'Only secure (https) downloads work. Downloads are off in a private session, in an anonymous session and while Tor is on.', ['Open the page in a normal tab, with Tor off, and tap the link again.', 'Allow Downloads for the Android download manager if your phone asks.']),
    ('No page opens after I stopped Orbot', 'The Tor switch in the app is still on. Pages wait, so that nothing goes out without Tor.', ['Tap <b>Turn Tor off</b> on the screen that says <b>Tor is not answering</b>. The page then loads without Tor.', 'Or start Orbot and go back to the app. The page loads by itself.']),
    ('An anonymous session loads nothing', 'The session waits until the Tor Project confirms the connection. Orbot is not running, still connects, or the proxy is not Tor.', ['Open Orbot and wait until it is connected.', 'Go back to the session. It checks again by itself.', 'Look at the steps in <b>Settings</b>, <b>Anonymous session</b>. Pro must be active.']),
    ('The page stopped or went white', 'The page ran out of memory or its WebView process crashed.', ['Pull down, or open the menu and tap <b>Reload</b>.', 'Close other tabs. You can keep 12 tabs, and fewer is lighter.']),
    ('The app opened with no tabs', 'After three crashes in a row, the app starts bare. Your bookmarks are kept.', ['Open your bookmarks from the home page or from the menu.', 'Report the crash with the steps that led to it.']),
    ('Pro says Off after I paid', 'Play can take a minute to confirm a payment, or you are on a different Google account.', ['Tap <b>Settings</b>, then <b>Pro</b>, then <b>Restore purchase</b>.', 'Check that the Google account in Google Play is the one that paid.']),
    ('A link from another app opens in another browser', 'Anonymous Atlas is not your default browser.', ['Open Android Settings, then <b>Apps</b>, then <b>Default apps</b>.', 'Tap <b>Browser app</b> and choose <b>Anon Web</b>, the name that the phone shows.']),
]
for h, why, st in fixes:
    f += card(h, f'<p><b>Why:</b> {why}</p>' + steps(st))
pages['runbook'] = page('runbook', 'Fixes', 'Fixes for Anonymous Atlas: a page that looks wrong, a missing map, silent audio, filter lists, WebView updates, downloads and more.', 'fixes', 'Fixes', 'Use this page when something goes wrong. Each fix shows the symptom, why it happens and what to tap.', f)

# ---------------------------------------------------------------- faq
q = [
    ('What is the app called?', 'On the phone it is called Anon Web. In Google Play it is called Anonymous Private Web Browser. This guide calls it Anonymous Atlas. It is one app.'),
    ('Is Anonymous Atlas anonymous?', 'No. It reduces tracking and fingerprinting. It does not hide your IP address and it is not Tor. The name is a brand. For strong anonymity use Tor Browser.'),
    ('Is it free?', 'Yes. It has no ads and no account. Blocking with the built in filter lists, strict mode, site controls, the private session and your own rules are free. <b>Pro</b> is optional: an identity for every site, Tor through Orbot, the anonymous session, more filter lists, lists by link, Refresh all, the daily refresh and the search in the lists. The price is on the Pro page in Settings.'),
    ('What does Pro do?', 'Each site gets an identity of its own: a different device model, screen size and canvas pixels. The same site always sees the same identity. Different sites see different ones, so they cannot match you. Pro also unlocks Tor through Orbot, the anonymous session and the extra parts of the filter lists. Free stays free, and Pro does not make you anonymous.'),
    ('Can I cancel the subscription?', 'Yes. Open Google Play, then Payments and subscriptions, then Subscriptions. Or tap Manage subscription on the Pro page. The lifetime purchase has nothing to cancel.'),
    ('What does it collect?', 'Nothing. It has no server and no analytics. Everything it keeps is on your phone. Read the <a href="privacy.html">privacy policy</a>.'),
    ('Does the address bar send what I type?', 'No. It finishes addresses from a list inside the app, your bookmarks and your open tabs, all on your phone. Only when you open a page or search does the app send a request. <b>Remember sites I type</b> is off by default.'),
    ('Why can I not use my camera, microphone or location?', 'The app never offers them. A site cannot ask, and no switch turns them on. This protects you from sites that read them. Video calls and map location do not work.'),
    ('Does it block every ad?', 'No. It blocks hosts and page parts that its filter lists name, and collapses the space they leave. Some ads get through, and now and then a wanted part is caught. You can allow a host in the page report, and add your own rules in Filters.'),
    ('Can I use my own filter lists?', 'Yes, with Pro: paste the https link of a list in Settings, Filters, Filter lists. It works with lists for uBlock Origin, AdGuard and Adblock Plus, and with hosts files. Free covers the built in lists: take them out, put them back and refresh each one by hand.'),
    ('Do the filter lists update by themselves?', 'Only when you choose. The daily refresh is part of Pro and off until you pick a network. A refresh asks the maker of each list for new rules, and their servers see your address.'),
    ('Which engine shows the pages?', 'Android System WebView, the same part that many apps use. Google Play updates it. The app needs a recent version and tells you when it is too old.'),
    ('Does Google see what I open?', 'Google Safe Browsing runs inside WebView and can see which pages are checked. You can turn it off in Settings, then Safe Browsing. Android System WebView can also send usage statistics and crash reports to Google, but only if you share usage and diagnostics with Google in Android settings. Google says they hold no web addresses. The app turns the statistics off for itself and cannot turn the crash reports off.'),
    ('What does the blue number mean?', 'It is the number of blocked ads and trackers plus the empty spaces collapsed on this page. Tap it for the report.'),
    ('Why does a page look narrow?', 'Letterboxing shows every page in a common size, so a site cannot read your real screen size. Turn it off for one site in Site controls, or turn on Use the whole window in Strict mode.'),
    ('Does the private session leave no trace?', 'It does not promise that. It runs in its own process, keeps no bookmarks or saved tabs, and the bin or Erase private session removes cookies, storage and cache. Deletion can finish a moment later.'),
    ('What is the difference between a private and an anonymous session?', 'Both save nothing. A private session is free and does not use Tor, so sites see your IP address. An anonymous session is part of Pro. It loads pages through Tor or not at all, so sites see a Tor address. A site that you sign in to still knows you in both.'),
    ('Does Safe search stop adult pages?', 'No. It asks your search engine to hide adult results. It does not stop anyone from typing an address. <b>Block adult sites</b> blocks the names on a list that the app holds, and no list is complete.'),
    ('Does it have extensions or sync?', 'No. There is no account, so there is no sync.'),
    ('Why are there no passwords saved?', 'Anonymous Atlas stores no form values. Use the Android password manager and passkeys.'),
    ('Which Android versions work?', 'Android 10 and newer.'),
    ('How do I report a bug or ask for a feature?', 'Use the <a href="report.html">report page</a>, or write to support@zanoski.com.'),
]
fq = ''.join(card(a, f'<p>{b}</p>') for a, b in q)
pages['faq'] = page('faq', 'Questions', 'Answers about Anonymous Atlas: is it anonymous, what it collects, what Pro does, why camera and location are off, WebView and the private session.', 'faq', 'Questions', 'Short answers about what Anonymous Atlas does and what it keeps.', fq)

# ---------------------------------------------------------------- report
rep = card('Before you report', dots(['Update Anonymous Atlas in Google Play. The bug may be fixed.', 'Read <a href="runbook.html">Fixes</a>. Many problems have a one tap answer.', 'Update Android System WebView. Many page problems come from an old one.']))
rep += card('Report a bug or ask for a feature', f'<p><a class="btn" href="{ISSUES}/new?template=bug_report.yml">Report a bug</a> <a class="btn ghost" href="{ISSUES}/new?template=feature_request.yml">Ask for a feature</a></p><p>Issues on GitHub are public. Crop or cover anything private in a screenshot, and do not paste addresses that you want to keep to yourself. If you would rather not use GitHub, write to <a href="mailto:support@zanoski.com">support@zanoski.com</a>.</p>')
rep += card('What to include', dots(['The app version: Settings, then About Anonymous Atlas.', 'The WebView version: Settings, then WebView check.', 'Your phone model and Android version.', 'The screen, and the site if one page looks wrong.', 'If the problem is about blocking: the filter lists that you took out or loaded, and whether Pro is on.', 'What you tapped, what you expected and what happened.', 'The debug bundle, if you want: Settings, Help, Share debug bundle. It holds no sites and no searches.']))
pages['report'] = page('report', 'Report a bug', 'How to report a bug or ask for a feature in Anonymous Atlas, and what to include.', 'report', 'Report a bug', 'Tell us what happened. A few details help us find the cause.', rep)

# ---------------------------------------------------------------- changelog
cl = card('1.52', '<p>Released 2027-01-02. Google Play can take some days to offer it to you.</p>' + dots([
    'Changing the language now shows on every open screen at once, also on Xiaomi phones with Android 14',
    'Full screen video no longer shows a dark dot under the camera hole, and nothing is drawn over the video']), 'v1-52')
cl += card('1.51', '<p>Released 2027-01-02. Google Play can take some days to offer it to you.</p>' + dots([
    'New: French. Choose it in Settings, Language, or let the app follow the phone',
    'New: save your settings to a text file and load them again (Settings, Help). The file holds no history, cookies, bookmarks or passwords',
    'New: a lock for private sessions, anonymous sessions and bookmarks, with your fingerprint or screen lock. It is off until you turn it on (Settings, Privacy)',
    'Keys, switches and sheets move on springs, and keys have a bigger touch zone. Nothing moves when animations are off',
    'Two columns in Settings and in the tab and bookmark lists on tablets and open foldables',
    'Keyboard shortcuts: Ctrl T new tab, Ctrl W close tab, Ctrl L address, Ctrl R or F5 reload, Ctrl F find, Ctrl Comma Settings, Ctrl Tab next tab']), 'v1-51')
cl += card('1.50', '<p>Google Play can take some days to offer it to you.</p>' + dots([
    'The app prepares itself in the background, so it can open faster']), 'v1-50')
cl += card('1.49', dots([
    'Fixed: in the light look, a white strip showed beside a full screen video on the camera side of the phone, on Android 11 to 14. The video uses the whole screen now',
    'Fixed: on Android 10, the icons in the status bar stayed white after a full screen video in the light look']), 'v1-49')
cl += card('1.48', dots([
    'Fixed: with Pro on a tablet, pages showed as a narrow column. They fill the screen now',
    'Fixed: the same narrow column with Pro on a phone held sideways',
    'With Pro, an open foldable shows wide pages too']), 'v1-48')
cl += card('1.47', '<p>The main things since 1.43.</p>' + dots([
    'Settings, Adult sites: say once that you are 18 or older, and the app answers the age question for you. Off until you turn it on',
    'More cookie notices are answered with only essential cookies, also in French, Spanish, Italian, Dutch, Polish and Portuguese',
    'Cookie notices at the end of long pages are found',
    'Fewer ads and forced waits around videos',
    'Empty ad sections close up on more pages',
    'Fixed: the last row of menus lay under the three buttons on Android 10',
    'Fixed: when Orbot stops, a clear screen says so and lets you turn Tor off']), 'v1-47')
cl += card('1.43', '<p>The main things since 1.36.</p>' + dots([
    'A new light look in blue and white, and shorter rows in Settings',
    'Anonymous session (Pro): every page through Tor, or none. It saves nothing',
    'The private session saves nothing and never uses Tor, also when the Tor switch is on',
    'With the Tor switch on, a page waits when Tor is not ready. Nothing goes out directly',
    'Filter lists can run script rules too, for fewer ads and forced waits',
    'How it works: a moving picture of what happens to a page',
    'Share debug bundle in Help: one file for a bug report, with no sites and no searches',
    'Safe search and Adult sites are two rows now',
    'Fixed: downloads behind a login, a bad picture that blocked a page, and the cookie notice choice']), 'v1-43')
cl += card('1.36', '<p>The main things since 1.2.</p>' + dots([
    'The bottom bar is gone. Tabs, Bookmarks, Private session and Settings are in the menu (three dots)',
    'The address bar finishes what you type, using only your phone. It has its own page in Settings',
    'Filters: choose your filter lists, take them out and put them back, refresh one by hand, add your own rules, and see what a page blocked. Pro adds more lists, lists by link, Refresh all, the daily refresh and the search in the lists',
    'The paid extra is now called Pro. It gives every site an identity of its own, and Make new identity changes them all. Pro also has Tor through Orbot',
    'Tor through Orbot: a guided setup that sends every page through Tor',
    'Find in page, pull to reload, and a long press on links and images',
    'Text size for each site, and the address bar hides when you scroll down',
    'Full screen video turns the phone to fit the video',
    'Pop-ups and pages that do not respond open as sheets, with a key to stop a site\'s dialogs',
    'Safe search for your search engine, and a switch to block adult sites',
    'Cookie notices: Reject all, Hide only or Leave alone. The same choice hides "open the app" prompts',
    'A shorter page report, with the hosts that a page blocked and a key to allow each one',
    'Strict mode: the switch Use the whole window',
    'Swipe from the side to go back or forward']), '1-36')
cl += card('1.2', '<p>Unique defense and fixes.</p>' + dots(['Optional unique defense: a different look on every site (phone model, Android version, Chrome version, device facts, canvas pixels), 0.99 a month or 19.99 once', 'Pages that are not encrypted now open after you agree', 'Empty space removal keeps real text and also removes a box that holds only an Advertisement label', 'One tab loads at a start, failed pages show their address, links open the tab they already have', 'The private session hides itself in recents']), '1-2')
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
    'your settings, and the switches and the text size that you set for each site. One of the settings is I am 18 or older. It is off until you turn it on. The app does not send it to us. An adult site learns it only because the app presses the button on its page for you',
    'your bookmarks and the addresses of your open tabs',
    'your own block and allow rules, and the filter lists that you load',
    'a local secret that the app uses to make a different small change for each site',
    'a count of what the app has blocked',
    'a sealed copy of the answer from Google Play about your purchase',
    'after a crash, the time, the type of the error and the lines of code, with no address and no text of yours']) + '<p>The app seals the bookmarks, the tab addresses, your rules and the secret with the Android Keystore. The app turns Android backup off, so none of this goes to a cloud backup or a new phone.</p><p>The private session keeps no bookmarks and no tab addresses. It uses a new secret every time. When you destroy it, the app removes its cookies, storage and cache. The anonymous session works in the same way and has its own separate data.</p><p>The app does not keep a history of pages.</p>')
pv += card('The debug bundle', '<p>In Settings, Help, <b>Share debug bundle</b> makes one text file for a bug report. It holds the app version, the phone model, the Android version, the language, the screen size, your settings as on, off or a number, the permissions, the last events of the app and how it last stopped. It holds no sites, searches, bookmarks or addresses. The app sends it nowhere. Your phone asks where to share it, and only you can send it.</p>', 'bundle')
pv += card('What the address bar uses', '<p>The address bar can finish what you type. All of this happens on your phone. The app sends nothing while you type. It looks in a list of popular sites that is part of the app, in your bookmarks and in your open tabs. It reads the country code of your mobile network and SIM card, and the languages of your phone, only to put the sites of your country first. This needs no permission, and it does not leave your phone.</p><p><b>Remember sites I type</b> is off until you turn it on. When it is on, the app keeps the names of the sites that you open from the address bar and how often, 200 at most, sealed on your phone. It never keeps the page, the time or your searches, and a private session adds nothing. You can forget one site or all of them. When you turn it off, the app erases the list. You control all of this in Settings, then Address bar.</p>', 'typing')
pv += card('Who the app talks to', '<p>Anon Web talks to these places, and to nobody else:</p>' + dots([
    '<b>The sites that you open.</b> It sends your requests to those sites like any browser. They see your IP address.',
    '<b>The search engine that you pick</b>, when you search. The app has no deal with any search engine.',
    '<b>The makers of filter lists</b>, when a list is loaded or refreshed. The next part explains it.',
    '<b>Google Play</b>, for a purchase, for app updates and for the rating card.',
    '<b>check.torproject.org</b>, through your Tor proxy only: when you tap <b>Check the connection</b> on the Tor page, and by itself while an anonymous session is open.']) + '<p>The app shows pages with <b>Android System WebView</b>, a Google component that Google Play updates. Two things in it are outside our control:</p>' + dots([
    '<b>Google Safe Browsing</b> checks pages against a list of harmful pages. Google can see which pages are checked. The app has it on by default. Turn it off in Settings, then Safe Browsing.',
    '<b>WebView usage statistics and crash reports.</b> Android System WebView sends these to Google only for people who share usage and diagnostics with Google in Android settings. Google says they contain system information, feature usage, performance and memory use, and no web addresses, and that each report carries a random token that is not shared between apps. The app turns the usage statistics off for itself. It cannot turn the crash reports off.']), 'talks')
pv += card('Filter lists', '<p>The built in filter lists are part of the app and need no download. The app downloads a list only in these cases:</p>' + dots([
    'You refresh a list by hand.',
    'You load another list, or a list by your own link (Pro).',
    'You turn on the daily refresh (Pro). It is off until you turn it on, and you choose the network it may use.']) + '<p>The app then asks the server of the maker of each list for the file. That server sees your IP address, the name of the list and the words AnonWeb-lists, which every copy of the app sends. The app sends nothing about you and nothing about the pages that you open. In Settings, Filters, Filter lists, tap a list to see the server that it comes from. When Tor is on, these requests go through Tor. Each server works under the privacy policy of its owner.</p>', 'lists')
pv += card('Tor through Orbot', '<p>This part is optional and belongs to Pro. When you turn it on, the app sends page traffic to a Tor proxy that runs on your own phone (Orbot or a similar app). The app does not run Tor itself and sees no traffic that Orbot carries. The app can ask check.torproject.org one question through that proxy: does this connection come from Tor? The answer names the address that the site sees.</p><p>The app sends that question in two cases. The first is when you tap <b>Check the connection</b>. The second is the anonymous session, which is part of Pro from version 1.43. It asks by itself before it loads a page, and asks again when it cannot be sure of the proxy, for example after Orbot stopped or after a long pause. No page loads there until the answer is yes. The question says nothing about you or your pages, and it never goes out without the proxy.</p>')
pv += card('Permissions', '<p>Here is every permission that Anon Web has, and why.</p>' + dots([
    '<b>Internet.</b> To load the pages that you open and the filter lists that you ask for.',
    '<b>Network state.</b> To know if the phone is online. It comes with the Google Play library.',
    '<b>Google Play billing.</b> To buy Pro and to check that it is active.',
    '<b>Fingerprint.</b> USE_BIOMETRIC lets the app show the system fingerprint or screen lock prompt. The prompt only appears if you turn on Settings, Privacy, Lock sessions and bookmarks. The system does the check. The app never sees a fingerprint and stores none.']) + '<p>The app does <b>not</b> hold the camera, the microphone or the location permission. A site that asks for them is denied at once, with no prompt. The app asks for no storage permission. Downloads go through the Android download manager. Uploads use the Android file picker.</p>', 'permissions')
pv += card('Payments', '<p>Pro is optional. You can take it as a monthly subscription or pay once. Google Play takes the payment and holds the purchase under its own privacy policy. We receive no card details and no personal data. The app asks Google Play only whether the purchase is active, and keeps a sealed copy of the answer on your phone so that it works offline. The Google Play billing library in the app is made by Google, and it can send Google technical data about how billing works. It knows nothing about the pages that you open.</p>')
pv += card('This guide', '<p>This guide uses no cookies, no analytics and no outside fonts or scripts. GitHub Pages hosts it. GitHub Pages keeps short server logs to run and protect the service. It handles these logs under its own privacy policy.</p>')
pv += card('Children', '<p>Anon Web is for people 18 and over. It is not directed at children. It collects no personal data from anyone, of any age.</p>')
pv += card('Delete your data', '<p>Everything that Anon Web keeps is on your phone. If you clear the app\'s storage in Android settings, this removes all of it. If you uninstall the app, this also removes all of it. Files that you downloaded stay in your Downloads folder until you delete them. There is nothing on our side to delete.</p>')
pv += card('Changes', '<p>If this policy changes, we will post the new version on this page with a new effective date. On 29 December 2026 we added the anonymous session, its Tor check, the debug bundle and the I am 18 or older switch. On 22 December 2026 we named the filter list servers, the address bar and every permission.</p>')
pv += card('Contact', '<p>Zanoshky, Marko Zanoski. Questions about privacy: support@zanoski.com (<a href="mailto:support@zanoski.com">write an email</a>)</p>')
pages['privacy'] = page('privacy', 'Privacy policy', 'The privacy policy of Anonymous Private Web Browser (Anon Web) by Zanoshky. No data about you is collected or shared. Every permission and every server the app talks to is named.', 'privacy', 'Privacy policy', 'Anon Web collects no data about you and shares none. It has no server of its own.', pv, '\n<p class="lede">Effective 29 December 2026</p>')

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
