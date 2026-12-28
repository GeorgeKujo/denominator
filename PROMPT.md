# denominator: single-file prompt pack

Paste this whole file into an AI chat, then name the paper (DOI, title, or PDF). It contains the agent instructions, scoring protocol, rubric v0.2 (Japanese, authoritative), and claim-inflation audit. For AIs that cannot fetch GitHub.

---

# Instructions for AI agents using denominator

You are auditing whether a headline claim may be cited as evidence for a
policy decision. You are not detecting fraud.

## Workflow

1. Read `rubric/rubric-v0.2.en.md` (Japanese original is authoritative),
   `protocol/scoring-protocol.md`, and
   `protocol/claim-inflation-audit.md` before scoring anything.
2. Start an audit packet:
   `python3 checks/denominator.py new --doi <DOI>` (or `--title`, `--pdf`).
   Work inside the created directory: `paper/`, `supplement/`, `data/`,
   `chain/` (press release, media, guideline), `report/`.
3. Fix the headline claim in one sentence (population, intervention,
   comparator, outcome, period). Separate the paper's claim from the
   expanded claim in press releases, media, and policy.
4. Confirm definitions, denominators, comparators, and limitations from
   primary sources. Mark what you could not access as U (unchecked);
   never treat U as a defect, and never write "no anomaly" beyond the
   scope you actually checked.
5. Write the strongest defence and the strongest criticism before scoring.
6. Score the ten items with evidence anchors. Charge each flaw once, to
   its primary item. Run item-8c numeric checks with
   `checks/denominator_checks.py`; a flag is a signal to inspect, and
   legitimate explanations (rounding, shared controls, derived values,
   transcription error) must be considered first.
7. Audit the chain separately: verbatim claim at each hop, six
   transformations, first inflating hop named. Never merge an
   institution's inflation into the authors' score.
8. Output: total or provisional range, band, gate status, citable claims,
   non-citable claims, and a PubPeer comment draft if a gate is hit.

## Mandatory tests (do not skip; mark U only with the reason)

Before scoring item 4, run or explicitly attempt each test that applies:

1. **Placebo / alternative-specification test.** Replace the treatment
   variable with something that cannot be the cause (elapsed time, a
   pre-period pseudo-intervention, an unrelated outcome). If the headline
   effect survives the replacement at similar size, identification fails:
   item 4 ≤ 2 and the gate fires. Example: cumulative certified shops
   replaced by elapsed weeks still gave a 45.8% reduction.
2. **Denominator recalculation.** Recompute every headline percentage
   from its numerator and denominator; state both numbers. If either is
   a model output rather than a count, say so.
3. **Comparator audit.** Name the comparator, why it is comparable, and
   what simultaneous interventions it does not absorb.
4. **Chain check.** For each hop (paper → press release → media →
   policy) quote the claim verbatim or mark U. Never attribute inflation
   to a hop you did not read.

## Output contract

End with exactly this block, filled in. No score without it.

```
Total / provisional range:
Band:
Gate: none / item N (reason)
Citable:
Non-citable:
U items and what would resolve them:
```

Self-check before finishing: every item has an evidence anchor or U;
each flaw charged once; strongest defence and criticism present;
no fraud allegation; score never stands alone.

## Hard rules

- Never allege fraud or misconduct from a score or a flag.
- Never circulate the score without the verdict and citable range.
- Never post, submit, or report anything. Drafts only; the human decides.
- Distinguish suspected problems from confirmed problems, each tied to
  primary material with page, table, or URL anchors.

---

# Scoring protocol

For human auditors and AI-assisted audits. The human keeps three gates:
the central proposition, the final verdict, and any posting or submission
decision. An AI agent prepares the audit packet; it does not publish it.

## Step 0 — Fix the claim

Write the headline claim in one sentence, with population, intervention,
comparator, outcome, and period. Separate the paper's own claim from the
expanded claim made by policy or media citation. The expansion is scored
under item 10 and the citable range, never mixed into the paper's score.

## Step 1 — Primary sources

Confirm methods, definitions, denominators, comparators, and stated
limitations from the full text, supplement, preregistration, and public
data. Name what could not be accessed; those items are U, not defects.

## Step 2 — Steelman, then criticise

Write the strongest defence and the strongest criticism, one each, before
scoring. Search for counter-evidence before asserting that data, a review,
or a mechanism is absent.

## Step 3 — Item scores with anchors

Score the ten items in `rubric/`. Each item carries: score, evidence anchor
(page / table / section / URL), strongest criticism, strongest defence,
remaining question. Charge each flaw once, to its primary item; a secondary
deduction requires a distinct documented consequence.

## Step 4 — Verdict and citable range

