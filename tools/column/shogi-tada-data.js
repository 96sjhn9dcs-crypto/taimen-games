// 将棋コラム2本目の問題データを作る。動かせる手を全部出し、駒を取り合った結果で○×を付けて shogi-tada.html に書き込む。
// 局面を変えたら node tools/column/shogi-tada-data.js → python3 tools/build.py の順に動かす
const fs=require('fs'),path=require('path'),F=path.join(__dirname,'shogi-tada.html');
const V={P:1,L:3,N:4,S:5,G:6,B:8,R:10,K:1000,'+R':12,'+B':10,'+P':6,'+N':6,'+S':6,'+L':6},JA={P:'歩',L:'香',N:'桂',S:'銀',G:'金',B:'角',R:'飛',K:'玉','+R':'龍','+B':'馬','+P':'と','+N':'圭','+S':'全','+L':'杏'};
const G=[[-1,-1],[0,-1],[1,-1],[-1,0],[1,0],[0,1]],DI=[[-1,-1],[1,-1],[-1,1],[1,1]],OR=[[0,-1],[0,1],[-1,0],[1,0]];
const ST={P:[[0,-1]],N:[[-1,-2],[1,-2]],S:[[-1,-1],[0,-1],[1,-1],[-1,1],[1,1]],G,K:[...DI,...OR],'+R':DI,'+B':OR,'+P':G,'+N':G,'+S':G,'+L':G},SL={L:[[0,-1]],B:DI,R:OR,'+R':OR,'+B':DI};
const sq=s=>(s[1]-1)*9+(9-s[0]),nm=i=>'１２３４５６７８９'[8-i%9]+'一二三四五六七八九'[i/9|0];
function reach(b,i){const[t,o]=b[i],d=o?-1:1,x=i%9,y=i/9|0,r=[];const ad=(X,Y)=>{if(X<0||X>8||Y<0||Y>8)return 0;const j=Y*9+X;if(b[j]&&b[j][1]===o)return 0;r.push(j);return!b[j]};
for(const[a,c]of ST[t]||[])ad(x+a*d,y+c*d);for(const[a,c]of SL[t]||[])for(let n=1;ad(x+a*d*n,y+c*d*n);n++);return r}
const pr=(t,o,a,z)=>{const e=i=>o?i>53:i<27;return V['+'+t]&&(e(a)||e(z))&&t[0]!=='+'};
function mv(b,a,z){const c=b.slice(),[t,o]=c[a];c[z]=[(pr(t,o,a,z)?'+':'')+t,o];c[a]=null;return c}
const att=(b,o)=>{const r=[];b.forEach((q,i)=>{if(q&&q[1]===o)for(const j of reach(b,i))r.push([i,j])});return r};
const chk=(b,o)=>{const k=b.findIndex(q=>q&&q[0]==='K'&&q[1]===o);return att(b,1-o).some(m=>m[1]===k)};
// 取り合いだけを最後まで読む（駒を取らずにやめてもよい）。[得した点, 取る手]
function qs(b,o,lo=-9999,hi=9999){let best=0,m=null;
for(const[i,j]of att(b,o).filter(m=>b[m[1]]).sort((p,q)=>V[b[q[1]][0]]-V[b[p[1]][0]]||V[b[p[0]][0]]-V[b[q[0]][0]])){if(best>=hi)break;lo=Math.max(lo,best);const c=mv(b,i,j);if(chk(c,o))continue;const w=V[b[j][0]]+V[c[j][0]]-V[b[i][0]],g=w-qs(c,1-o,w-hi,w-lo)[0];if(g>best){best=g;m=[i,j]}}return[best,m]}
const P=(own,opp)=>{const b=Array(81).fill(null);[own,opp].forEach((s,o)=>s.split(' ').forEach(w=>{const i=sq(w.slice(1));if(b[i])throw w;b[i]=[w[0],o]}));return b};
const Q={
find:{b:P('L99 N65 S79 G69 K59 G49 S39 N29 L19 B88 R28 P97 P87 P76 P67 P57 P47 P37 P27 P17','L91 N81 S62 G61 K51 G41 S31 N21 L11 R82 B22 P93 P84 P73 P64 P53 P43 P33 P23 P13'),l:'64',f:'63'},
save:{b:P('K79 G68 S56 R28 N89 L99 L19 P97 P87 P76 P66 P46 P36 P26 P17','K22 G32 B34 R82 L91 L11 N81 P94 P84 P73 P63 P43 P33 P24 P14'),l:'34',u:'56'},
step:{b:P('K88 G78 S56 R28 N89 L99 L19 P97 P87 P76 P67 P57 P47 P37 P26 P17','K22 G32 N33 R82 L91 L11 N81 P94 P84 P73 P63 P54 P43 P34 P24 P14'),u:'56',only:1},
take:{b:P('K88 G78 R55 N89 L99 L19 P97 P87 P77 P67 P47 P37 P27 P17','K31 G42 S75 S35 R82 L91 L11 N81 P94 P84 P73 P63 P53 P34 P24 P14'),u:'55',only:1}};
const out={};
for(const[k,q]of Object.entries(Q)){const b=q.b;if(chk(b,0)||chk(b,1))throw k+' 王手がかかっている';
const o=out[k]={b:b.map((p,i)=>p?[i,p[0]+p[1]]:0).filter(Boolean),l:q.l?sq(q.l):-1,f:q.f?sq(q.f):-1};
if(k==='find'){const lost=[];b.forEach((p,i)=>{if(!p||p[1])return;const a=att(b,1).filter(m=>m[1]===i);if(a.length)lost.push(nm(i)+p[0])});console.log(k,'取られそうな駒',lost.join(),'損',qs(b,1)[0]);o.a=sq('65');continue}
const u=sq(q.u);o.u=u;o.m={};const base=qs(b,1)[0];let n=[0,0];
for(const[i,j]of att(b,0)){if(q.only&&i!==u)continue;const c=mv(b,i,j);if(chk(c,0))continue;const got=b[j]?V[b[j][0]]+V[c[j][0]]-V[b[i][0]]:0,[loss,r]=qs(c,1),t=JA[b[i][0]];
let e={};if(loss>0&&got-loss<=0){const d=mv(c,...r),back=att(d,0).some(m=>m[1]===r[1]&&!chk(mv(d,...m),0));e={r,w:`△${nm(r[1])}${JA[c[r[0]][0]]}。${JA[c[r[1]][0]]}を取られ`,back}}
n[e.r?1:0]++;
if(k==='save'&&!e.r){const held=att(c,1).some(m=>m[1]===u&&c[u]);e.g=i===u?(att(c,1).some(m=>m[1]===j)?'c':'a'):held?'b':'d'}
if(k==='step'&&!e.r)e.g=j<i-4&&(j/9|0)<(i/9|0)?'a':'x';if(k==='take'&&!e.r)e.g=b[j]?'a':'x';
(o.m[i]=o.m[i]||{})[j]=e;if(process.argv[2])console.log(k,t+nm(i)+'→'+nm(j),e.r?'×'+e.w+(e.back?' 取り返せる':''):'○'+e.g,'損',loss,'得',got)}
console.log(k,'最初の損',base,'○',n[0],'×',n[1])}
for(const k in out)for(const i in out[k].m||{})for(const j in out[k].m[i]){const e=out[k].m[i][j];out[k].m[i][j]=e.r?[e.r[0],e.r[1],e.w+(e.back?'てしまいます。':'て、取り返せません。')]:e.g}
if(fs.existsSync(F))fs.writeFileSync(F,fs.readFileSync(F,'utf8').replace(/const Q=.*;/,()=>'const Q='+JSON.stringify(out)+';'));
