#!/usr/bin/env python3
"""遊び方ページ・プライバシーページ・サイトマップを作る。
使い方: python3 tools/build.py
ドメインやGoogleアナリティクスを変えるときは、下の2行と index.html の GA を直す。"""
import json,math,os
BASE='https://chabuasobi.com/'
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
.cs{display:inline-flex;gap:2px;white-space:nowrap}.cs b{display:inline-grid;place-items:center;width:27px;height:36px;border-radius:5px;background:#fbf7ef;color:#1e1a16;font-size:14px;line-height:1.05;text-align:center}.cs b.r{color:#c41e1e}.cs b.x{opacity:.35}
.ib{display:inline-block}.act td:first-child{white-space:nowrap}.scr{overflow-x:auto}.bj{table-layout:fixed;font-size:14px;border-spacing:2px;border-collapse:separate}.bj th,.bj td{padding:6px 0;text-align:center!important;border:0;border-radius:5px}.bj tr>:first-child{width:64px;text-align:left!important;font-size:13px;line-height:1.25}.bj .H{background:#1f7a4d;color:#fff}.bj .S{background:#6b4a33;color:#fff}.bj .D{background:#ffd27a;color:#2a1408;font-weight:900}
.pcs{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:12px;margin:18px 0}.pc{background:var(--bg2);border-radius:16px;padding:14px}.pc h3{margin:0 0 6px}.pc p{font-size:15px;line-height:1.6;margin:8px 0 0}.pc div{display:flex;gap:12px}.pc figure{margin:0;flex:1}.pc figcaption{margin-top:4px;text-align:center}
.gl{list-style:none;padding:0;display:grid;gap:10px;margin:14px 0}.gl li{margin:0}.gl a{display:flex;align-items:center;gap:12px;background:var(--bg2);border-radius:16px;padding:12px 16px;color:var(--ink);text-decoration:none;line-height:1.5}.gl b{display:block;font-size:17px}.gl span{flex:1;font-size:15px;color:var(--soft)}.gl i{font-style:normal;font-weight:900;color:var(--wood);white-space:nowrap}
.sh{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:18px 0}.sh figure{margin:0}.sh img{display:block;width:100%;height:auto;border-radius:16px}.cr{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin:16px 0}.cr b{display:grid;place-items:center;min-width:38px;height:52px;padding:0 6px;border-radius:7px;background:#fffaf0;color:#1d1511;font-size:19px;box-shadow:0 2px 5px #0006}.cr b.r{color:#c8231c}.cr b.k{font-size:12px}.cr i{font-style:normal;font-weight:700;color:var(--wood);font-size:15px}.fd{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:18px 0}.fd.two{grid-template-columns:repeat(2,minmax(0,150px))}.fd figure{margin:0}.fd img{display:block;width:100%;height:auto;border-radius:8px}.fd figcaption b{display:block;color:var(--ink);font-size:16px}.scr{margin-bottom:16px}.lo td:last-child{text-align:left;white-space:normal}.lo td:first-child{width:34%}.mood td:last-child{text-align:left;white-space:normal}.mood td:first-child{width:46%}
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
R=[('エース〜シックス','Aces to Sixes','その目の合計','Total of that number','33352','3の欄なら9','9 in Threes'),('チョイス','Choice','5個の合計','Total of all five dice','24566','23','23'),('フォーダイス','Four of a Kind','同じ目が4個以上。5個の合計','Four or more the same. Total of all dice','55552','22','22'),('フルハウス','Full House','同じ目が3個と2個（5個とも同じ目でもよい）。5個の合計','Three of one and two of another, or five of a kind. Total of all dice','66644','26','26'),('S.ストレート','Small Straight','4つ続く目','Four in a row','12346','15','15'),('B.ストレート','Big Straight','5つ続く目','Five in a row','23456','30','30'),('ヨット','Yacht','5個とも同じ目','All five the same','44444','50','50')]
def tbl(l):
    H=('役','条件と点数','例') if l=='ja' else ('Box','What scores','Example')
    return '<table><thead><tr>'+''.join(f'<th>{x}</th>' for x in H)+'</tr></thead><tbody>'+''.join(f'<tr><td>{r[l=="en"]}</td><td>{r[2+(l=="en")]}</td><td>{dice(r[4])}<br>{r[5+(l=="en")]}{"点" if l=="ja" else " pts"}</td></tr>' for r in R)+'</tbody></table>'
G['yacht','ja']=dict(t='ヨット（サイコロ）のルールと役一覧｜点数とコツ',d='サイコロ5個で遊ぶ「ヨット」のルールを解説。役と点数の一覧、ボーナスの条件、勝つためのコツが分かります。登録なしで、そのままコンピュータと遊べます。',h='ヨットの遊び方',
faq=[('知っているヨットと点数が違うのはなぜ？','ヨットは点数の種類がいくつもあるからです。たとえば昔のルールには35点のボーナスがなく、ストレートは1〜5と2〜6の2種類で、どちらも30点でした。友達と遊ぶときは、始める前に点数をそろえておきましょう。'),('ヨットとヤッツィーの違いは？','ヤッツィーは、ヨットをもとにしたとされる、よく似たゲームです。「スリーカード」を加えた13の欄があり、フルハウスは25点、ストレートは30点と40点で固定です。'),('役ができなかったら？','空いている欄を1つ選んで、0点を入れます。1回の番で必ず1つの欄を埋めます。'),('同じ目が5個のとき、フルハウスになる？','「ちゃぶあそび」では、なります。5個の目の合計が点になります。ヨットの欄が空いていれば、50点のヨットに入れるほうが得です。ここはルールによって違うので、友達と遊ぶときは先に決めておきましょう。')],
b=f'''<p class="lead">ヨットは、5個のサイコロで役を作り、合計点を競うゲームです。運だけでなく、どの目を残し、どこに点を入れるかで差がつきます。</p>
<p>ヨットには公式の統一ルールがなく、点数は本やゲームによって少し違います。ここでは「ちゃぶあそび」で使っているルールを説明します。</p>
<div class="cta"><a class="btn" href="@solo">コンピュータと遊ぶ</a><a class="btn alt" href="#hands">役の一覧を見る</a></div>
<h2>1回の番の流れ</h2><ol><li>サイコロを5個とも振ります。</li><li>残したいサイコロを選び、ほかを振り直します。振れるのは最初を含めて3回までです。</li><li>空いている欄を1つ選んで、点を入れます。一度使った欄は変えられません。</li></ol><p>欄は12個あります。2人とも全部埋めたら終わりで、合計点の高い方が勝ちです。</p>
<h2 id="hands">役と点数の一覧</h2>{tbl('ja')}
<h3>ボーナスは35点</h3><p>エースからシックスまでの合計が63点以上になると、35点が加わります。それぞれの目を3個ずつそろえると、ちょうど63点です。</p>
<h2>勝つためのコツ</h2><ul><li><b>5と6は4個を狙う。</b>大きい目で多めに取っておくと、1や2が少なくてもボーナスに届きます。</li><li><b>エースの欄は逃げ場にする。</b>うまくいかなかったときに使えば、失う点が少なくて済みます。</li><li><b>チョイスは後まで残す。</b>どんな目でも点が入るので、困ったときに助かります。</li><li><b>ヨットを追いかけすぎない。</b>3回とも狙い続けても、そろうのは22回に1回ほどです。同じ目が3個そろってから考えても遅くありません。</li></ul>''',
cta=('役を覚えたら、振ってみよう','カップを振って、赤いマットにサイコロを転がします。登録はいりません。','コンピュータと遊ぶ','2人で向かい合って遊ぶ'))
G['yacht','en']=dict(t='Yacht Dice Game Rules: Scoring Chart and Tips',d='How to play Yacht with five dice: the turn order, every scoring box with examples, the 35-point bonus and simple strategy. Then play free against the computer.',h='How to play Yacht',
faq=[('Why are these scores different from the ones I know?','Yacht has several scoring systems. Older rules, for example, have no 35-point bonus, and their two straights (1 to 5 and 2 to 6) both score 30. Agree on the scores before you play.'),('What is the difference between Yacht and Yahtzee?','Yahtzee is a close relative with 13 boxes. It adds Three of a Kind and gives fixed scores: 25 for a Full House, 30 and 40 for the straights.'),('What if my dice fit nothing?','Pick an open box and score zero. You must fill exactly one box each turn.'),('Does five of a kind count as a Full House?','Yes, in Chabu Asobi. It scores the total of all five dice. If your Yacht box is still open, use that instead for 50 points. Rules differ here, so agree with your friend before you play.')],
b=f'''<p class="lead">Yacht is a dice game. Roll five dice, build hands and add up your points. Luck helps, but which dice you keep and which box you fill decide the game.</p>
<p>Yacht has no single official rule set, and scores vary a little from place to place. This page explains the rules used in Chabu Asobi, for two players.</p>
<div class="cta"><a class="btn" href="@solo">Play the computer</a><a class="btn alt" href="#hands">See the scoring chart</a></div>
<h2>Your turn</h2><ol><li>Roll all five dice.</li><li>Keep any you like and roll the rest again. You get three rolls in total.</li><li>Choose one open box and score it. A box can be used only once.</li></ol><p>There are 12 boxes. When both players have filled them all, the higher total wins.</p>
<h2 id="hands">Scoring chart</h2>{tbl('en')}
<h3>The 35-point bonus</h3><p>Score 63 or more in total from Aces to Sixes and you get 35 extra points. Three of each number comes to exactly 63.</p>
<h2>Tips for winning</h2><ul><li><b>Aim for four 5s or 6s.</b> Extra points there make up for a poor score in Aces or Twos.</li><li><b>Use Aces as your escape.</b> When a turn goes wrong, that box costs you the least.</li><li><b>Save Choice for later.</b> It scores with any dice, so it rescues a bad roll.</li><li><b>Don't chase the Yacht.</b> Even if you go for it on all three rolls, it comes about once in 22 turns. Wait until you have three of a kind.</li></ul>''',
cta=('Know the boxes? Roll','Shake the cup and throw the dice onto the mat. No sign-up needed.','Play the computer','Play face to face'))
# ---------- テキサスホールデム ----------
def cards(t,l='ja',off=()):
    """'SA H10' のように書く。off は薄く出す札の番号"""
    U={'S':'♠','H':'♥','D':'♦','C':'♣'};q=t.split()
    return f'<span class="cs" role="img" aria-label="{" ".join(U[c[0]]+c[1:] for c in q)}">'+''.join(f'<b class="{"r" if c[0] in "HD" else ""}{" x" if i in off else ""}">{c[1:]}<br>{U[c[0]]}&#xFE0E;</b>' for i,c in enumerate(q))+'</span>'
PK=[('ロイヤルフラッシュ','Royal flush','同じマークの10・J・Q・K・A','10, J, Q, K, A in one suit','S10 SJ SQ SK SA',(),'0.003%'),('ストレートフラッシュ','Straight flush','同じマークで、数字が5つ続く','Five in a row in one suit','H5 H6 H7 H8 H9',(),'0.03%'),('フォーカード','Four of a kind','同じ数字が4枚','Four of the same rank','SQ HQ DQ CQ D7',(4,),'0.17%'),('フルハウス','Full house','同じ数字が3枚と2枚','Three of one rank, two of another','S8 H8 C8 DK CK',(),'2.6%'),('フラッシュ','Flush','同じマークが5枚','Five cards of one suit','D2 D6 D9 DJ DA',(),'3.0%'),('ストレート','Straight','数字が5つ続く（マークは自由）','Five in a row, any suits','S4 D5 C6 H7 S8',(),'4.6%'),('スリーカード','Three of a kind','同じ数字が3枚','Three of the same rank','S9 H9 D9 C4 SK',(3,4),'4.8%'),('ツーペア','Two pair','ペアが2組','Two pairs','SA CA D6 H6 SJ',(4,),'23.5%'),('ワンペア','One pair','ペアが1組','One pair','H10 C10 S3 D7 CQ',(2,3,4),'43.8%'),('ハイカード','High card','どの役もない。一番高い札で比べる','None of the above','SA D9 C7 H4 S2',(1,2,3,4),'17.4%')]
def pktbl(l):
    e=l=='en';H=('役','例','できる確率') if not e else ('Hand','Example','Chance')
    return '<table><thead><tr>'+''.join(f'<th>{x}</th>' for x in H)+'</tr></thead><tbody>'+''.join(f'<tr><td>{i+1}. {r[e]}<br><small style="font-weight:500;color:var(--soft)">{r[2+e]}</small></td><td>{cards(r[4],l,r[5])}</td><td>{r[6]}</td></tr>' for i,r in enumerate(PK))+'</tbody></table>'
SHD=[('SA HA','85%','49%'),('SK HK','82%','43%'),('SA SK','67%','31%'),('S7 H7','66%','22%'),('SK HQ','61%','25%'),('SJ S10','57%','25%'),('S7 H2','35%','9%')]
def shtbl(l):
    H=('手札','相手1人','相手5人') if l=='ja' else ('Your cards','1 opponent','5 opponents')
    return '<table><thead><tr>'+''.join(f'<th>{x}</th>' for x in H)+'</tr></thead><tbody>'+''.join(f'<tr><td>{cards(a,l)}</td><td>{b}</td><td>{c}</td></tr>' for a,b,c in SHD)+'</tbody></table>'
G['holdem','ja']=dict(t='テキサスホールデムのルールと役の強さ一覧｜初心者向け',d='テキサスホールデムのルールを初心者向けに解説。役の強さの一覧と確率、ゲームの流れ、コールやレイズの意味、勝つためのコツが分かります。登録なしで、そのままコンピュータと遊べます。',h='<span class="ib">テキサスホールデムの</span><span class="ib">遊び方</span>',
faq=[('同じ役になったら、どちらが勝ち？','役を作っている数字が大きい方の勝ちです。それも同じなら、残りの札の大きい方から順に比べます。この札を「キッカー」と呼びます。5枚すべての数字が同じなら引き分けで、ポットを分けます。マークに強い弱いはありません。'),('手札の2枚は必ず使う？','使わなくても大丈夫です。手札と場札の7枚から、一番強くなる5枚を選びます。場札の5枚だけで役を作ることもあります。'),('Aはどちら側に数える？','一番強い札です。ストレートのときだけ、A・2・3・4・5のように1としても使えます。Q・K・A・2・3のように、間につなぐことはできません。'),('何人で遊ぶゲーム？','一般には2〜10人です。6人か9人のテーブルがよくあります。「ちゃぶあそび」では、コンピュータ戦とオンラインが2〜6人、1台を挟むときが2人です。'),('お金を賭けるの？','「ちゃぶあそび」では賭けません。使うのはゲーム内のチップだけで、お金に換えることもできません。')],
b=f"""<p class="lead">テキサスホールデムは、自分だけの2枚と、みんなで使う5枚を組み合わせて役を作るポーカーです。強い役ができなくても、相手を全員降ろせば勝てます。</p>
<div class="cta"><a class="btn" href="@solo">コンピュータと遊ぶ</a><a class="btn alt" href="#hands">役の強さを見る</a></div>
<h2 id="hands">役の強さ一覧</h2><p>上にあるほど強い役です。確率は、7枚全部を見たときに、その役が一番強い役になる割合です。</p>{pktbl('ja')}
<h2>ゲームの流れ</h2><p>1回の勝負を「ハンド」と呼びます。賭けるタイミングは4回あります。</p>
<ol><li><b>参加費を出す。</b>ディーラーの隣から順に2人が、決まった額（ブラインド）を先に出します。2人だけのときは、ディーラーと相手が出します。</li><li><b>プリフロップ。</b>1人に2枚ずつ配られます。手札だけを見て、最初の賭けをします。</li><li><b>フロップ。</b>場に3枚開き、2回目の賭けをします。</li><li><b>ターン。</b>4枚目が開き、3回目の賭けをします。</li><li><b>リバー。</b>5枚目が開き、最後の賭けをします。</li><li><b>ショーダウン。</b>残った人が手札を見せ、一番強い役の人がポットを取ります。</li></ol>
<p>途中で1人を残して全員が降りたら、その時点で終わりです。手札は見せません。</p>
<h2>自分の番でできること</h2><table class="act"><tbody><tr><td>チェック</td><td style="text-align:left;white-space:normal">賭けずに次の人へ回す。追加で出すチップがいらないときだけ</td></tr><tr><td>ベット</td><td style="text-align:left;white-space:normal">その回で最初に賭ける</td></tr><tr><td>コール</td><td style="text-align:left;white-space:normal">前の人と同じ額を出して続ける</td></tr><tr><td>レイズ</td><td style="text-align:left;white-space:normal">前の人より多く出す</td></tr><tr><td>フォールド</td><td style="text-align:left;white-space:normal">降りる。それまでに出したチップは戻らない</td></tr><tr><td>オールイン</td><td style="text-align:left;white-space:normal">持っているチップを全部出す</td></tr></tbody></table>
<h2>役の決まり方の例</h2><p>場に {cards('S9 H9 D4 CK S2')} が出たとします。</p><ul><li>あなたが {cards('HK D7')} なら、Kと9の<b>ツーペア</b>。</li><li>相手が {cards('C9 D3')} なら、9の<b>スリーカード</b>。相手の勝ちです。</li></ul>
<h2>最初の2枚の勝ちやすさ</h2><p>だれも降りずに最後まで進んだときの、勝率の目安です。相手の手札はランダムとしています。</p>{shtbl('ja')}<p style="margin-top:12px">人数が増えるほど、勝率は下がります。6人のテーブルでは、手札をよく選ぶことが大切です。</p>
<h2>勝つためのコツ</h2><ul><li><b>弱い手札は早めに降りる。</b>ペアや、10以上の札が2枚そろったときを中心に参加すると、迷う場面が減ります。</li><li><b>順番が後ろのときは、少し広げる。</b>ほかの人の動きを見てから決められるので有利です。</li><li><b>強い手はしっかり賭ける。</b>あと1枚で役ができる相手に、安く引かせないためです。</li><li><b>「あと1枚」の確率を知っておく。</b>フロップで同じマークが4枚あるとき、リバーまでにフラッシュになるのは約35%です。両側に伸びるストレート待ちは約31%です。</li><li><b>はったりは相手が少ないときに。</b>人数が多いと、だれかが強い手を持っていることが増えます。</li></ul>
<h2>「ちゃぶあそび」でのルール</h2><p>全員1000チップから始め、全15ハンドでチップが一番多い人の勝ちです。ブラインドは5ハンドごとに2倍になります。相手のコンピュータは、慎重なカメや強気なトラなど、5匹の性格の違うキャラが相手をします。</p>""",
cta=('さっそく遊んでみよう','役の一覧を見ながらでも大丈夫。相手は1〜5人、強さは7段階から選べます。登録はいりません。','コンピュータと遊ぶ','友達とオンラインで遊ぶ','far'))
G['holdem','en']=dict(t='Texas Hold’em Rules for Beginners: Poker Hand Rankings',d='Learn Texas Hold’em: poker hand rankings with odds, the four betting rounds, what check, call and raise mean, and simple tips. Then play free against the computer.',h='How to play Texas Hold’em',
faq=[('What if two players have the same hand?','The higher ranks in the hand win. If those match too, compare the remaining cards from the highest down; these are called kickers. If all five ranks match, the pot is split. Suits have no order.'),('Do I have to use both of my cards?','No. Your hand is the best five of the seven cards: your two plus the five on the table. You can even play all five from the table.'),('Is an ace high or low?','It is the highest card. In a straight it can also count as one, as in A-2-3-4-5. It cannot sit in the middle, so Q-K-A-2-3 is not a straight.'),('How many people can play?','Usually two to ten, and tables of six or nine are the most common. In Chabu Asobi, solo and online games seat two to six, and one shared phone seats two.'),('Is real money involved?','Not in Chabu Asobi. The chips exist only in the game and cannot be exchanged for money.')],
b=f"""<p class="lead">In Texas Hold’em you combine two private cards with five shared ones to make the best poker hand. You can also win with nothing at all, if everyone else folds.</p>
<div class="cta"><a class="btn" href="@solo">Play the computer</a><a class="btn alt" href="#hands">See the hand rankings</a></div>
<h2 id="hands">Poker hand rankings</h2><p>Strongest first. The chance is how often each one is your best hand once all seven cards are out.</p>{pktbl('en')}
<h2>How a hand plays out</h2><p>There are four rounds of betting.</p>
<ol><li><b>Blinds.</b> Two players next to the dealer put in small forced bets. With only two players, that is the dealer and the opponent.</li><li><b>Preflop.</b> Everyone gets two cards and bets on those alone.</li><li><b>Flop.</b> Three shared cards open, followed by more betting.</li><li><b>Turn.</b> A fourth card, and a third round of betting.</li><li><b>River.</b> The fifth card and the last round of betting.</li><li><b>Showdown.</b> Players still in show their cards, and the best hand takes the pot.</li></ol>
<p>If everyone but one player folds, the hand ends there and no cards are shown.</p>
<h2>What you can do on your turn</h2><table class="act"><tbody><tr><td>Check</td><td style="text-align:left;white-space:normal">Pass without betting, when you have nothing to call</td></tr><tr><td>Bet</td><td style="text-align:left;white-space:normal">Make the first bet of the round</td></tr><tr><td>Call</td><td style="text-align:left;white-space:normal">Match the current bet and stay in</td></tr><tr><td>Raise</td><td style="text-align:left;white-space:normal">Bet more than the current bet</td></tr><tr><td>Fold</td><td style="text-align:left;white-space:normal">Drop out and give up what you have put in</td></tr><tr><td>All in</td><td style="text-align:left;white-space:normal">Bet every chip you have</td></tr></tbody></table>
<h2>An example</h2><p>Say the table shows {cards('S9 H9 D4 CK S2')}.</p><ul><li>With {cards('HK D7')} you have <b>two pair</b>, kings and nines.</li><li>An opponent with {cards('C9 D3')} has <b>three of a kind</b> and wins.</li></ul>
<h2>How good are your first two cards?</h2><p>These are rough win rates if nobody folds and the other hands are random.</p>{shtbl('en')}<p style="margin-top:12px">The more opponents, the lower your chances, so be choosy at a table of six.</p>
<h2>Tips for winning</h2><ul><li><b>Fold weak cards early.</b> Stick mostly to pairs and two cards of ten or higher, and decisions get easier.</li><li><b>Play a few more hands when you act late.</b> Seeing what others do first is an advantage.</li><li><b>Bet your strong hands.</b> Make opponents pay to draw the card they need.</li><li><b>Know the odds of one more card.</b> With four cards of a suit on the flop, you make a flush by the river about 35% of the time. An open-ended straight draw gets there about 31% of the time.</li><li><b>Bluff when few players are left.</b> In a crowd, someone usually has something.</li></ul>
<h2>Rules in Chabu Asobi</h2><p>Everyone starts with 1,000 chips, and whoever has the most after 15 hands wins. The blinds double every five hands. Your computer opponents are five animals with their own styles, from a careful turtle to a bold tiger.</p>""",
cta=('Try a hand with the chart nearby','Choose one to five opponents and seven levels. No sign-up needed.','Play the computer','Play friends online','far'))

# ---------- ブラックジャック ----------
# 目安の表は、このゲームのルール（1組52枚を毎回配り直し、ディーラーは17以上で止まる、2枚目は後から引く、スプリットなし）で期待値を計算したもの
BJT=[('8以下','8 or less','HHHHHHHHHH'),('9','9','DDDDDHHHHH'),('10','10','DDDDDDDDHH'),('11','11','DDDDDDDDHH'),('12','12','HHSSSHHHHH'),('13〜16','13 to 16','SSSSSHHHHH'),('17以上','17 or more','SSSSSSSSSS'),('A＋A','A + A','HHHDDHHHHH'),('A＋2〜5','A + 2 to 5','HHDDDHHHHH'),('A＋6','A + 6','DDDDDHHHHH'),('A＋7','A + 7','SDDDDSSHHS'),('A＋8・9','A + 8, 9','SSSSSSSSSS')]
def bjtbl(l):
    N={'H':'引','S':'止','D':'倍'} if l=='ja' else {'H':'H','S':'S','D':'D'}
    return '<div class="scr"><table class="bj"><thead><tr><th>'+('自分＼親' if l=='ja' else 'You / dealer')+'</th>'+''.join(f'<th>{u}</th>' for u in '2 3 4 5 6 7 8 9 10 A'.split())+'</tr></thead><tbody>'+''.join(f'<tr><td>{r[l=="en"]}</td>'+''.join(f'<td class="{c}">{N[c]}</td>' for c in r[2])+'</tr>' for r in BJT)+'</tbody></table></div>'
G['blackjack','ja']=dict(t='ブラックジャックのルールと「引く・止める」の目安表',d='ブラックジャックのルールを初心者向けに解説。カードの数え方、ダブル、ディーラーの動き、いつ引いていつ止めるかの早見表が分かります。登録なしで、そのまま遊べます。',h='ブラックジャックの遊び方',
faq=[('ほかの人の手札は見えていいの？','はい。参加者のカードは表向きに配るのが一般的です。全員の相手はディーラーなので、見えても困りません。'),('AとJ・Q・Kはいくつ？','J・Q・Kは10です。Aは1か11の、都合のよい方で数えます。Aと6なら7か17です。もう1枚引いて21を超えるときは、Aを1として数え直します。'),('10とAの2枚と、3枚で21になった手はどちらが強い？','最初の2枚で21になる「ブラックジャック」の方が強い手です。3枚以上の21は、ディーラーがブラックジャックだと負けます。'),('スプリットやインシュランスはある？','「ちゃぶあそび」にはありません。スプリットは、同じ数字の2枚を2つの手に分ける遊び方です。カジノなどでは使えることが多いです。'),('お金を賭けるの？','賭けません。使うのはゲーム内のチップだけで、お金に換えることもできません。')],
b=f"""<p class="lead">ブラックジャックは、カードの合計を21に近づけて、ディーラーに勝つゲームです。21を超えたら、その場で負けです。</p>
<div class="cta"><a class="btn" href="@solo">すぐに遊ぶ</a><a class="btn alt" href="#chart">早見表を見る</a></div>
<h2>カードの数え方</h2><ul><li>2〜10は、そのままの数です。</li><li>J・Q・Kは、どれも10です。</li><li>Aは、1か11の都合のよい方で数えます。</li></ul><p>たとえば {cards('SK H7')} は17、{cards('DA C6')} は7か17、{cards('SA HQ')} は21です。</p>
<h2>1回の流れ</h2><ol><li>賭けるチップを決めます。</li><li>自分に2枚、ディーラーに1枚、表向きに配られます。</li><li>「もう1枚」か「止める」を選びます。21を超えたら<b>バースト</b>で、すぐに負けです。</li><li>全員が終わると、ディーラーが引きます。<b>合計が17以上になるまで必ず引き</b>、17以上になったら止まります。</li><li>ディーラーより21に近ければ勝ちです。同じ数なら引き分けで、チップは戻ります。</li></ol>
<h2>もらえるチップ</h2><table><tbody><tr><td>勝ち</td><td>賭けた分と同じだけ増える</td></tr><tr><td>ブラックジャック</td><td>賭けた分の1.5倍増える</td></tr><tr><td>引き分け</td><td>増えも減りもしない</td></tr><tr><td>負け・バースト</td><td>賭けた分がなくなる</td></tr></tbody></table>
<p style="margin-top:12px"><b>ブラックジャック</b>は、最初の2枚で21になることです。<b>ダブル</b>は、賭けを2倍にして、あと1枚だけ引く選び方です。最初の2枚のときだけ使えます。</p>
<h2 id="chart">「引く・止める」の早見表</h2><p>左が自分の合計、上がディーラーの見えている1枚です。J・Q・Kは10の列を見てください。</p>{bjtbl('ja')}
<p style="margin-top:12px"><b>引</b>＝もう1枚、<b>止</b>＝止める、<b>倍</b>＝ダブル。ダブルが使えないときは、もう1枚引きます。ただし「A＋7」の「倍」は、使えないなら止めてください。</p>
<p>この表は、「ちゃぶあそび」のルールで、最初の2枚から一番損の少ない選び方を計算したものです。3枚以上のときも同じように使えます。「12で相手が3」と「16で相手が10」だけは、引いても止めてもほぼ同じです。カジノなどルールが違う場所では、少し変わります。</p>
<h3>覚えるなら、この3つ</h3><ul><li><b>11以下は必ず引く。</b>何を引いても21を超えません。</li><li><b>12〜16は、ディーラーを見る。</b>2〜6なら止め、7以上なら引きます。12のときだけ、相手が2か3なら引きます。</li><li><b>17以上は止める。</b>ただし、Aを11と数えた17は引きます。同じく18も、相手が9か10なら引きます。</li></ul>
<h2>なぜ2〜6が弱いの？</h2><p>ディーラーは17以上になるまで引き続けるので、中途半端な数から始まると21を超えやすいからです。見えている1枚ごとの、バーストする割合はこうなります。</p>
<table><thead><tr><th>ディーラーの札</th><th>バーストする割合</th></tr></thead><tbody><tr><td>2・3</td><td>35〜38%</td></tr><tr><td>4・5・6</td><td>40〜43%</td></tr><tr><td>7・8・9</td><td>23〜26%</td></tr><tr><td>10・J・Q・K</td><td>21%</td></tr><tr><td>A</td><td>12%</td></tr></tbody></table>
<p style="margin-top:12px">相手が弱いときは、無理に引かず、自滅を待つのが基本です。</p>
<h2>「ちゃぶあそび」でのルール</h2><p>100チップから始め、10回終わったときに一番多い人の勝ちです。2〜6人でタヌキのディーラーに挑みます。カードは1組52枚を毎回配り直すので、前の回に出た札を覚えておく必要はありません。</p>""",
cta=('早見表を試してみよう','2〜6人でディーラーに挑みます。登録はいりません。','コンピュータと並んで遊ぶ','友達とオンラインで遊ぶ','far'))
G['blackjack','en']=dict(t='How to Play Blackjack: Rules and a Hit-or-Stand Chart',d='Blackjack rules for beginners: card values, doubling, what the dealer must do, and a simple chart for when to hit or stand. Then play free, with no sign-up.',h='How to play blackjack',
faq=[('Is it OK to see other players’ cards?','Yes. Players’ cards are usually dealt face up. Everyone plays against the dealer, so it does no harm.'),('What are aces and face cards worth?','J, Q and K are worth 10. An ace is 1 or 11, whichever helps you. An ace and a six is 7 or 17, and if another card would take you past 21, the ace simply counts as 1.'),('Does an ace and a ten beat a three-card 21?','Yes. A blackjack is 21 with your first two cards, and it beats any other 21.'),('Can I split pairs or take insurance?','Not in Chabu Asobi. Splitting means turning a pair into two separate hands, and many casinos allow it.'),('Is real money involved?','No. The chips exist only in the game and cannot be exchanged for money.')],
b=f"""<p class="lead">In blackjack you try to get closer to 21 than the dealer. Go over 21 and you lose on the spot.</p>
<div class="cta"><a class="btn" href="@solo">Play now</a><a class="btn alt" href="#chart">See the chart</a></div>
<h2>Card values</h2><ul><li>2 to 10 count as their number.</li><li>J, Q and K all count as 10.</li><li>An ace counts as 1 or 11, whichever is better.</li></ul><p>So {cards('SK H7')} is 17, {cards('DA C6')} is 7 or 17, and {cards('SA HQ')} is 21.</p>
<h2>How a round works</h2><ol><li>Choose your bet.</li><li>You get two cards and the dealer gets one, all face up.</li><li>Hit to take another card or stand to stop. Go over 21 and you <b>bust</b> and lose at once.</li><li>When everyone is done, the dealer draws. The dealer <b>must draw until reaching 17 or more</b>, then stops.</li><li>Finish closer to 21 than the dealer to win. A tie is a push, and you keep your bet.</li></ol>
<h2>What you win</h2><table><tbody><tr><td>Win</td><td>Your bet</td></tr><tr><td>Blackjack</td><td>1.5 times your bet</td></tr><tr><td>Push</td><td>Nothing won or lost</td></tr><tr><td>Lose or bust</td><td>You lose your bet</td></tr></tbody></table>
<p style="margin-top:12px">A <b>blackjack</b> is 21 with your first two cards. To <b>double</b>, you double your bet and take exactly one more card. You can do it only on your first two cards.</p>
<h2 id="chart">When to hit or stand</h2><p>Find your total on the left and the dealer’s face-up card along the top. Use the 10 column for J, Q and K.</p>{bjtbl('en')}
<p style="margin-top:12px"><b>H</b> = hit, <b>S</b> = stand, <b>D</b> = double. If you can’t double, hit instead. The exception is A + 7, where you should stand.</p>
<p>We calculated this chart from the first two cards, using the rules in Chabu Asobi. It works for three or more cards too, though with 12 against a 3 or 16 against a 10, hitting and standing are then almost equally good. Casinos with other rules will differ a little.</p>
<h3>Three rules to remember</h3><ul><li><b>Always hit 11 or less.</b> No card can take you over 21.</li><li><b>With 12 to 16, look at the dealer.</b> Stand against 2 to 6 and hit against 7 or higher. With exactly 12, hit against 2 or 3 as well.</li><li><b>Stand on 17 or more.</b> The exceptions count an ace as 11: always take another card on that 17, and on that 18 if the dealer shows 9 or 10.</li></ul>
<h2>Why 2 to 6 is bad for the dealer</h2><p>The dealer has to keep drawing until 17, so starting from a middling card often ends in a bust. This is how often it happens for each face-up card.</p>
<table><thead><tr><th>Dealer shows</th><th>Busts</th></tr></thead><tbody><tr><td>2, 3</td><td>35 to 38%</td></tr><tr><td>4, 5, 6</td><td>40 to 43%</td></tr><tr><td>7, 8, 9</td><td>23 to 26%</td></tr><tr><td>10, J, Q, K</td><td>21%</td></tr><tr><td>A</td><td>12%</td></tr></tbody></table>
<p style="margin-top:12px">When the dealer looks weak, play it safe and let them bust.</p>
<h2>Rules in Chabu Asobi</h2><p>You start with 100 chips, and whoever has the most after 10 rounds wins. Two to six players take on a raccoon dog dealer. All 52 cards are reshuffled every round, so there is no need to remember what came before.</p>""",
cta=('Try it with the chart nearby','Two to six players against the dealer. No sign-up needed.','Play with the computer','Play friends online','far'))

# ---------- 将棋 ----------
# 動き：step=1マス、slide=何マスでも（行, 列）。上が相手側
_O=[(-1,0),(1,0),(0,-1),(0,1)];_X=[(-1,-1),(-1,1),(1,-1),(1,1)];_G=[(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,0)]
SM={'K':(_O+_X,[]),'R':([],_O),'B':([],_X),'G':(_G,[]),'S':([(-1,-1),(-1,0),(-1,1),(1,-1),(1,1)],[]),'N':([(-2,-1),(-2,1)],[]),'L':([],[(-1,0)]),'P':([(-1,0)],[]),'+R':(_X,_O),'+B':(_O,_X),'+S':(_G,[]),'+N':(_G,[]),'+L':(_G,[]),'+P':(_G,[])}
SN={'K':'玉','R':'飛','B':'角','G':'金','S':'銀','N':'桂','L':'香','P':'歩','+R':'龍','+B':'馬','+S':'全','+N':'圭','+L':'杏','+P':'と'}
def koma(x,y,z,k,flip=False,name=None):
    a=z/2;pts=[(0,-.46),(.32,-.34),(.42,.46),(-.42,.46),(-.32,-.34)]
    return f'<g transform="translate({x+a:.1f} {y+a:.1f}){" rotate(180)" if flip else ""}"><polygon points="{" ".join(f"{u*z:.1f},{v*z:.1f}" for u,v in pts)}" fill="#f4d79a" stroke="#7a5426" stroke-width="1.2"/><text y="{z*.24:.1f}" text-anchor="middle" font-size="{z*.56:.1f}" font-weight="900" fill="{"#c41e1e" if k[0]=="+" else "#22160c"}">{name or SN[k]}</text></g>'
def smove(k,alt):
    z=30;o=f'<svg viewBox="-1 -1 152 152" role="img" aria-label="{alt}"><rect width="150" height="150" fill="#e8c57f"/>'+''.join(f'<path d="M{i*z} 0V150M0 {i*z}H150" stroke="#8a6430"/>' for i in range(6))
    st,sl=SM[k]
    for r,c in st:o+=f'<circle cx="{(2+c)*z+15}" cy="{(2+r)*z+15}" r="7.5" fill="#d3401a"/>'
    for r,c in sl:
        x,y=75+c*19,75+r*19;X,Y=75+c*67,75+r*67;n=math.hypot(r,c);u,v=c/n,r/n
        o+=f'<path d="M{x} {y}L{X-u*6:.1f} {Y-v*6:.1f}" stroke="#d3401a" stroke-width="5"/><path d="M{X:.1f} {Y:.1f}L{X-u*13-v*7:.1f} {Y-v*13+u*7:.1f}L{X-u*13+v*7:.1f} {Y-v*13-u*7:.1f}z" fill="#d3401a"/>'
    return o+koma(60,60,30,k)+'</svg>'
def sboard(l):
    z=36;m=22;W=9*z+m*2;bk='LNSGKGSNL';o=f'<svg viewBox="0 0 {W} {W}" role="img" aria-label="{"将棋の最初の並べ方" if l=="ja" else "Shogi starting position"}"><rect width="{W}" height="{W}" rx="10" fill="#c8955a"/><rect x="{m}" y="{m}" width="{9*z}" height="{9*z}" fill="#e8c57f"/>'
    o+=''.join(f'<path d="M{m+i*z} {m}v{9*z}M{m} {m+i*z}h{9*z}" stroke="#5b3d1a"/>' for i in range(10))+f'<path d="M{m} {m+3*z}h{9*z}M{m} {m+6*z}h{9*z}" stroke="#d3401a" stroke-width="2.5" stroke-dasharray="6 5"/>'
    for i in range(9):o+=f'<text x="{m+i*z+z/2}" y="15" text-anchor="middle" font-size="12" font-weight="700" fill="#2a1408">{9-i}</text><text x="{W-11}" y="{m+i*z+z/2+4}" text-anchor="middle" font-size="12" font-weight="700" fill="#2a1408">{"一二三四五六七八九"[i] if l=="ja" else i+1}</text>'
    P=lambda r,c,k,f:koma(m+c*z,m+r*z,z,k,f,'王' if k=='K' and f else None)
    for c,k in enumerate(bk):o+=P(0,c,k,True)+P(8,c,k,False)+P(2,c,'P',True)+P(6,c,'P',False)
    return o+P(1,1,'R',True)+P(1,7,'B',True)+P(7,1,'B',False)+P(7,7,'R',False)+'</svg>'
SP=[('K','玉将・王将','King','まわりの8マスに1つ動けます。取られそうになったら、必ず守ります。','One square in any direction. When it is attacked, you must respond.'),('R','飛車','Rook','縦と横に、何マスでも。一番強い攻め駒です。成ると「龍王（龍）」になり、ななめにも1マス動けます。','Any distance up, down or sideways. Your strongest attacker. Promoted, it also moves one square diagonally.'),('B','角行','Bishop','ななめに、何マスでも。成ると「龍馬（馬）」になり、縦と横にも1マス動けます。','Any distance diagonally. Promoted, it also moves one square up, down or sideways.'),('G','金将','Gold','真横・真後ろと、前の3方向。玉の守りと、最後の詰めで活躍します。成りはありません。','One square forward, sideways, straight back or diagonally forward. Great for defence and for checkmate. It does not promote.'),('S','銀将','Silver','前の3方向と、ななめ後ろ。攻めの中心になります。成ると金と同じ動きです。','One square straight ahead or diagonally. Promoted, it moves like a gold.'),('N','桂馬','Knight','2マス前の、左右どちらか。ほかの駒を飛び越えられます。戻れません。成ると金と同じ動きです。','Two squares ahead and one to the side, jumping over pieces. It cannot go back. Promoted, it moves like a gold.'),('L','香車','Lance','前に、何マスでも。戻れません。成ると金と同じ動きです。','Any distance straight ahead, never back. Promoted, it moves like a gold.'),('P','歩兵','Pawn','前に1マスだけ。成ると「と金」になり、金と同じ動きになります。','One square straight ahead. Promoted, it moves like a gold.')]
def pieces(l):
    e=l=='en';o='<div class="pcs">'
    for k,j,en,tj,te in SP:
        nm=f'{en} ({SN[k]})' if e else j;pr='+'+k
        a=(f'How the {en.lower()} moves' if e else f'{j}の動き')
        o+=f'<section class="pc"><h3>{nm}</h3><div><figure>{smove(k,a)}<figcaption>{"Normal" if e else "そのまま"}</figcaption></figure>'+(f'<figure>{smove(pr,a+(", promoted" if e else "（成り）"))}<figcaption>{"Promoted" if e else "成り"}</figcaption></figure>' if pr in SM else '<figure></figure>')+f'</div><p>{te if e else tj}</p></section>'
    return o+'</div>'
def pic(k,alt,cap): return f'<figure><img src="@up/img/{k}.webp" width="480" height="837" loading="lazy" alt="{alt}"><figcaption>{cap}</figcaption></figure>'
G['shogi','ja']=dict(t='将棋のルールと駒の動かし方｜図解で初心者向け',d='将棋のルールを図で解説。駒の動かし方と並べ方、成り、持ち駒、二歩などの反則、コツまで。スマホ1台を挟んだ2人対戦も、コンピュータとの対局も、登録なしの無料で遊べます。',h='将棋のルールと駒の動かし方',
faq=[('先手と後手はどう決める？','ふつうは「振り駒」で決めます。歩を5枚振って、「歩」が多く出たら振った人が先手、「と」が多ければ後手です。'),('「王」と「玉」は何が違う？','動きも役割も同じです。2人の駒を見分けるために字が違います。上手な人や目上の人が「王」を使うのが習慣です。'),('成らなくてもいい？','はい、選べます。銀や桂馬は、元の動きを残すために成らないこともあります。ただし、歩と香車が一番奥、桂馬が奥の2段に進むときは、次に動けなくなるので必ず成ります。'),('引き分けはある？','あります。同じ局面が4回出ると「千日手」で、ふつうは先手と後手を入れ替えて指し直します。王手を続けて同じ局面になったときは、王手をかけていた側の負けです。「ちゃぶあそび」では自動で判定しないので、続きそうなら話し合って決めてください。'),('スマホ1台で、2人で指せる？','指せます。スマホを間に置いて、向かい合って座ってください。奥の人の駒と文字は逆さに出るので、どちらからも読めます。')],
b=f"""<p class="lead">将棋は、相手の玉を逃げられなくした方が勝つゲームです。取った駒を自分の駒として使えるのが、チェスにはない面白さです。</p>
<div class="cta"><a class="btn" href="@solo">コンピュータと対局する</a><a class="btn alt" href="#two">スマホ1台で2人で指す</a></div>
<h2>盤と最初の並べ方</h2><figure>{sboard('ja')}<figcaption>手前が自分です。赤い点線より奥の3段が「敵陣」で、ここに入ると駒が強くなれます。</figcaption></figure>
<ul><li>盤は9×9の81マス。1人20枚ずつ使います。</li><li>角は左、飛車は右に置きます。自分から見た向きで覚えましょう。</li><li>先手から、1回に1つずつ交互に動かします。パスはできません。</li></ul>
<h2 id="pieces">駒の動かし方</h2><p>赤い丸は1マス、矢印は何マスでも進めるしるしです。上が相手側です。桂馬のほかは、駒を飛び越えられません。成った銀・桂・香は、場所を取らないように「全」「圭」「杏」の1文字で表しています。</p>{pieces('ja')}
<h2>駒を取る・打つ</h2><p>相手の駒がいるマスに進むと、その駒を取れます。取った駒は<b>「持ち駒」</b>になり、自分の番に、動かす代わりに空いたマスへ置けます。これを「打つ」といいます。成った駒を取っても、元の駒に戻ります。打つときも、成る前の姿です。</p>
<h2>成り</h2><p>敵陣の3段に<b>入る・中で動く・出る</b>とき、駒を裏返して強くできます。一度成ると、取られるまで元に戻せません。金と玉は成れません。</p>
<h2>王手と詰み</h2><ul><li><b>王手</b>は、次に玉を取れる状態です。受ける側は、逃げる、王手している駒を取る、間に駒を入れる、のどれかで防ぎます。</li><li><b>詰み</b>は、どうやっても防げない状態です。この時点で勝負が決まります。</li></ul>
<h2>やってはいけない手</h2><p>実際の対局では、反則をするとその場で負けになります。「ちゃぶあそび」では、これらの手は選べないようになっています。</p>
<ul><li><b>二歩</b>：自分の歩がある縦の列に、もう1枚の歩を打つこと。「と金」は歩に数えません。</li><li><b>打ち歩詰め</b>：持ち駒の歩を打って詰ませること。盤の上の歩を進めて詰ませるのは問題ありません。</li><li><b>行き所のない駒</b>：それ以上動けない場所に、歩・香車・桂馬を置くこと。</li><li><b>王手の放置</b>：王手されているのに防がないことや、自分から取られる場所に玉を動かすこと。</li></ul>
<h2>最初に覚えたいコツ</h2><ul><li><b>初手は角の道か、飛車先の歩。</b>角の右上の歩を1つ進めると角が、飛車の前の歩を進めると飛車が働き始めます。</li><li><b>攻める前に玉を囲う。</b>玉を飛車と反対側へ動かし、金と銀を近くに寄せましょう。</li><li><b>1枚で攻めない。</b>飛車や角だけで突っ込まず、銀や桂馬、持ち駒を合わせて2枚以上で攻めます。</li><li><b>駒の損得を考える。</b>だいたい、飛車・角、金・銀、桂馬・香車、歩の順に価値があります。</li><li><b>金は最後まで残す。</b>玉の頭に金を打つ「頭金」は、一番基本の詰ませ方です。</li></ul>
<h2 id="two">スマホ1台で、向かい合って指す</h2><p>盤と駒がなくても、スマホを2人の間に置けば対局できます。アプリも登録もいりません。</p>
<div class="sh">{pic('shogi','将棋の対戦画面。上半分の駒と文字が、向かいの人に合わせて逆さになっている','奥の人の駒と文字は、逆さに表示されます。')}</div>
<ol><li><a href="@g/shogi">2人用の将棋</a>を開いて、スマホを机の真ん中に置きます。</li><li>手前の人が先手です。駒をタップすると、動けるマスが光ります。</li><li>取った駒は、自分の側に並びます。タップしてから、置きたいマスをタップします。</li></ol>
<ul><li><b>駒が小さいときは、タブレットがおすすめです。</b>同じ画面が大きく出ます。</li><li><b>隣に座って指すなら、「向かい合わせ」を切ります。</b>奥の人の駒は逆さのままで、文字だけが手前向きになります。</li><li><b>押し間違えたら「待った」。</b>1手前に戻せます。</li><li><b>離れた相手とも指せます。</b><a href="@g/far">「遠くの友達と」</a>で将棋を選んで、招待リンクを送ってください。</li></ul><h2>ルールを覚えたら、次に読むページ</h2><p>気づくと駒が減っている人は、<a href="@up/column/shogi-tada/">駒をタダで取られないコツ</a>をどうぞ。盤の問題で練習できます。</p><p>棒銀や矢倉に慣れてきたら、<a href="@up/column/shogi-next/">次に指したい戦法4つ</a>もどうぞ。盤で駒を動かしながら読めます。</p>""",
cta=('覚えきれなくても大丈夫','駒をタップすると、動けるマスが光ります。やさしいレベル1から、登録なしで始められます。','コンピュータと対局する','2人で向かい合って遊ぶ'))
G['shogi','en']=dict(t='How to Play Shogi: Rules and Piece Moves With Diagrams',d='Shogi (Japanese chess) rules with diagrams: the setup, how every piece moves, promotion, drops, checkmate and illegal moves. Then play free against the computer.',h='How to play shogi',
faq=[('How is shogi different from chess?','The biggest difference is drops: pieces you capture join your side and can return to the board. The board is 9 by 9, most pieces can promote, and draws are rare.'),('How do I read the pieces?','The piece points toward the opponent, so direction shows whose it is. Promoted pieces have red characters. In Chabu Asobi, small letters on each piece also show its name in English.'),('Do I have to promote?','Usually you can choose. A silver or knight is sometimes better unpromoted. Promotion is forced only when the piece could never move again: a pawn or lance on the last row, or a knight on the last two.'),('Can a game be drawn?','Yes. If the same position appears four times, the game is normally replayed with colors swapped. If one side caused it with constant checks, that side loses. Chabu Asobi does not detect this, so agree between yourselves.')],
b=f"""<p class="lead">Shogi is Japanese chess. You win by trapping the enemy king. The twist is that pieces you capture change sides, and you can put them back on the board as your own.</p>
<div class="cta"><a class="btn" href="@solo">Play the computer</a><a class="btn alt" href="#pieces">See how pieces move</a></div>
<h2>The board and setup</h2><figure>{sboard('en')}<figcaption>You play from the bottom. The three rows beyond the dashed line are the enemy camp, where your pieces can promote.</figcaption></figure>
<ul><li>The board has 81 squares, and each player has 20 pieces.</li><li>Your bishop (角) starts on the left and your rook (飛) on the right.</li><li>Players move one piece at a time, in turn. You cannot pass.</li></ul>
<h2 id="pieces">How the pieces move</h2><p>A red dot is one square. An arrow means any distance. The top is the enemy side. Only the knight can jump over pieces.</p>{pieces('en')}
<h2>Captures and drops</h2><p>Move onto an enemy piece to capture it. It goes into your <b>hand</b>. On a later turn, instead of moving, you can <b>drop</b> it on an empty square as your own. A captured promoted piece turns back to normal, and pieces are always dropped unpromoted.</p>
<h2>Promotion</h2><p>When a piece <b>enters, moves within or leaves</b> the enemy camp, you may flip it over to its stronger side. It stays that way until it is captured. Golds and kings do not promote.</p>
<h2>Check and checkmate</h2><ul><li><b>Check</b> means the king could be captured next. Move the king, capture the attacker, or block the line.</li><li><b>Checkmate</b> means none of those work, and the game is over.</li></ul>
<h2>Moves that are not allowed</h2><p>In real games an illegal move loses at once. Chabu Asobi simply does not let you choose one.</p>
<ul><li><b>Two pawns (nifu)</b>: dropping a pawn on a file that already holds your unpromoted pawn.</li><li><b>Pawn-drop mate</b>: giving checkmate by dropping a pawn. Moving a pawn on the board to give mate is fine.</li><li><b>Dead pieces</b>: placing a pawn, lance or knight where it could never move again.</li><li><b>Ignoring check</b>: leaving your king in check, or moving it into check.</li></ul>
<h2>First tips</h2><ul><li><b>Open with a pawn by the bishop or the rook.</b> Push the pawn diagonally right of your bishop to open its line, or the one in front of your rook.</li><li><b>Castle before you attack.</b> Walk the king away from your rook and bring golds and silvers beside it.</li><li><b>Attack with more than one piece.</b> Back up the rook or bishop with a silver, a knight or a drop.</li><li><b>Know what pieces are worth.</b> Roughly: rook and bishop, then gold and silver, then knight and lance, then pawn.</li><li><b>Save a gold for the end.</b> Dropping one right in front of the enemy king is the most basic checkmate.</li></ul>""",
cta=('The game shows you where to move','Tap a piece and its squares light up. Start at level 1, with no sign-up.','Play the computer','Play face to face'))
P={'ja':('プライバシーについて｜ちゃぶあそび','ちゃぶあそびで扱う情報と、その使い道について。','プライバシーについて','''<p class="lead">ちゃぶあそびは、会員登録なしで遊べます。住所や電話番号などを入力してもらうことはありません。</p>
<h2>アクセスの計測</h2><p>どのゲームがどれくらい遊ばれているかを知り、改善に役立てるために、Googleアナリティクスを使っています。Cookieを使い、見たページ、遊んだゲームと遊び方、おおまかな地域、端末の種類などの情報がGoogleに送られます。名前は送りません。招待リンクの部屋番号も、送らない設定にしています。広告のための利用は切っています。ヨーロッパからのアクセスでは、計測用のCookieを使いません。</p><p>計測を止めたいときは、ブラウザでCookieを無効にするか、<a href="https://tools.google.com/dlpage/gaoptout?hl=ja">Googleのオプトアウト用アドオン</a>を使ってください。Googleでの扱いは<a href="https://policies.google.com/technologies/partner-sites?hl=ja">Googleの説明ページ</a>にあります。</p>
<h2>オンライン対戦</h2><p>離れた友達との対戦には、GoogleのFirebaseを使っています。対戦の内容、端末ごとに自動で付く番号、オンラインの部屋で入力した名前が送られ、同じ部屋の人に表示されます。名前には、本名ではなくニックネームを使ってください。</p>
<h2>端末に残る情報</h2><p>遊びかけの盤面と、音や言語などの設定は、お使いのブラウザに保存されます。ブラウザの閲覧データを消すと、いっしょに消えます。</p>
<h2>お問い合わせ</h2><p><a href="https://github.com/96sjhn9dcs-crypto/taimen-games/issues">GitHubの問い合わせページ</a>からお願いします。書いた内容は公開されるので、個人情報は書かないでください。</p>'''),
'en':('Privacy | Chabu Asobi','What information Chabu Asobi handles and why.','Privacy','''<p class="lead">You can play Chabu Asobi without an account. We never ask for your address or phone number.</p>
<h2>Visitor statistics</h2><p>We use Google Analytics to see which games people play, so we can improve them. It uses cookies and sends Google the pages you view, the games and modes you play, your approximate region and your device type. We do not send names, and we have set it up to leave out invite-link room codes. Use for advertising is switched off. For visitors in Europe, no analytics cookies are used.</p><p>To opt out, turn off cookies in your browser or use <a href="https://tools.google.com/dlpage/gaoptout?hl=en">Google's opt-out add-on</a>. Google explains how it uses the data on <a href="https://policies.google.com/technologies/partner-sites?hl=en">this page</a>.</p>
<h2>Online games</h2><p>Games with friends far away run on Google's Firebase. The moves, an automatic ID for each device and any name you type in a room are sent and shown to people in the same room. Please use a nickname.</p>
<h2>Stored on your device</h2><p>Unfinished games and settings such as sound and language are saved in your browser. Clearing your browsing data removes them.</p>
<h2>Contact</h2><p>Use our <a href="https://github.com/96sjhn9dcs-crypto/taimen-games/issues">GitHub page</a>. Messages there are public, so please leave out personal details.</p>''')}
HOW={'shogi':('将棋のルール','Shogi rules'),'holdem':('ホールデムのルール','Texas Hold’em rules'),'blackjack':('ブラックジャックのルール','Blackjack rules'),'mancala':('マンカラの遊び方','Mancala rules'),'yacht':('ヨットの遊び方','Yacht rules')}
def path(slug,l): return ('en/' if l=='en' else '')+slug+'/'
def page(slug,l,title,desc,h1,body,faq=None,cta=None,game=None,one=False):
    o='en' if l=='ja' else 'ja';p=path(slug,l);up='../'*p.count('/');q='?lang='+l
    top=up+q;solo=f'{top}#set-{game}';near=f'{top}#{cta[4] if cta and len(cta)>4 else game}'
    ld=[]
    if faq: ld.append({'@context':'https://schema.org','@type':'FAQPage','inLanguage':l,'mainEntity':[{'@type':'Question','name':a,'acceptedAnswer':{'@type':'Answer','text':b}} for a,b in faq]})
    if faq: body+=f'<h2>{"よくある質問" if l=="ja" else "Common questions"}</h2>'+''.join(f'<h3>{a}</h3><p>{b}</p>' for a,b in faq)
    if cta: body+=f'<section class="play"><h2>{cta[0]}</h2><p>{cta[1]}</p><div class="cta"><a class="btn" href="{solo}">{cta[2]}</a><a class="btn alt" href="{near}">{cta[3]}</a></div></section>'
    body=body.replace('@solo',solo).replace('@g/',top+'#').replace('@up/',up);N={'ja':('ちゃぶあそび','プライバシー','English'),'en':('Chabu Asobi','Privacy','日本語')}[l]
    ga=f'''<script>try{{if(!localStorage.getItem('tm-nocount')){{window.dataLayer=[];function gtag(){{dataLayer.push(arguments)}}gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',region:['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IE','IT','LV','LT','LU','MT','NL','PL','PT','RO','SK','SI','ES','SE','IS','LI','NO','GB','CH']}});gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'granted'}});var c=function(u){{return u.split(/[?#]/)[0]}},l={{page_location:c(location.href),page_referrer:c(document.referrer)}};gtag('js',new Date());gtag('set',l);gtag('config','{GA}',{{page_location:l.page_location,page_referrer:l.page_referrer,allow_google_signals:false,allow_ad_personalization_signals:false}});var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id={GA}';document.head.appendChild(s)}}}}catch(e){{}}</script>''' if GA else ''
    img='og-en.png' if l=='en' else 'og.png'
    html=f'''<!DOCTYPE html>
<html lang="{l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{BASE}{p}">{'' if one else f'<link rel="alternate" hreflang="{l}" href="{BASE}{p}"><link rel="alternate" hreflang="{o}" href="{BASE}{path(slug,o)}">'}
<meta property="og:type" content="article"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{BASE}{p}"><meta property="og:image" content="{BASE}{img}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{up}favicon.png"><meta name="theme-color" content="#3a2618">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&display=swap" rel="stylesheet">
<style>{CSS}</style>{''.join('<script type="application/ld+json">'+json.dumps(x,ensure_ascii=False)+'</script>' for x in ld)}{ga}</head>
<body><header><div><a href="{top}">{N[0]}</a><a href="{up}{'?lang='+o if one else path(slug,o)}" lang="{o}">{N[2]}</a></div></header>
<main><h1>{h1}</h1>{body}</main>
<footer><div>{f'<a href="{up}futari/">2人で遊べるゲーム</a>' if l=='ja' else ''}{f'<a href="{up}howto/bozu/">坊主めくりのルール</a><a href="{up}howto/daifugo/">大富豪のルール</a><a href="{up}column/shogi-tada/">将棋：駒をタダで取られないコツ</a><a href="{up}column/shogi-next/">将棋：次に指したい戦法4つ</a>' if l=='ja' else ''}{''.join(f'<a href="{up}{path("howto/"+k,l)}">{v[l=="en"]}</a>' for k,v in HOW.items())}<a href="{up}{path('privacy',l)}">{N[1]}</a><a href="https://www.google.com/preferences/favorites?q=chabuasobi.com" target="_blank" rel="noopener">{'Googleのお気に入りに追加' if l=='ja' else 'Add to Google Favorites'}</a><a href="https://www.instagram.com/chabuasobi/" target="_blank" rel="noopener">{'インスタグラム' if l=='ja' else 'Instagram'}</a></div></footer></body></html>
'''
    f=os.path.join(ROOT,p,'index.html');os.makedirs(os.path.dirname(f),exist_ok=True);open(f,'w',encoding='utf8').write(html);return p
# 場面から探す人のためのページ（日本語だけ）。@g/ はゲームへのリンク、@up/ はサイトの一番上
def glist(x): return '<ul class="gl">'+''.join(f'<li><a href="@g/{k}"><span><b>{n}</b>{t}</span><i>遊ぶ</i></a></li>' for k,n,t in x)+'</ul>'
FU=dict(t='スマホ1台で2人で遊べるゲーム15選｜アプリなし・無料',d='スマホ1台あれば、2人ですぐ対戦できる無料ゲームを15種類集めました。アプリも登録も不要。エアホッケーや卓球、将棋、ヨットなど、気分に合わせて選べます。',h='スマホ1台で、2人で遊べるゲーム15選',
faq=[('アプリを入れなくても遊べる？','遊べます。ブラウザで開くだけです。登録もいりません。'),('お金はかかる？','かかりません。15種類とも無料です。通信料だけは、お使いの回線の分がかかります。'),('3人以上でも遊べる？','坊主めくりなら、1台で2〜6人まで遊べます。'),('離れた相手とも遊べる？','遊べます。「遠くの友達と」を選んで、招待リンクを送ってください。相手もアプリは不要です。'),('1人でも遊べる？','どのゲームも、コンピュータと遊べます。将棋やエアホッケーなどは、強さも選べます。')],
b=f'''<p class="lead">2人でいるのに、なんとなくやることがない。そんなときに、スマホを1台、間に置くだけで遊べるゲームを集めました。アプリも登録もいりません。</p>
<div class="cta"><a class="btn" href="@g/hockey">エアホッケーを始める</a><a class="btn alt" href="#mood">気分で選ぶ</a></div>
<h2 id="mood">気分で選ぶ</h2><div class="scr"><table class="mood"><tbody>
<tr><td>すぐ盛り上がりたい</td><td><a href="@g/hockey">エアホッケー</a>、<a href="@g/pong">卓球</a></td></tr>
<tr><td>運だけで勝負したい</td><td><a href="@g/bozu">坊主めくり</a>、<a href="@g/chinchiro">チンチロ</a></td></tr>
<tr><td>話しながら遊ぶ</td><td><a href="@g/yacht">ヨット</a>、<a href="@g/mancala">マンカラ</a></td></tr>
<tr><td>じっくり考えたい</td><td><a href="@g/shogi">将棋</a>、<a href="@g/chess">チェス</a></td></tr>
<tr><td>覚えるのが面倒</td><td><a href="@g/gomoku">五目並べ</a>、<a href="@g/reversi">リバーシ</a></td></tr></tbody></table></div>
<h2>2人同時に動かす、スポーツのゲーム</h2><p>順番を待たずに、2人が同時に画面をさわります。スマホを机に置いて、向かい合って座ってください。</p>
<div class="sh">{pic('hockey','エアホッケーの対戦画面。上下に青と赤のマレットがある','エアホッケー。上と下から打ち合います。')}{pic('badminton','バドミントンの対戦画面。ネットをはさんで2本のラケットがある','バドミントン。打つ早さで球が変わります。')}</div>
{glist([('hockey','エアホッケー','先に7点取れば勝ち。最初の1本におすすめです。'),('pong','卓球','横に払うと曲がります。先に11点で勝ち。'),('badminton','バドミントン','慣れるほど、打ち分けが楽しくなります。先に11点で勝ち。')])}
<h2>サイコロとカードのゲーム</h2><p>運の要素があるので、得意な人がいつも勝つとは限りません。初めての人とも遊びやすいゲームです。</p>
<div class="sh">{pic('yacht','ヨットの画面。5つのサイコロと得点表が並ぶ','ヨット。サイコロ5つで役を作ります。')}{pic('bozu','坊主めくりの対戦画面。山札と、めくった札が見える','坊主めくり。山札を順番にめくります。')}</div>
{glist([('bozu','坊主めくり','札をめくるだけ。坊主が出たら、持ち札を全部失います。'),('chinchiro','チンチロ','サイコロ3つで役を比べます。先に5勝で勝ち。'),('yacht','ヨット','サイコロ5つで役を作り、合計点で競います。'),('holdem','テキサスホールデム','2人で遊ぶポーカー。手札は、押している間だけ見えます。'),('blackjack','ブラックジャック','21に近づけて、親と勝負します。')])}
<h2>頭を使う、盤のゲーム</h2><p>1手ずつ、交代で指します。盤も駒も、出し入れや片づけはいりません。</p>
<div class="sh">{pic('shogi','将棋の対戦画面。盤と持ち駒が1画面に収まっている','将棋。スクロールなしで指せます。')}{pic('reversi','リバーシの対戦画面。白と黒の石が並ぶ','リバーシ。置ける場所が光ります。')}</div>
{glist([('reversi','リバーシ','石をはさんで、自分の色に変えます。'),('gomoku','五目並べ','先に5つ並べたら勝ち。'),('hasami','はさみ将棋','駒を2枚ではさんで取ります。先に5枚で勝ち。'),('tosenbo','とおせんぼ','壁でじゃましながら、先に向こう側へ着けば勝ち。'),('mancala','マンカラ','石を配って、自分のゴールに多く集めます。'),('shogi','将棋','持ち駒も成りも、本将棋のルールどおり。'),('chess','チェス','キャスリングや昇格もできます。')])}
<h2>遊び方は3つの手順だけ</h2><ol><li>遊びたいゲームの「遊ぶ」を押します。</li><li>スマホを、2人の間に置きます。</li><li>そのまま対戦を始めます。ルールは、画面の「遊び方」でいつでも見られます。</li></ol>
<h2>もっと楽しむコツ</h2><ul><li><b>何かを決める勝負にする。</b>飲み物を取りに行く係や、次に見る映画を決めると、急に本気になります。</li><li><b>3回勝負にする。</b>1回目は練習と思うと、初めてのゲームでも気楽です。</li><li><b>力の差があるなら、運のゲームにする。</b>坊主めくりなら、子どもと大人でも差がつきません。</li><li><b>お店や電車では、音を消す。</b>静かに遊べる盤のゲームが向いています。</li></ul>
<div class="cta"><a class="btn" href="@g/near">15種類から選ぶ</a></div>''')
def fuda(k,n,t): return f'<figure><img src="@up/img/fuda-{k}.svg" width="240" height="336" alt="{n}の札の絵"><figcaption><b>{n}</b>{t}</figcaption></figure>'
BZP=dict(t='坊主めくりのルールと遊び方｜札がなくても無料で遊べる',d='坊主めくりのルールを絵つきで解説。殿・姫・坊主の札の意味、枚数、蝉丸や天皇の特別ルールまで。百人一首がなくても、スマホ1台で2〜6人まで無料で遊べます。',h='<span class="ib">坊主めくりの</span><span class="ib">ルールと遊び方</span>',
faq=[('坊主の札は何枚ある？','蝉丸を入れて13枚です。残りは姫が21枚、殿が66枚で、全部で100枚になります。'),('何人で遊べる？','2人から遊べます。このサイトでは、スマホ1台で2〜6人まで遊べます。'),('蝉丸は坊主？それとも殿？','家や地域で分かれます。坊主として数えることも、特別な札にすることもあります。始める前に決めておきましょう。'),('歌を知らなくても遊べる？','遊べます。使うのは絵だけなので、字が読めない小さな子でも大丈夫です。'),('コツはある？','ありません。完全に運の勝負です。最後の1枚まで、だれが勝つか分かりません。')],
b=f'''<p class="lead">坊主めくりは、百人一首の絵札を1枚ずつめくって、最後に一番多く持っていた人が勝つ遊びです。覚えるのは、札3種類だけ。歌を知らなくても遊べます。</p>
<div class="cta"><a class="btn" href="@g/bozu">みんなで遊ぶ（2〜6人）</a><a class="btn alt" href="@g/set-bozu">1人で遊ぶ</a></div>
<p>手元に百人一首がなくても、スマホを真ん中に置けばすぐ始められます。無料で、アプリも登録もいりません。</p>
<h2>札は3種類だけ</h2><div class="fd">{fuda('tono','殿','めくった札をもらえます。')}{fuda('hime','姫','場の札を全部もらえます。')}{fuda('bozu','坊主','持ち札を全部、場に出します。')}</div>
<div class="scr"><table><thead><tr><th>札</th><th>枚数（100枚中）</th></tr></thead><tbody><tr><td>殿（男の人）</td><td>66枚</td></tr><tr><td>姫（女の人）</td><td>21枚</td></tr><tr><td>坊主（お坊さん）</td><td>13枚</td></tr></tbody></table></div>
<p>坊主は、だいたい8枚に1枚です。忘れたころに出てきます。</p>
<h2>遊び方</h2><ol><li>絵札100枚をよく混ぜて、裏向きに積みます。これが山札です。</li><li>順番に、山札から1枚めくります。</li><li>殿なら、その札を自分のものにします。</li><li>坊主なら、持っている札を全部、場（真ん中）に出します。</li><li>姫なら、場にたまった札を全部もらいます。場に札がなければ、もう1枚めくれます。</li><li>山札がなくなったら終わりです。札を一番多く持っている人が勝ちます。</li></ol>
<div class="sh">{pic('bozu','坊主めくりの対戦画面。真ん中に山札と場があり、上下に2人の持ち札がある','スマホを真ん中に置いて、順番に山札をタップします。')}</div>
<h2>もっと盛り上がる、特別な札</h2><p>坊主めくりは、家や地域でルールがかなり違います。よくあるのが、次の2種類を特別にする遊び方です。</p>
<div class="fd two">{fuda('semimaru','蝉丸','頭巾をかぶったお坊さん。')}{fuda('tenno','天皇','台座に模様があります。全部で8枚。')}</div>
<div class="scr"><table class="lo"><thead><tr><th>札</th><th>よくある決め方</th></tr></thead><tbody><tr><td>蝉丸</td><td>全員が持ち札を場に出す／引いた人が最下位になる／ただの坊主と同じ</td></tr><tr><td>天皇</td><td>ほかの全員の持ち札をもらえる／ただの殿と同じ</td></tr><tr><td>姫</td><td>場の札をもらって、さらにもう1枚めくれる</td></tr></tbody></table></div>
<p>ちゃぶあそびでは、蝉丸は「全員が持ち札を場に出す」、天皇は「ほかの全員の持ち札をもらえる」です。どちらも、始める前にオンとオフを選べます。</p>
<h2>始める前に決めておくこと</h2><ul><li><b>蝉丸をどうするか。</b>途中でもめやすいので、最初に決めます。</li><li><b>場に札がないときの姫。</b>もう1枚めくるか、姫の札だけもらうか。</li><li><b>枚数。</b>小さな子がいるなら、50枚くらいに減らすと飽きる前に終わります。</li></ul>''')
def cards(x): # 'S3 H3 / D10' のように書く。/ は間のことば
    o=''
    for c in x.split():
        if c[0]=='_': o+=f'<i>{c[1:]}</i>'
        elif c=='JK': o+='<b class="k">JOKER</b>'
        elif c[0] in 'SHDC' and len(c)>1: o+=f'<b class="{"r" if c[0] in "HD" else ""}">{dict(S="♠",H="♥",D="♦",C="♣")[c[0]]}{c[1:]}</b>'
        else: o+=f'<b>{c}</b>'
    return f'<div class="cr">{o}</div>'
DFP=dict(t='大富豪のルールと遊び方｜8切り・革命などローカルルールも',d='大富豪（大貧民）のルールを図で解説。カードの強さ、出し方、パス、カード交換、8切り・革命・階段・しばり・都落ちなどのローカルルールまで。登録なしの無料で、そのまま遊べます。',h='<span class="ib">大富豪の</span><span class="ib">ルールと遊び方</span>',
faq=[('大富豪と大貧民は違うゲーム？','同じゲームです。呼び方が違うだけで、「ど貧民」と呼ぶ人もいます。'),('何人で遊べる？','4〜6人がちょうどいい人数です。ちゃぶあそびでは、3〜6人で遊べます。足りない分は、コンピュータが入ります。'),('最初はだれから始める？','「ダイヤの3を持っている人から」がよくある決め方です。2回戦からは、大貧民から始めます。'),('革命が起きると、ジョーカーは？','ジョーカーは、革命が起きても一番強いままです。逆になるのは、3から2までの順番だけです。'),('2やジョーカーで上がってもいい？','家によって違います。だめにする場合は「反則上がり」といって、その人が最下位になります。始める前に決めておきましょう。')],
b=f'''<p class="lead">大富豪は、手札を一番早くなくした人が勝つトランプです。前の人より強いカードを、順番に出していきます。</p>
<div class="cta"><a class="btn" href="@g/set-daifugo">1人で遊ぶ</a><a class="btn alt" href="@g/far">離れた友達と遊ぶ</a></div>
<h2>カードの強さ</h2><p>一番強いのはジョーカー、一番弱いのは3です。AよりKが弱く、2がAより強いところに注意してください。</p>
{cards('_弱い 3 4 5 6 7 8 9 10 J Q K A 2 JK _強い')}
<h2>遊び方</h2><ol><li>カードを全部、みんなに配ります。</li><li>最初の人が、好きなカードを場に出します。</li><li>次の人は、<b>同じ枚数で、もっと強いカード</b>を出します。</li><li>出せないときや、出したくないときは「パス」をします。</li><li>ほかの全員がパスしたら、場のカードを片づけます。最後に出した人が、また好きなカードから始めます。</li><li>手札がなくなった順に、順位が決まります。</li></ol>
<h3>出せる例、出せない例</h3>
{cards('S5 H5 _の次は S9 C9 _→出せる')}{cards('S5 H5 _の次は SK _→枚数が違うので出せない')}{cards('S5 H5 _の次は H4 D4 _→弱いので出せない')}
<p>ジョーカーは、ほかのカードの代わりにもなります。9が1枚とジョーカーで、「9の2枚組」として出せます。</p>
<div class="sh">{pic('daifugo','大富豪の対戦画面。上に相手3人、真ん中に場、下に自分の手札がある','相手はコンピュータの動物たち。出せるときだけ、ボタンが光ります。')}</div>
<h2>順位とカード交換</h2><div class="scr"><table><thead><tr><th>順位（4人のとき）</th><th>次の回の始めに</th></tr></thead><tbody><tr><td>1位　大富豪</td><td>いらない2枚を渡す</td></tr><tr><td>2位　富豪</td><td>いらない1枚を渡す</td></tr><tr><td>3位　貧民</td><td>一番強い1枚を渡す</td></tr><tr><td>4位　大貧民</td><td>一番強い2枚を渡す</td></tr></tbody></table></div>
<p>大富豪と大貧民、富豪と貧民で交換します。勝った人がもっと有利になるので、ひっくり返すために、次の特別ルールがあります。</p>
<h2>よく使うローカルルール</h2>
<h3>革命</h3><p>同じ数字を4枚出すと、強さが逆になります。3が強く、2が弱くなります。だれかがもう一度4枚を出すと、元に戻ります。</p>{cards('S6 H6 D6 C6 _→革命！')}
<h3>8切り</h3><p>8を出すと、その場で場のカードが流れます。8を出した人が、続けて好きなカードを出せます。</p>
<h3>階段</h3><p>同じマークで3枚以上続いた数字を、まとめて出せます。</p>{cards('H4 H5 H6')}
<h3>しばり</h3><p>前の人と同じマークを続けて出すと、場が流れるまで、そのマークしか出せなくなります。</p>
<h3>11バック</h3><p>Jを出すと、場が流れるまでの間だけ、強さが逆になります。</p>
<h3>スペ3返し</h3><p>ジョーカーが1枚で出たときだけ、スペードの3で勝てます。</p>
<h3>都落ち</h3><p>前の回の大富豪が1位になれなかったら、その場で大貧民になります。</p>
<p>この7つは、ちゃぶあそびでも、始める前にオンとオフを選べます。初めてなら、<b>革命と8切りだけ</b>にすると覚えやすいです。</p>
<h3>ほかにもあるルール</h3><p>地域によっては、次のようなルールも使います。ちゃぶあそびには、まだ入っていません。</p><ul><li><b>5スキップ</b>：5を出すと、次の人を飛ばします。</li><li><b>7渡し</b>：7を出した枚数だけ、次の人に手札を渡せます。</li><li><b>9リバース</b>：9を出すと、順番が逆回りになります。</li><li><b>10捨て</b>：10を出した枚数だけ、手札を捨てられます。</li></ul>
<h2>勝つためのコツ</h2><ul><li><b>弱いカードから減らす。</b>最後に3や4が残ると、出す機会がなくなります。</li><li><b>8は、弱いカードを出すために使う。</b>8で場を流して、続けて弱いカードを出します。</li><li><b>2とジョーカーは、最後の1つ前に。</b>強いカードで場を取り、残りを一気に出して上がります。</li><li><b>2枚組をばらさない。</b>まとめて出せば、それだけ早く手札が減ります。</li><li><b>手札が弱いときは、革命をねらう。</b>同じ数字が4枚あれば、一番弱い手札が一番強くなります。</li></ul>
<div class="cta"><a class="btn" href="@g/set-daifugo">コンピュータと遊んでみる</a><a class="btn alt" href="@g/far">離れた友達と遊ぶ</a></div>''')
urls=['']
urls.append(page('futari','ja',FU['t'],FU['d'],FU['h'],FU['b'],FU['faq'],one=True))
urls.append(page('howto/bozu','ja',BZP['t'],BZP['d'],BZP['h'],BZP['b'],BZP['faq'],('札がなくても、今すぐ遊べます','無料です。アプリも登録もいりません。','1人で遊ぶ','みんなで遊ぶ'),'bozu',one=True))
urls.append(page('howto/daifugo','ja',DFP['t'],DFP['d'],DFP['h'],DFP['b'],DFP['faq'],one=True))
# 将棋のコラム。中身（盤つき）は tools/column/ にある
urls.append(page('column/shogi-next','ja','棒銀と矢倉に飽きたら。次に指したい将棋の戦法4つ｜盤で動かして覚える','棒銀や矢倉に飽きた人に向けて、次に指したい戦法を4つ紹介します。右四間飛車・雁木・四間飛車・石田流の組み方を、画面の盤で駒を動かしながら覚えられます。','<span class="ib">棒銀と矢倉に飽きたら。</span><span class="ib">次に指したい戦法4つ</span>',open(os.path.join(ROOT,'tools/column/shogi-next.html'),encoding='utf8').read(),one=True))
TD=[('駒の価値は、どの順番？','だいたい、飛車・角、金・銀、桂馬・香車、歩の順です。玉は取られたら負けなので、別に考えます。'),('取られても取り返せるなら、いつでも大丈夫？','いいえ。取られた駒より安い駒しかもらえないと、損をします。たとえば、飛車を取られて歩を取り返しても、損のほうがずっと大きいです。'),('相手の駒が多くて、全部見きれないときは？','相手が今動かした駒だけ見てください。慣れてきたら、飛車・角・桂馬も見るようにします。')]
urls.append(page('column/shogi-tada','ja','将棋で駒をタダで取られないコツ｜初心者が指す前にする3つの確認','将棋の初心者向けに、駒をタダで取られないための3つの確認を紹介します。画面の盤で駒を動かしながら、問題4つで練習できます。登録なしの無料です。','<span class="ib">将棋初心者へ。</span><span class="ib">駒をタダで</span><span class="ib">取られないコツ</span>',open(os.path.join(ROOT,'tools/column/shogi-tada.html'),encoding='utf8').read(),TD,('1局、試してみる','強さは10段階。レベル1から、登録なしの無料で始められます。','コンピュータと指す','友達と1台で指す'),'shogi',one=True))
for (g,l),x in G.items(): urls.append(page('howto/'+g,l,x['t'],x['d'],x['h'],x['b'],x['faq'],x['cta'],g))
import re
if not GA: P={l:(t,d,h,re.sub(r'<h2>(アクセスの計測|Visitor statistics)</h2>.*?(?=<h2>)','',b,flags=re.S)) for l,(t,d,h,b) in P.items()}  # 計測していない間は、計測の説明を出さない
for l,(t,d,h,b) in P.items(): urls.append(page('privacy',l,t,d,h,b))
open(os.path.join(ROOT,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{BASE}{u}</loc></url>\n' for u in urls)+'</urlset>\n')
print('\n'.join(urls))
