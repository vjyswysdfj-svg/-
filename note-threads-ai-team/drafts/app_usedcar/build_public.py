# Claude内のアプリ（index.html）から、GitHub Pages用の public/index.html を作る
s=open('index.html',encoding='utf-8').read()
s=s.replace('<meta name="claude:viewport-fit-sides" content="cover">\n','')
URL='https://sorrel-garage.github.io/usedcar-check/'
D='元整備士で元営業の作者が、中古車を見るときのポイントを19のチェックにまとめました。お店で聞くことと、言葉の説明つき。'
head=f'''<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{D}">
<meta property="og:type" content="website">
<meta property="og:title" content="中古車チェックリスト">
<meta property="og:description" content="{D}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{URL}ogp.png">
<meta name="twitter:card" content="summary_large_image">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-EC6JMJ5W88"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-EC6JMJ5W88');
</script>
'''
GA_OLD='作った人の記録（note）：'
GA_NEW='このページでは、何人が開いたか・どこから来たかを知るために、Googleアナリティクス（Cookieを使います）を使っています。名前やメールアドレスは集めていません。（<a href="https://policies.google.com/technologies/partner-sites?hl=ja" target="_blank" rel="noopener">Googleによるデータの使い方</a>）<br>作った人の記録（note）：'
assert s.count(GA_OLD)==1
s=s.replace(GA_OLD,GA_NEW)
open('public/index.html','w',encoding='utf-8').write(head+s)
print('ok')
