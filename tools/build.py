#!/usr/bin/env python3
"""遊び方ページ・プライバシーページ・サイトマップを作る。
使い方: python3 tools/build.py
ドメインやGoogleアナリティクスを変えるときは、下の2行と index.html の GA を直す。"""
import json,math,os
BASE='https://96sjhn9dcs-crypto.github.io/taimen-games/'
GA='G-N5FME81988'  # 例: 'G-XXXXXXXXXX'。空なら計測しない
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS=''':root{--bg:#3a2618;--bg2:#4a3120;--ink:#f6efe2;--soft:#d8c9b3;--acc:#ff7a52;--wood:#e2b77a;--felt:#1f7a4d;color-scheme:dark}
*{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.8 "Zen Maru Gothic",system-ui,sans-serif;overflow-wrap:break-word}
header,footer{background:var(--bg2)}header div,footer div{max-width:720px;margin:auto;padding:12px 16px;display:flex;gap:10px 18px;align-items:center;flex-wrap:wrap}
header a:first-child{font-weight:900;font-size:19px;margin-right:auto;color:var(--ink);text-decoration:none}
a{color:var(--wood)}main{max-width:720px;margin:auto;padding:24px 16px 48px}
h1{font-size:clamp(28px,7.5vw,40px);line-height:1.25;font-weight:900;margin:8px 0 12px;text-wrap:balance}h2{text-wrap:balance;font-size:24px;line-height:1.35;font-weight:900;margin:44px 0 10px}h3{font-size:18px;margin:26px 0 4px}
p{margin:0 0 14px}li{margin:0 0 6px}ol,ul{padding-left:1.5em}
.lead{font-size:17px;color:var(--soft)}figure{margin:18px 0}figure svg{display:block;width:100%;height:auto}figcaption{font-size:14px;color:var(--soft);margin-top:8px}
.btn{display:inline-flex;align-items:center;min-height:50px;padding:8px 24px;border-radius:999px;background:var(--acc);color:#2a0f05;font-weight:900;text-decoration:none;font-size:17px;line-height:1.3}.btn.alt{background:none;color:var(--ink);border:2px solid #ffffff4d}
.cta{display:flex;gap:10px;flex-wrap:wrap;margin:20px 0}.play{background:var(--felt);border-radius:24px;padding:22px 20px;margin-top:44px}.play h2{margin:0 0 6px}.play .cta{margin:14px 0 0}
table{width:100%;border-collapse:collapse;font-size:15px;line-height:1.5}th,td{text-align:left;padding:10px 8px;border-bottom:1px solid #ffffff24;vertical-align:top}th{color:var(--soft);font-weight:700}td:first-child{font-weight:700}td:last-child{text-align:right;white-space:nowrap}
.dice{display:inline-flex;gap:3px;vertical-align:middle}.dice svg{width:22px;height:22px}a:focus-visible{outline:3px solid var(--acc);outline-offset:3px}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}'''
COL=['#ff7a52','#7fd4a0','#6ab0ff','#ffd678','#f3ecff']
def board(b,alt,hot=(),src=None):
    """b[0..5]=手前の穴(左→右) b[6]=手前のゴール b[7..12]=奥の穴(右→左) b[13]=奥のゴール"""
    def seeds(n,cx,cy,rx,ry,k,big):
        o='';cap=30 if big else 14
        for j in range(min(n,cap)):
            a=j*2.4+k;q=math.sqrt((j+.4)/cap);o+=f'<circle cx="{cx+math.cos(a)*q*rx:.1f}" cy="{cy+math.sin(a)*q*ry:.1f}" r="7" fill="{COL[(j+k)%5]}" stroke="#0003"/>'
        return o
    s=f'<svg viewBox="0 0 640 250" role="img" aria-label="{alt}"><rect width="640" height="250" rx="60" fill="#bb8148"/>'
    def pit(k,x,y,w,h,store=False):
        t=b[k];st='#ff7a52' if k in hot else '#fff' if k==src else 'none'
        ty=y+h-12 if k<7 else y+28
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="30" fill="#6b4120" stroke="{st}" stroke-width="5"{" stroke-dasharray=\"9 7\"" if k==src else ""}/>'+seeds(t,x+w/2,y+h/2+(-10 if k<7 else 10),w*.34,h*.27,k,store)+f'<text x="{x+w/2}" y="{ty}" text-anchor="middle" font-size="24" font-weight="900" fill="#fff" stroke="#000" stroke-width="4" paint-order="stroke">{t}</text>'
    s+=pit(13,14,18,66,214,True)+pit(6,560,18,66,214,True)
    for j in range(6):
        x=90+j*78;s+=pit(12-j,x,18,70,102)+pit(j,x,130,70,102)
    return s+'</svg>'