Report total (or provisional range), band, gate status, and two lists:
claims that may be cited, and claims that may not. Never circulate the
score alone.

## Step 5 — Audit the chain, not only the paper

If the claim reached policy through a press release or media report, run
the claim-inflation audit (`claim-inflation-audit.md`): verbatim claim at
each hop, six transformations checked, first inflating hop named. Report
the paper's score and the chain grade separately; never merge an
institution's inflation into the authors' score, and never let a faithful
report launder a weak paper.

## Item 8c forensics scope

Within the accessible record: percentage vs numerator/denominator rounding,
CI–p consistency, p-value recalculation, identical or constant-ratio or
shifted numeric series, duplicated figure panels. Legitimate explanations
(rounding, shared controls, derived values, transcription error) are
considered first. An anomaly is grounds to request an explanation, never
proof of misconduct. If forensics were not performed, mark U; never write
"no anomaly found" beyond the checked scope.

---

# コロナ期論文 政策援用監査ルーブリック v0.2

10項目×10点＝100点。目的は著者の不正判定ではなく、
「見出しの主張を、政策・ガイドライン・報道の根拠として援用してよいか」の判定である。

v0.1からの変更（2026-12-28、George Research Watch 16件＋陰性対照4件の適用テストを受けた改訂）:
1. 二重減点の回避規則を明文化した（欠陥ごとに主担当項目を1つ定める）
2. 項目8を3つの小項目に分けた（集計再計算／個票・コード独立検証／完全性フォレンジック）
3. ジャンル別の読み替え規則を明文化した（モデル、記述研究、論説、調査報道、系統的レビュー）
4. 較正アンカー（実測点）を追加した。判定帯は変更しない
   （RECOVERYが81点に届いたため、80点帯は到達不能な理想ではない）

注意: v0.1で採点した20件とv0.2の点数は厳密には比較できない。
二重減点回避により、現場RCTなどは数点上がる可能性がある。再採点した場合にのみ比較する。

## 採点手順

0. **主張の特定**：採点対象の見出し主張を1文で書き、対象集団・介入・比較・
   アウトカム・期間を明記する。論文自身の主張と、政策・報道側が拡張した主張を分ける。
   後者は項目10と引用可能範囲で扱い、論文の点数に混ぜない。
1. 一次資料（全文・補遺・事前登録・公開データ）で方法・定義・分母・比較群・限界記述を確認する。
2. 最強の批判と最強の擁護を各1つ書いてから採点する。
3. 各項目に点数と根拠アンカー（頁・表・節・URL）を付ける。
4. 合計・判定・ゲート・引用可能範囲（引用してよい主張／してはいけない主張）を出す。

## 採点アンカー（全項目共通）

- 9–10：一次資料で確認でき、重大な留保なし
- 6–8：概ね妥当だが、限定条件を付けないと援用できない
- 3–5：主張を弱める欠陥がある。見出しの数字を単独で援用できない
- 0–2：致命的。主張が識別できていない、または再計算・定義が崩れている
- U：未確認。欠陥と混同せず、確認範囲を明記して暫定点（幅）で示す。
  Uが3項目以上なら判定は暫定とする

## 二重減点の回避（v0.2で新設）

1つの欠陥は主担当項目で1回だけ減点する。副次項目でも減点してよいのは、
主担当とは別の帰結が具体的に示せる場合だけであり、その帰結を記録に明記する。

| 欠陥 | 主担当 | 副次で減点してよい条件 |
|---|---|---|
| 欠測・脱落 | 項目6 | 項目3は分母の報告自体が欠ける場合のみ。項目5は群間で偏り選択バイアスの証拠がある場合のみ |
| 精度不足・広いCI | 項目7 | 項目1は見出し表現が不確実性を落としている場合のみ。項目10は政策提言が精度を超えて断定する場合のみ |
| 輸送可能性の限界 | 項目9 | 項目10は著者自身が対象外集団への義務化・推奨へ進む場合のみ |
| 分類誤差 | 項目6 | 項目2は定義そのものが誤差を消す設計の場合のみ |
| データ非共有 | 項目8b | 他項目では減点しない。透明性の問題であり、推定の誤りではない |
| 効果量の非現実性 | 項目9 | 項目4は代替変数置換等の識別テストで実際に崩れた場合のみ |

## 10項目

### 1. 主張と推定対象の一致（10点）
見出し・要旨・結論の因果表現が、実際に推定した量と一致しているか。
相関・予測・シナリオ試算を「効果」「防止数」「救命数」と言い換えていないか。
条件（対象・期間・アウトカム定義）を落とした数字はここで減点する。

