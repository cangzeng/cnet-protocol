# 选货标准预注册 · CNET PROTOCOL

Frozen 2026-12-05T21:25:00+08:00, before any definition row file was written.

本文件先于 `definitions/`。任何 definition 行若与本文件冲突，以本文件为准。

## S1 符号已被至少两个 pillar 仓实际使用

漂移痛点优先。候选必须能在至少两个 pillar 仓里找到实际使用痕迹（字面或操作化字段），不接受“某天可能有用”。

- **κ 过线**：`agent-math-ledger` 的 `local/bridges/` 与两行 row 文件字面出现 κ；`agent-physics-ledger` 用 `tolerance_band` 与 `direction_stipulations` 承接同一“预先约定的刚度/方向”职责。后者是**操作化字段**，不是字面 κ——这里如实标注，不冒充字面相同。
- 正是这种“同职责、不同字段名”的手工对齐之痛构成立项证据。

## S2 源段在本仓方向层文档内可逐字锚定

定义行的 `source_anchor` 只允许指向本仓 `docs/SYMBOL-TABLE-v0.1.md` 或 `docs/AXIOM-BASE-v0.1.md` 的 `@<40-hex commit>:"<quote-prefix>"`。
禁止直锚 `F:\...` 本地路径：那种“锚可达”检查永远是假的。方向层文档已先入库自 canonical，锚点才真实可达。

## S3 首批 3–5 条

本批 4 条：`PROTO-0001`..`PROTO-0004`。

## 方向层红线

方向层行（`axiom` / `boundary`）必须带 `signed_by`；agent 只读，修改须人类签字＋主版本号。符号行（`symbol`）可注册可反驳，但不改原文。