def die(v):
    P={1:[4],2:[0,8],3:[0,4,8],4:[0,2,6,8],5:[0,2,4,6,8],6:[0,2,3,5,6,8]}[v]
    return '<svg viewBox="0 0 30 30" aria-hidden="true"><rect width="30" height="30" rx="7" fill="#fbf7ef"/>'+''.join(f'<circle cx="{7.5+i%3*7.5}" cy="{7.5+i//3*7.5}" r="2.9" fill="#1e1a16"/>' for i in P)+'</svg>'
def dice(s): return f'<span class="dice" role="img" aria-label="{" ".join(s)}">'+''.join(die(int(c)) for c in s)+'</span>'

G={}
G['mancala','ja']=dict(t='マンカラのルールと遊び方｜図解とコツ',d='マンカラ（カラハ）のルールを図で解説。石の配り方、もう1回できる条件、横取り、勝ち方のコツまで。読んだあとは、登録なしでそのままコンピュータと遊べます。',h='マンカラの遊び方',
faq=[('最初はどの穴から始めるのがいい？','左から3番目がおすすめです。4個の石がゴールでちょうど終わるので、いきなりもう1回動かせます。'),('相手のゴールにも石を入れる？','入れません。相手のゴールは飛ばして、次の穴に進みます。自分のゴールには入れます。'),('石が残ったまま終わったら？','どちらかの6つの穴が全部空になったら終了です。残った石は、その石がある側の人のゴールに入ります。')],
b=f'''<p class="lead">マンカラは、穴の石を1つずつ配って、自分のゴールに多く集めた方が勝つ2人用ゲームです。ルールは3分で覚えられます。</p>
<p>マンカラには多くのルールがあります。このページでは、世界で広く遊ばれている<b>「カラハ」</b>というルールを説明します。日本でよく遊ばれる「ベーシック」は勝ち方が違うので、<a href="#basic">違いはこちら</a>をどうぞ。</p>
<div class="cta"><a class="btn" href="@solo">コンピュータと遊ぶ</a><a class="btn alt" href="#rules">先にルールを読む</a></div>
<h2 id="rules">盤の見方</h2><figure>{board([4]*6+[0]+[4]*6+[0],'開始時のマンカラの盤。12の穴に石が4個ずつ、左右のゴールは0個',hot=(0,1,2,3,4,5,6))}<figcaption>最初の形。オレンジで囲んだ、手前の6つの穴と右端のゴールが自分のものです。</figcaption></figure>
<ul><li>12の穴に、石を4個ずつ入れて始めます。</li><li>奥の6つの穴と、左端のゴールは相手のものです。</li></ul>
<h2>石の配り方</h2><ol><li>自分側の穴を1つ選び、中の石を全部取ります。</li><li>右どなりから反時計回りに、1つずつ入れていきます。</li><li>自分のゴールにも1つ入れます。相手のゴールは飛ばします。</li></ol>
<h2>覚えることは2つだけ</h2><h3>ぴったりゴールなら、もう1回</h3><p>最後の石が自分のゴールに入ったら、続けてもう1回動かせます。</p>
<figure>{board([4,4,0,5,5,5,1]+[4]*6+[0],'左から3番目の穴の石を配った後の盤。最後の石がゴールに入っている',hot=(6,),src=2)}<figcaption>左から3番目（点線）の4個を配ると、4個目がちょうどゴールに入ります。</figcaption></figure>
<h3>自分側の空の穴で終わると、横取り</h3><p>最後の石が自分側の空の穴に入り、向かいの穴に石があれば、その石と自分の最後の1個をまとめてゴールに入れられます。</p>
<figure>{board([1,0,4,4,4,4,0,4,4,4,4,5,4,6],'横取りの前の盤。左端の穴に1個、その右は空で、向かいに5個ある',hot=(1,11),src=0)}<figcaption>左端（点線）の1個を動かすと、となりの空の穴で終わります。向かいの5個と合わせて、6個を獲得です。</figcaption></figure>
<h2>終わり方と勝ち負け</h2><p>どちらかの6つの穴が全部空になったら終了です。残った石は、その石がある側の人のゴールに入ります。石は全部で48個なので、25個以上集めれば勝ち、24個ずつなら引き分けです。</p>
<h2>勝つためのコツ</h2><ul><li><b>もう1回を先に探す。</b>右端の穴は1個、その左は2個、さらに左は3個のときに、ちょうどゴールで終わります。</li><li><b>右端の穴はこまめに動かす。</b>空にしておくと、次に石が1個入ったとき、それを動かすだけでもう1回になります。</li><li><b>向かいの石を見る。</b>相手の石が多い場所の手前に、空の穴を作ると横取りを狙えます。</li><li><b>相手の「もう1回」も数える。</b>動かす前に、相手がぴったり入れられる穴がないか確かめましょう。</li></ul>
<h2 id="basic">「ベーシック」との違い</h2><p>ベーシックでは、ゴールの石の数に関係なく、<b>先に自分側の6つの穴を空にした方が勝ち</b>です。横取りもありません。ぴったりゴールでもう1回、という点は同じです。友達と遊ぶときは、どちらのルールにするか先に決めておくと安心です。「ちゃぶあそび」はカラハのルールです。</p>''',
cta=('ルールを覚えたら、1回やってみよう','登録もダウンロードもいりません。「よわい」から始められます。','コンピュータと遊ぶ','2人で向かい合って遊ぶ'))
G['mancala','en']=dict(t='How to Play Mancala: Rules With Pictures and Tips',d='Learn mancala in three minutes: how to sow stones, earn an extra turn, capture, and win. Then play free against the computer, with no sign-up.',h='How to play mancala',
faq=[('What is the best first move in mancala?','Start with the third pit from the left. Its four stones end exactly in your store, so you move again right away.'),("Do I put stones in my opponent's store?","No. Skip your opponent's store and carry on to the next pit. You do drop a stone in your own store."),('What happens to the stones left at the end?','The game ends when all six pits on one side are empty. Any stones left go to the store of the player on whose side they sit.')],
b=f'''<p class="lead">Mancala is a two-player game. You drop stones one by one around the board, and whoever collects more in their store wins. The rules take about three minutes.</p>
<p>Mancala is a family of games with many rule sets. This page explains <b>Kalah</b>, the version most people know, and the one used in Chabu Asobi.</p>
<div class="cta"><a class="btn" href="@solo">Play the computer</a><a class="btn alt" href="#rules">Read the rules first</a></div>
<h2 id="rules">The board</h2><figure>{board([4]*6+[0]+[4]*6+[0],'Mancala starting board: four stones in each of 12 pits, both stores empty',hot=(0,1,2,3,4,5,6))}<figcaption>The starting position. The six near pits and the store on the right, outlined in orange, are yours.</figcaption></figure>
<ul><li>Start with four stones in each of the 12 pits.</li><li>The six far pits and the store on the left belong to your opponent.</li></ul>
<h2>Your turn</h2><ol><li>Pick one of your pits and take all its stones.</li><li>Moving counterclockwise, drop one stone in each pit.</li><li>Drop one in your own store as you pass. Skip your opponent's store.</li></ol>
<h2>Two rules to remember</h2><h3>End in your store and go again</h3><p>If your last stone lands in your own store, you take another turn.</p>
<figure>{board([4,4,0,5,5,5,1]+[4]*6+[0],'Board after sowing the third pit: the last stone landed in the store',hot=(6,),src=2)}<figcaption>Sow the four stones from the third pit (dashed) and the fourth one lands in your store.</figcaption></figure>
<h3>End in your own empty pit and capture</h3><p>If your last stone lands in an empty pit on your side and there are stones opposite, you take those stones plus your last one.</p>
<figure>{board([1,0,4,4,4,4,0,4,4,4,4,5,4,6],'Board before a capture: one stone at far left, an empty pit beside it, five stones opposite',hot=(1,11),src=0)}<figcaption>Move the single stone (dashed) into the empty pit next to it. You take the five opposite as well, six in all.</figcaption></figure>
<h2>How the game ends</h2><p>The game is over when all six pits on one side are empty. Stones left on the other side go to that player's store. There are 48 stones, so 25 wins and 24 each is a draw.</p>
<h2>Tips for winning</h2><ul><li><b>Look for extra turns first.</b> The rightmost pit needs one stone to end in your store, the next needs two, the next three.</li><li><b>Keep the rightmost pit moving.</b> Once it is empty, a single stone dropped there gives you another extra turn.</li><li><b>Watch the pits opposite.</b> An empty pit facing a big pile is a chance to capture.</li><li><b>Count your opponent's extra turns too.</b> Before you move, check which of their pits would end in their store.</li></ul>
<h2>A common variation</h2><p>In a simpler version popular in Japan, the first player to empty their own six pits wins, whatever is in the stores, and there are no captures. Agree on the rules before you start.</p>''',
cta=('Ready? Play a game','No sign-up and no download. Start on Easy if you like.','Play the computer','Play face to face'))
R=[('エース〜シックス','Aces to Sixes','その目の合計','Total of that number','33352','3の欄なら9','9 in Threes'),('チョイス','Choice','5個の合計','Total of all five dice','24566','23','23'),('フォーダイス','Four of a Kind','同じ目が4個以上。5個の合計','Four or more the same. Total of all dice','55552','22','22'),('フルハウス','Full House','同じ目が3個と2個。5個の合計','Three of one and two of another. Total of all dice','66644','26','26'),('S.ストレート','Small Straight','4つ続く目','Four in a row','12346','15','15'),('B.ストレート','Big Straight','5つ続く目','Five in a row','23456','30','30'),('ヨット','Yacht','5個とも同じ目','All five the same','44444','50','50')]
def tbl(l):
    H=('役','条件と点数','例') if l=='ja' else ('Box','What scores','Example')
    return '<table><thead><tr>'+''.join(f'<th>{x}</th>' for x in H)+'</tr></thead><tbody>'+''.join(f'<tr><td>{r[l=="en"]}</td><td>{r[2+(l=="en")]}</td><td>{dice(r[4])}<br>{r[5+(l=="en")]}{"点" if l=="ja" else " pts"}</td></tr>' for r in R)+'</tbody></table>'