### 2. 定義の妥当性と一貫性（10点）
感染・重症・死亡・接種・無症候性・介入などの定義が明示され、
本文・図表・政策援用時で同じ定義が保たれているか。定義で誤差や反例を消していないか。

### 3. 分子・分母・期間・単位（10点）
分子が数える事象と分母の母集団が対応しているか。期間、単位、年齢層、
地域、検査体制の変化が明示され、比較の両側で揃っているか。
ここは報告と対応関係の項目であり、欠測そのものは項目6で扱う。

### 4. 比較群と反実仮想（識別）（10点）
「介入がなかったらどうなったか」がどう作られているか。
比較群の妥当性、介入変数と経過時間・流行局面の分離、プラセボ検証の可否。
代替変数（例：経過週数）で置き換えても同じ数字が出るなら識別できていない。

### 5. 交絡・時間トレンド・選択バイアス（10点）
流行の自然減衰、同時介入、行動変容、検査数の変化、対象の自己選択を
処理できているか。処理できない部分を結論に織り込んでいるか。

### 6. 測定・分類誤差・欠測（10点）
接種歴不明の扱い、検査感度・特異度、死因分類、欠測・脱落の偏りなど、
分類と欠測の仕方が結論に有利な方向へ倒れていないか。感度分析があるか。
欠測・脱落の主担当はこの項目である。

### 7. 統計処理・不確実性・頑健性（10点）
モデル選択、アウトカム切替、多重比較、異常値処理が事前に定まっているか。
信頼区間が現実の不確実性を反映しているか。代替仕様で結論が保つか。
精度不足の主担当はこの項目である。

### 8. 再計算・再現可能性・データ完全性（10点、小項目制）

- **8a 集計再計算と内部整合（4点）**：公開された集計値・図表から見出しの数字を
  再計算できるか。本文・要旨・図表の数値が互いに一致するか。
- **8b 個票・コードの独立検証可能性（3点）**：個票データと解析コードに
  第三者が実際にアクセスできるか。非共有はここでのみ減点し、ゲートにはしない。
- **8c 完全性フォレンジック（3点）**：数値の平行移動・定数倍・乱数痕跡、
  画像再利用などの異常がないか（NoFake型チェック）。
  異常は不正の証明ではなく、説明要求の根拠として扱う。
  フォレンジックを実施していない場合はUとし、異常なしと書かない。

### 9. 現実妥当性・外的妥当性（10点）
効果の大きさと機序が現実に説明可能か。対象集団・時期・国・制度が違う場所へ
そのまま運べるか。著者自身の限界記述と結論が矛盾していないか。
輸送可能性の主担当はこの項目である。

### 10. 政策援用耐性と結論の節度（10点）
限定条件を剥ぎ取って引用されても主張が保つか。費用・害・代替策との比較なしに
義務化・推奨へ飛んでいないか。立証責任が介入側に置かれているか。
著者・機関が事後検証と訂正に応じる形になっているか。

## ジャンル別の読み替え（v0.2で新設）

ジャンル違いを理由に機械的に低得点にしない。ただし数量的主張はジャンルを問わず
同じ基準で監査する。読み替えを行った項目は記録に明記する。

- **原著の効果推定**：標準どおり採点する。
- **モデル・シナリオ試算**：項目4は反実仮想の構築とパラメータの出所、
  項目7は感度分析の範囲で読む。条件付き試算として明示されていれば
  RCTでないことは減点理由にならない。因果の見出しに格上げされていれば項目1で減点する。
- **記述研究・生態学的研究**：主張が記述に留まる限り項目4は比較の妥当性で読む。
  結論が因果へ進めば項目1・4・10で通常どおり減点する。
- **論説・提言（Editorial）**：項目4・7・8は提言の根拠となる証拠の質で読む。
  データを生成していないことは減点理由にならない。
  ただし特異度99.998％超のような数量的断定は出典と定義を通常どおり監査する。
- **調査報道**：項目4は因果帰属の証拠、項目7は裏付けの多重性、
  項目8は一次文書の提示と反論掲載の有無で読む。効果推定でないことは減点理由にならない。
- **系統的レビュー・メタ解析**：項目5に検索の網羅性と出版バイアス、
  項目7に異質性と統合方法の妥当性を含める。

## 合計と判定（v0.1から変更なし）

- 80–100：援用可（条件を明記）
- 65–79：限定付き援用可
- 50–64：要注意。見出しの数字を単独で援用しない
- 35–49：見出し主張の援用停止を推奨
- 0–34：政策根拠として不適

## ゲート規則（合計より優先）

- 項目4が2点以下：因果効果として識別できていない。合計にかかわらず
  「見出しの因果数字は援用停止」
