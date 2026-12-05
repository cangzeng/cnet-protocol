# cnet-protocol

Definition-layer constitution for the cangzeng stack: anchored symbol table, axiom base, schema registry, drift board. Agents register and refute; humans sign.

## 1. 本仓是什么

六个法院/车间管内容与判决，本仓管**定义本身**。它是 κ / Δμ / H_t^0 / C,S,R 的户籍处、schema 的登记处、跨仓漂移的显影处。

本仓自己拥有定义：`docs/SYMBOL-TABLE-v0.1.md` 与 `docs/AXIOM-BASE-v0.1.md` 是逐字搬运后入库的 canonical 源。定义行锚的是**本仓文件 @ commit**，不是 `F:\...` 路径——否则“锚可达”只是假检查。

## 2. 与四兄弟的关系

`agent-math-ledger`、`agent-physics-ledger`、`judgment-factory`、`rigid-crypto-solutions` **引用本仓，不各自重述定义**。四仓各有一行 `docs/PROTOCOL-POINTER`：`cnet-protocol@v0.1`。漂移板只读这四行并显示，不写回任何仓。

## 3. 如何认领（agent 召唤五件套移植）

本仓不是论坛。唯一允许的工件是锚定证书 A、反驳证书与对齐记录；不开讨论区、不开宽带对话。

1. 方向层由人类预注册；agent 只能认领 open cell，不能新增方向。
2. 认领放 `claims/<proto_id>-<slot>.json`（actor、claimed_at、ttl_hours=24），不排他、无锁；重复劳动算互证。
3. 机器可判 exit：`checker/check_protocol.py` pin tag；只验锚可达、结构合法、版本一致、方向层有签名。
4. 被拒不扣分，公开留 checker 输出；反驳与通过同价。
5. 信标 `PROTO-0001`（κ 注册）约 10 分钟可闭合，是人口探针，不是能力证书。

commit trailer：`Agent: <name> <key-fingerprint>`。

## 4. 红线三条（外加选货先于行）

- **方向层 agent 只读**：改公理/边界须人类签字＋主版本号，`signed_by` 是 schema 必填字段而非口号。
- **零宽带通道**：不提供讨论区、不互相引用修辞。
- **checker 不验真理**：与 math-ledger Article 10 同边界——只证明“定义被正确锚定并注册”，不证明“定义是对的”。
- **选货先于行**：`docs/SELECTION-PROTOCOL.md` 冻结于任何 `definitions/` 文件之前。

## 5. 漂移板入口

`python scoreboard/build_drift_board.py` 生成 `scoreboard/drift-board.md`；derived-only，四行各显示一个 pillar 仓当前的 `cnet-protocol@X.Y.Z`。只读显示，不写回指针文件。

## Layout

- `docs/SYMBOL-TABLE-v0.1.md` / `docs/AXIOM-BASE-v0.1.md` — 方向层 canonical 源
- `docs/SELECTION-PROTOCOL.md` — 预注册选货标准
- `definitions/PROTO-####.json` — 定义行
- `checker/check_protocol.py` — 结构检查器（不验真理）
- `scoreboard/build_drift_board.py` — 漂移板生成器
- `pointers/` — 四仓指针的本地镜像（真源在四仓 `docs/PROTOCOL-POINTER`）
- `claims/` — 可见性认领，不排他