G['yacht','ja']=dict(t='ヨット（サイコロ）のルールと役一覧｜点数とコツ',d='サイコロ5個で遊ぶ「ヨット」のルールを解説。役と点数の一覧、ボーナスの条件、勝つためのコツが分かります。登録なしで、そのままコンピュータと遊べます。',h='ヨットの遊び方',
faq=[('知っているヨットと点数が違うのはなぜ？','ヨットは点数の種類がいくつもあるからです。たとえば昔のルールには35点のボーナスがなく、ストレートは1〜5と2〜6の2種類で、どちらも30点でした。友達と遊ぶときは、始める前に点数をそろえておきましょう。'),('ヨットとヤッツィーの違いは？','ヤッツィーは、ヨットをもとにしたとされる、よく似たゲームです。「スリーカード」を加えた13の欄があり、フルハウスは25点、ストレートは30点と40点で固定です。'),('役ができなかったら？','空いている欄を1つ選んで、0点を入れます。1回の番で必ず1つの欄を埋めます。'),('同じ目が5個のとき、フルハウスになる？','「ちゃぶあそび」では、なりません。フルハウスは、違う目の3個と2個の組み合わせです。')],
b=f'''<p class="lead">ヨットは、5個のサイコロで役を作り、合計点を競うゲームです。運だけでなく、どの目を残し、どこに点を入れるかで差がつきます。</p>
<p>ヨットには公式の統一ルールがなく、点数は本やゲームによって少し違います。ここでは「ちゃぶあそび」で使っているルールを説明します。</p>
<div class="cta"><a class="btn" href="@solo">コンピュータと遊ぶ</a><a class="btn alt" href="#hands">役の一覧を見る</a></div>
<h2>1回の番の流れ</h2><ol><li>サイコロを5個とも振ります。</li><li>残したいサイコロを選び、ほかを振り直します。振れるのは最初を含めて3回までです。</li><li>空いている欄を1つ選んで、点を入れます。一度使った欄は変えられません。</li></ol><p>欄は12個あります。2人とも全部埋めたら終わりで、合計点の高い方が勝ちです。</p>
<h2 id="hands">役と点数の一覧</h2>{tbl('ja')}
<h3>ボーナスは35点</h3><p>エースからシックスまでの合計が63点以上になると、35点が加わります。それぞれの目を3個ずつそろえると、ちょうど63点です。</p>
<h2>勝つためのコツ</h2><ul><li><b>5と6は4個を狙う。</b>大きい目で多めに取っておくと、1や2が少なくてもボーナスに届きます。</li><li><b>エースの欄は逃げ場にする。</b>うまくいかなかったときに使えば、失う点が少なくて済みます。</li><li><b>チョイスは後まで残す。</b>どんな目でも点が入るので、困ったときに助かります。</li><li><b>ヨットを追いかけすぎない。</b>3回とも狙い続けても、そろうのは22回に1回ほどです。同じ目が3個そろってから考えても遅くありません。</li></ul>''',
cta=('役を覚えたら、振ってみよう','回っているサイコロを、自分でタップして止められます。登録はいりません。','コンピュータと遊ぶ','2人で向かい合って遊ぶ'))
G['yacht','en']=dict(t='Yacht Dice Game Rules: Scoring Chart and Tips',d='How to play Yacht with five dice: the turn order, every scoring box with examples, the 35-point bonus and simple strategy. Then play free against the computer.',h='How to play Yacht',
faq=[('Why are these scores different from the ones I know?','Yacht has several scoring systems. Older rules, for example, have no 35-point bonus, and their two straights (1 to 5 and 2 to 6) both score 30. Agree on the scores before you play.'),('What is the difference between Yacht and Yahtzee?','Yahtzee is a close relative with 13 boxes. It adds Three of a Kind and gives fixed scores: 25 for a Full House, 30 and 40 for the straights.'),('What if my dice fit nothing?','Pick an open box and score zero. You must fill exactly one box each turn.'),('Does five of a kind count as a Full House?','Not in Chabu Asobi. A Full House needs three of one number and two of a different one.')],
b=f'''<p class="lead">Yacht is a dice game. Roll five dice, build hands and add up your points. Luck helps, but which dice you keep and which box you fill decide the game.</p>
<p>Yacht has no single official rule set, and scores vary a little from place to place. This page explains the rules used in Chabu Asobi, for two players.</p>
<div class="cta"><a class="btn" href="@solo">Play the computer</a><a class="btn alt" href="#hands">See the scoring chart</a></div>
<h2>Your turn</h2><ol><li>Roll all five dice.</li><li>Keep any you like and roll the rest again. You get three rolls in total.</li><li>Choose one open box and score it. A box can be used only once.</li></ol><p>There are 12 boxes. When both players have filled them all, the higher total wins.</p>
<h2 id="hands">Scoring chart</h2>{tbl('en')}
<h3>The 35-point bonus</h3><p>Score 63 or more in total from Aces to Sixes and you get 35 extra points. Three of each number comes to exactly 63.</p>
<h2>Tips for winning</h2><ul><li><b>Aim for four 5s or 6s.</b> Extra points there make up for a poor score in Aces or Twos.</li><li><b>Use Aces as your escape.</b> When a turn goes wrong, that box costs you the least.</li><li><b>Save Choice for later.</b> It scores with any dice, so it rescues a bad roll.</li><li><b>Don't chase the Yacht.</b> Even if you go for it on all three rolls, it comes about once in 22 turns. Wait until you have three of a kind.</li></ul>''',
cta=('Know the boxes? Roll','Tap each spinning die to stop it yourself. No sign-up needed.','Play the computer','Play face to face'))
P={'ja':('プライバシーについて｜ちゃぶあそび','ちゃぶあそびで扱う情報と、その使い道について。','プライバシーについて','''<p class="lead">ちゃぶあそびは、会員登録なしで遊べます。住所や電話番号などを入力してもらうことはありません。</p>
<h2>アクセスの計測</h2><p>どのゲームがどれくらい遊ばれているかを知り、改善に役立てるために、Googleアナリティクスを使っています。Cookieを使い、見たページ、遊んだゲームと遊び方、おおまかな地域、端末の種類などの情報がGoogleに送られます。名前は送りません。招待リンクの部屋番号も、送らない設定にしています。広告のための利用は切っています。ヨーロッパからのアクセスでは、計測用のCookieを使いません。</p><p>計測を止めたいときは、ブラウザでCookieを無効にするか、<a href="https://tools.google.com/dlpage/gaoptout?hl=ja">Googleのオプトアウト用アドオン</a>を使ってください。Googleでの扱いは<a href="https://policies.google.com/technologies/partner-sites?hl=ja">Googleの説明ページ</a>にあります。</p>
<h2>オンライン対戦</h2><p>離れた友達との対戦には、GoogleのFirebaseを使っています。対戦の内容、端末ごとに自動で付く番号、大富豪で入力した名前が送られ、同じ部屋の人に表示されます。名前には、本名ではなくニックネームを使ってください。</p>
<h2>端末に残る情報</h2><p>遊びかけの盤面と、音や言語などの設定は、お使いのブラウザに保存されます。ブラウザの閲覧データを消すと、いっしょに消えます。</p>
<h2>お問い合わせ</h2><p><a href="https://github.com/96sjhn9dcs-crypto/taimen-games/issues">GitHubの問い合わせページ</a>からお願いします。書いた内容は公開されるので、個人情報は書かないでください。</p>'''),
'en':('Privacy | Chabu Asobi','What information Chabu Asobi handles and why.','Privacy','''<p class="lead">You can play Chabu Asobi without an account. We never ask for your address or phone number.</p>
<h2>Visitor statistics</h2><p>We use Google Analytics to see which games people play, so we can improve them. It uses cookies and sends Google the pages you view, the games and modes you play, your approximate region and your device type. We do not send names, and we have set it up to leave out invite-link room codes. Use for advertising is switched off. For visitors in Europe, no analytics cookies are used.</p><p>To opt out, turn off cookies in your browser or use <a href="https://tools.google.com/dlpage/gaoptout?hl=en">Google's opt-out add-on</a>. Google explains how it uses the data on <a href="https://policies.google.com/technologies/partner-sites?hl=en">this page</a>.</p>
<h2>Online games</h2><p>Games with friends far away run on Google's Firebase. The moves, an automatic ID for each device and any name you type in Daifugo are sent and shown to people in the same room. Please use a nickname.</p>
<h2>Stored on your device</h2><p>Unfinished games and settings such as sound and language are saved in your browser. Clearing your browsing data removes them.</p>
<h2>Contact</h2><p>Use our <a href="https://github.com/96sjhn9dcs-crypto/taimen-games/issues">GitHub page</a>. Messages there are public, so please leave out personal details.</p>''')}
def path(slug,l): return ('en/' if l=='en' else '')+slug+'/'
def page(slug,l,title,desc,h1,body,faq=None,cta=None,game=None):
    o='en' if l=='ja' else 'ja';p=path(slug,l);up='../'*p.count('/');q='?lang='+l
    top=up+q;solo=f'{top}#solo-{game}';near=f'{top}#{game}'
    ld=[]
    if faq: ld.append({'@context':'https://schema.org','@type':'FAQPage','inLanguage':l,'mainEntity':[{'@type':'Question','name':a,'acceptedAnswer':{'@type':'Answer','text':b}} for a,b in faq]})
    if faq: body+=f'<h2>{"よくある質問" if l=="ja" else "Common questions"}</h2>'+''.join(f'<h3>{a}</h3><p>{b}</p>' for a,b in faq)
    if cta: body+=f'<section class="play"><h2>{cta[0]}</h2><p>{cta[1]}</p><div class="cta"><a class="btn" href="{solo}">{cta[2]}</a><a class="btn alt" href="{near}">{cta[3]}</a></div></section>'
    body=body.replace('@solo',solo);N={'ja':('ちゃぶあそび','マンカラの遊び方','ヨットの遊び方','プライバシー','English'),'en':('Chabu Asobi','Mancala rules','Yacht rules','Privacy','日本語')}[l]
    ga=f'''<script>try{{if(!localStorage.getItem('tm-nocount')){{window.dataLayer=[];function gtag(){{dataLayer.push(arguments)}}gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',region:['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IE','IT','LV','LT','LU','MT','NL','PL','PT','RO','SK','SI','ES','SE','IS','LI','NO','GB','CH']}});gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'granted'}});var c=function(u){{return u.split(/[?#]/)[0]}},l={{page_location:c(location.href),page_referrer:c(document.referrer)}};gtag('js',new Date());gtag('set',l);gtag('config','{GA}',{{page_location:l.page_location,page_referrer:l.page_referrer,allow_google_signals:false,allow_ad_personalization_signals:false}});var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id={GA}';document.head.appendChild(s)}}}}catch(e){{}}</script>''' if GA else ''
    img='og-en.png' if l=='en' else 'og.png'
    html=f'''<!DOCTYPE html>
<html lang="{l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{BASE}{p}"><link rel="alternate" hreflang="{l}" href="{BASE}{p}"><link rel="alternate" hreflang="{o}" href="{BASE}{path(slug,o)}">
<meta property="og:type" content="article"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{BASE}{p}"><meta property="og:image" content="{BASE}{img}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{up}favicon.png"><meta name="theme-color" content="#3a2618">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&display=swap" rel="stylesheet">
<style>{CSS}</style>{''.join('<script type="application/ld+json">'+json.dumps(x,ensure_ascii=False)+'</script>' for x in ld)}{ga}</head>
<body><header><div><a href="{top}">{N[0]}</a><a href="{up}{path(slug,o)}" lang="{o}">{N[4]}</a></div></header>
<main><h1>{h1}</h1>{body}</main>
<footer><div><a href="{up}{path('howto/mancala',l)}">{N[1]}</a><a href="{up}{path('howto/yacht',l)}">{N[2]}</a><a href="{up}{path('privacy',l)}">{N[3]}</a></div></footer></body></html>
'''
    f=os.path.join(ROOT,p,'index.html');os.makedirs(os.path.dirname(f),exist_ok=True);open(f,'w',encoding='utf8').write(html);return p
urls=['']
for (g,l),x in G.items(): urls.append(page('howto/'+g,l,x['t'],x['d'],x['h'],x['b'],x['faq'],x['cta'],g))
import re
if not GA: P={l:(t,d,h,re.sub(r'<h2>(アクセスの計測|Visitor statistics)</h2>.*?(?=<h2>)','',b,flags=re.S)) for l,(t,d,h,b) in P.items()}  # 計測していない間は、計測の説明を出さない
for l,(t,d,h,b) in P.items(): urls.append(page('privacy',l,t,d,h,b))
open(os.path.join(ROOT,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{BASE}{u}</loc></url>\n' for u in urls)+'</urlset>\n')
print('\n'.join(urls))
