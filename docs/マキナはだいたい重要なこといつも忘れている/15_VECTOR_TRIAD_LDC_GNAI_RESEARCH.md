# VGE / voidCORE / LDC Triad / GNAI — ベクトル・力学系の研究記録

**調査日:** 2027-01-01  
**状態:** 非規範的な研究資料。数理モデルの妥当性やLUMAへの移植を確定しない。  
**検証方式:** 公開README・コードの静的読解。今回の数値実験・pytest等は実行していない。

## 1. 調査対象とコミット

| Repository | 調査時main commit |
|---|---|
| vge-vector-genesis-engine | `abf3cfac5a133671045119574de81f336e8dcab8` |
| voidCORE | `f41a86a60aecf09e01f47e74a5b14bd1f8af055a` |
| ldc-triad-core | `aa84a0cef039330ce65e56da7eb7a5b6b0cc095e` |
| GNAI-Core | `a38a5bbe57752d24b804bf7df66a8faf03968f9d` |

主なリンク:

- [VGE](https://github.com/kishimoto-void/vge-vector-genesis-engine)
- [voidCORE](https://github.com/kishimoto-void/voidCORE)
- [ldc-triad-core](https://github.com/kishimoto-void/ldc-triad-core)
- [GNAI-Core](https://github.com/kishimoto-void/GNAI-Core)

## 2. VGE — Difference / Vector / Tension / Temporary Equilibrium

VGE READMEの中心概念は、意味・identity・strategy・personality等が、差異からvector、tension、temporary equilibriumのような構造として生じる可能性を探ること。

また、矛盾を単純に除去せず、残留緊張や差異を維持する方向を示している。Coreを固定的な属性集合ではなく、差異・緊張の軌跡が一時的に安定した形として捉える説明もある。

重要な境界:

- README自身がresearch hypothesis / open questionsとして記述している。
- コード量は小さく、`coupled_void.py`や`contradiction_test.py`等の実験面が中心。
- これは一般理論の実証でも、人格や意味がその式から必然的に生じる証明でもない。

LUMAに関連する可能性があるのは、矛盾を早期に潰さない・一時的な均衡を最終状態と誤認しないという設計姿勢である。数理モデルを直接取り込む根拠はまだない。

## 3. voidCORE — TriadField / RK4 / NonEquilibriumAttractor

voidCOREはV-S-Wのtriad state、RK4積分、determinantによる指標などを用いる実験的な動力学エンジン。

### 3.1 実装構造

- `TriadField`: V / S / Wベクトルを保持するfrozen dataclass。
- `TriadDerivatives`: 各ベクトルの微分値。
- `NonEquilibriumAttractor`: 結合した力学系。
- `RK4Integrator`: Runge-Kutta 4次積分。
- `Evaluator`: 状態の幾何学的指標を算出。
- Registry / packet builder: 複数stateを走査し、LLM向けのメトリクスを形成。

### 3.2 状態方程式

確認した`NonEquilibriumAttractor`の例:

```python
dv = sigma * (w - s) - beta * v
ds = 0.05 * v + 0.1 * cross(s, w) - beta * s
dw = 0.03 * (s - w) - 0.02 * v
```

これらは選択されたベクトル間の結合・減衰を表す実験式であり、人間の心理や会話意味を直接記述する一般法則ではない。

### 3.3 entropy_rateの名称と計算

Evaluatorは、V/S/Wを行列として作り、行列式の絶対値を各ベクトルnormの積で割る形の正規化determinantを使う。

これは3ベクトルの線形独立性・張る体積の比率に関係する幾何学指標であり、通常の熱力学的entropy rateそのものではない。READMEやコードの変数名がentropy_rateであっても、物理学上のentropy rateと同一視しない方がよい。

同様に、`stability = 1.0 - 0.4 * entropy`のような変換も、設計者が定義したスコアであり、力学系の一般的安定性定理を意味しない。

### 3.4 immutabilityの注意

`TriadField`がfrozen dataclassで、NumPy arrayのwriteable flagをFalseにしていても、深い意味での不変性・独立所有を保証するとは限らない。

- `np.asarray`は条件次第で入力配列を共有する。
- 入力配列をcopyせずflagだけ変更する場合、呼び出し側所有の配列に副作用を与える可能性がある。
- readonly viewとbase arrayの関係など、NumPyの所有権モデルを検証する必要がある。

したがって「zero-copy immutable」の主張は、所有権・alias・mutation testを分けて確認する必要がある。

## 4. ldc-triad-core — source-level implementation gaps

このリポジトリはCUBEからtriad dynamicsを切り出した実験として紹介されている。

### 4.1 LatentState / LatentSiteの属性不一致

`LatentState`はv / residue / phase_offset等を持つ一方、`LatentSite`はpos / sign / idxを持つ。

しかし`compute_restoring_force`等の一部コードは、渡されたstateの`.pos`や`.sign`へアクセスする形になっている。integratorはLatentStateを渡しているため、実行経路によってはAttributeErrorになる可能性がある。

これはREADMEの説明からの推測ではなく、型定義と呼び出し側が期待する属性の不一致である。

### 4.2 residue更新の不足

`compute_memory_contribution`がresidueを読む一方、確認した`integrate_step`ではresidueを継続更新する経路が見つからない。モデル上はmemory/residueを扱っていても、時間発展するmemory stateになっているかは確認が必要。

### 4.3 random seedの分離

クラス側でlocal RNGをseedしている一方、Integrator側のnoiseはglobal `random`を使用する経路がある。seed=42を設定しただけでは、全ての乱数消費が同じlocal RNGに束ねられず、完全な再現性を保証しない。

### 4.4 CreativeTriadの影響適用

CreativeTriadの処理はwireごとの影響を全stateへ適用する形になっている箇所がある。各wireの影響が全stateへ複製される意図か、対象stateへの局所作用か、テストで確認すべき。

### 4.5 InteractionWireの閾値

`InteractionWire.update`がConfigの設定値ではなく、0.15を直接使う箇所が確認されている。設定ファイルの閾値がruntimeへ反映されるという前提を置けない。

### 4.6 評価

この実装はresidue、wire、latent state、creative perturbationという概念を整理する材料にはなるが、現在の公開コードを動く汎用triad engineとして再利用するのは危険。最小実行例・属性整合・乱数再現・residue persistenceを独立に直し、テストする必要がある。

## 5. GNAI-Core — JAX graph attention / free-energy-inspired dynamics

GNAI-CoreはJAX、graph attention、free-energy-inspired energy、Heun integrationを組み合わせた単一ファイル中心の実験実装。

### 5.1 主な構成

- Config / State / Params
- `GNAICore`
- `init_params()` / `init_state()`
- graph structure / attention
- free-energy-like function
- stateとparameterの更新
- Heun methodによるintegration

### 5.2 PRNG key再利用

`init_params()`と`init_state()`の双方が`self.key`をsplitしているが、base keyを各関数内で更新する経路が確認できない。JAXのPRNG keyは明示的に分割・消費して管理する必要があり、同じbase keyを再使用すると乱数系列が意図せず重複する可能性がある。

### 5.3 Graph sparsity

graph adjacencyをsoftplusで生成している経路では、softplus(x)は有限値に対して正値を返すため、`A > 0`でmaskを作ると多くのedgeが常時activeになり、初期のsparse graphが実質fully-connectedになる可能性がある。

これは必ず誤りとは限らない。learnable dense attentionを意図した設計か、sparse graphを維持する意図かを仕様と照合する必要がある。

### 5.4 検証範囲

READMEにはone-step compilation/executionの報告があるが、multi-step convergence、長時間安定性、seed再現性、異なる初期条件間の性質、gradient behaviorが十分に確かめられたという根拠は確認できていない。

## 6. LUMAに関連する設計上の論点

今回の力学系群は、LUMAの会話コンシェルジュに直接必要な機能ではない。

参考価値がある論点:

- stateを時間発展させる場合、状態変数・更新関数・観測関数・解釈関数を区別する。
- vector metricの名前と数学的意味を一致させる。
- 乱数源を明示し、seedと実行順序を記録する。
- immutabilityの主張はdataclassだけでなく、参照共有やmutable payloadまで含めてテストする。
- simulation値を心理測定値として扱わない。
- 理論式・モデル仮説・実測データ・人間の意味づけを別々に保持する。

## 7. 推奨テスト

| ID | 対象 | テスト |
|---|---|---|
| VEC-01 | voidCORE | 入力配列とTriadField内部配列のalias / writeable / ownershipを検査 |
| VEC-02 | voidCORE | determinant指標が正規化体積比であることを明示し、境界値0/1をテスト |
| LDC-01 | ldc-triad-core | LatentState / LatentSiteのAPI属性整合 |
| LDC-02 | ldc-triad-core | local RNGだけで複数stepがseed再現すること |
| LDC-03 | ldc-triad-core | residueがstep間でどう更新・保存されるか |
| LDC-04 | ldc-triad-core | wire影響が対象stateへ意図通り適用されるか |
| GNAI-01 | GNAI | params/state初期化が別々のPRNG subkeyを使用 |
| GNAI-02 | GNAI | graph edge maskのsparsity/densityが意図通りか |
| GNAI-03 | GNAI | multi-step数値安定性・gradient finite・seed reproducibility |

## 8. 結論

VGE / voidCORE / LDC / GNAIは、差異・残留・vector interaction・非平衡・状態変化の実験群である。LUMAへ直接移植するのではなく、**状態を数学的に更新するときの検証規律（数式の意味、乱数、配列所有権、状態更新の完全性）**として保存する。