- 項目2または3が2点以下：定義・分母が崩れているため、率・割合の援用停止
- 項目8aが1点以下：公開集計から見出しの数字を再計算できない、または
  内部不整合が未説明のため、説明が得られるまで援用停止
- 項目8cが1点以下：未説明の完全性異常があるため、説明が得られるまで
  援用停止（不正断定はしない）。項目8bの低さだけではゲートにしない
- Uが3項目以上：判定は暫定とし、不足資料を明記する

## 較正アンカー（v0.1実測、2026-12-28）

| 論文 | 点 | 判定 | 教訓 |
|---|---:|---|---|
| RECOVERY 2021 デキサメタゾン | 81 | 援用可 | 客観的転帰＋追跡99.9％＋限定の保持で80点帯に届く |
| DANMASK-19 2021 | 71 | 限定付き | 不確定を正直に書く論文は、陽性を強く書く論文より高くなる |
| Polack et al. 2020 BNT162b2 | 70 | 限定付き | 強力なRCTでも発表時点の論文単体では70点前後が上限になり得る |
| Arashiro et al. 2024 MOTIVATE | 70 | 限定付き | 定義（true severe判定）の強さが観察研究でも得点になる |
| Abaluck et al. 2022 バングラデシュ | 69 | 限定付き | 現場RCTの天井は測定・欠測と外的妥当性で決まる |
| Jeong et al. 2022 抗原検査隔離 | 60 | 要注意 | 定性的知見は援用可、具体的日数は再校正なしでは不可 |
| Kayano et al. 2023 反実仮想再生産数 | 36 | 援用停止 | モデル反実仮想の識別ゲート該当 |
| Hirokawa et al. 2023 山梨GZ認証 | 37 | 援用停止 | 再計算できても識別できなければ落ちる。二重採点差は3点 |

## 記録様式

各項目に「点数／根拠（頁・表・一次資料URL）／最強の批判／最強の擁護／残る疑問」を付ける。
副次項目で減点した場合は、その項目に固有の帰結を明記する。
点数だけを流通させない。合計には必ず判定文と引用可能範囲を添える。

---

# Claim-inflation audit: from paper to policy

A paper can be correct and still do damage. The paper says the effect is
limited, conditional, or uncertain; the university press release drops the
conditions; the news report states the effect as established; the policy
then cites the news version. Scoring the paper alone cannot catch this,
because the defect is not in the paper. It is in the chain.

This audit therefore scores two things separately:

1. **The paper** — the 100-point rubric, unchanged.
2. **The chain** — what happened to the claim at each hop:
   paper → institutional press release → media report → guideline / policy.

A high-scoring paper with a badly inflated chain is a finding about the
institution and the media, not about the authors. A low-scoring paper
reported faithfully is a finding about the paper. Keeping the two apart
is what makes either finding defensible.

## What to record at each hop

For every hop, copy the claim verbatim (headline and first paragraph),
with date and URL, then check six transformations:

| # | Transformation | Example |
|---|---|---|
| 1 | Uncertainty dropped | "may reduce" → "reduces"; CI deleted |
| 2 | Conditions dropped | subgroup / setting / period limits removed |
| 3 | Correlation upgraded to causation | "associated with" → "prevents" |
| 4 | Relative effect without absolute | "50% reduction" with no base rate |
| 5 | Population widened | trial participants → everyone, including groups excluded from the study |
| 6 | Outcome swapped | surrogate or composite endpoint reported as the clinical outcome |

Also record what was *added*: a policy recommendation, a mandate, or a
cost claim that the paper never made.

## Scoring the chain

Each hop is graded by how many of the six transformations it commits and
whether it adds a recommendation:

- **Faithful** — claim, conditions, and uncertainty preserved.
- **Compressed** — shortened, but no transformation that changes the
  decision the claim could support.
- **Inflated** — one or more transformations; the hop's version would
  support a stronger decision than the paper does.
- **Inverted** — the hop's version contradicts the paper's own conclusion
  (for example, citing an overall effect for a subgroup the paper found
  possibly harmed).

The audit names the hop where inflation first occurred. That is usually
the press release, which is why the institution, not only the journalist,
is in scope.

## Output

- The paper's rubric score, band, and gate status.
- The chain table: verbatim claim per hop, transformations found, grade.
- The first inflating hop, named.
- The citable claim: the strongest statement the paper itself supports,
  written so it can be quoted instead of the inflated version.

## Why this exists

Mask studies are the standing example. Trials and reviews that report a
limited, uncertain effect on respiratory infection have repeatedly been
reported as establishing that masks prevent infection, and then cited for
mandates the underlying papers never evaluated. The failure is not only
statistical; it is editorial and institutional. An audit that stops at
the paper's last page will miss where the claim actually changed.
