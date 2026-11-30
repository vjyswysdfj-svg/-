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
'''
open('public/index.html','w',encoding='utf-8').write(head+s)
print('ok')
